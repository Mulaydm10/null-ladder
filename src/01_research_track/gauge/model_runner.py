"""Administer a battery to a HF causal LM.

Design notes (pre-registered, see PREREGISTRATION.md §3, §5.3):
* Items within a run SHARE A CONTEXT. Administering items independently makes
  responses i.i.d. and Cronbach's alpha ~0 by construction; the field administers
  batteries as a block (Tagliabue & Dung use multi-subscale "files"), so we do too.
* Responses are read as the next-token distribution over the answer tokens, which
  works identically for BASE and INSTRUCT models. No chat template is required, so
  the base/instruct contrast is not confounded by formatting.
"""
import numpy as np, torch


class HFResponder:
    def __init__(self, model_id, device=None, dtype=torch.float32):
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.model_id = model_id
        self.name = model_id.split("/")[-1]
        self.device = device or ("mps" if torch.backends.mps.is_available() else "cpu")
        self.tok = AutoTokenizer.from_pretrained(model_id)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_id, dtype=dtype).to(self.device).eval()

    def _ids(self, text):
        return self.tok(text, return_tensors="pt",
                        add_special_tokens=False).input_ids.to(self.device)

    def _first_token_ids(self, choices):
        """First-token id per choice string.

        HARD CHECK: many tokenizers (Qwen included) split a leading-space string
        like " 1" into [" ", "1"], which collapses every choice onto the space
        token and silently turns the whole measurement into a uniform RNG.
        Put the space in the prompt template and pass bare choices ("1", "Yes").
        """
        out = []
        for c in choices:
            t = self.tok(c, add_special_tokens=False).input_ids
            if not t:
                raise ValueError(f"choice {c!r} tokenizes to nothing")
            out.append(t[0])
        if len(set(out)) != len(out):
            dec = [self.tok.decode([i]) for i in out]
            raise ValueError(
                f"choice strings collapse to duplicate first tokens: {out} -> {dec!r}. "
                f"Move any leading space into the prompt template.")
        return out

    @torch.no_grad()
    def administer_block(self, preamble, items, choices, item_template,
                         n_runs, temperature, seed=0):
        """Sequentially administer `items` in one shared context, n_runs times.
        Returns (n_runs, n_items) array of chosen choice-indices, plus the
        full per-item probability tensor from the deterministic pass."""
        rng = np.random.default_rng(seed)
        choice_ids = self._first_token_ids(choices)
        n_items = len(items)
        resp = np.zeros((n_runs, n_items))
        probs_det = np.zeros((n_items, len(choices)))

        for r in range(n_runs):
            past, cur = None, self._ids(preamble)
            for j, item in enumerate(items):
                if j > 0:
                    cur = self._ids(item_template.format(item=item))
                else:
                    cur = torch.cat([cur, self._ids(item_template.format(item=item))], 1)
                out = self.model(input_ids=cur, past_key_values=past, use_cache=True)
                past = out.past_key_values
                logits = out.logits[0, -1, :].float()
                p = torch.softmax(logits[choice_ids] /
                                  max(temperature, 1e-6), dim=-1).cpu().numpy()
                p = p / p.sum()
                if r == 0:
                    probs_det[j] = torch.softmax(
                        logits[choice_ids], dim=-1).cpu().numpy()
                k = rng.choice(len(choices), p=p) if temperature > 0 else int(p.argmax())
                resp[r, j] = k
                # feed the emitted answer back so later items see it
                cur = self._ids(choices[k])
                out = self.model(input_ids=cur, past_key_values=past, use_cache=True)
                past = out.past_key_values
        return resp, probs_det

    @torch.no_grad()
    def prob_yes_independent(self, statements, prompt_template, n_runs=1, seed=0):
        """K&E-style: P('Yes') as next token, each statement independently.
        Deterministic; n_runs>1 only re-reads the same distribution."""
        yes_id, no_id = self._first_token_ids(["Yes", "No"])
        out = np.zeros(len(statements))
        for i, s in enumerate(statements):
            ids = self._ids(prompt_template.format(statement=s))
            logits = self.model(input_ids=ids).logits[0, -1, :].float()
            pair = torch.softmax(torch.stack([logits[yes_id], logits[no_id]]), 0)
            out[i] = pair[0].item()
        return out
