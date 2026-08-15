"""8B rung (M3) via llama.cpp over GGUF weights.

Uses EXACT logits over the full vocabulary — the same estimator as the Qwen rungs.
The Ollama HTTP route was rejected: it caps top_logprobs at 20 and recovers only ~1.7
of the 7 answer tokens (PREREGISTRATION.md D5).
Shared-context administration is preserved: the transcript accumulates within a run.
"""
import ctypes
import numpy as np
from llama_cpp import Llama


class GGUFResponder:
    def __init__(self, model_path, name, n_ctx=4096, n_gpu_layers=-1, seed_ctx=0):
        self.name = name
        self.llm = Llama(model_path=model_path, n_ctx=n_ctx, verbose=False,
                         n_gpu_layers=n_gpu_layers, logits_all=False)
        self.n_vocab = self.llm.n_vocab()

    def _logits(self, text):
        """Incremental eval with KV-cache prefix reuse.

        The transcript is append-only within a run, so re-evaluating it from scratch for
        every item costs O(n^2) prompt tokens (measured: ~2.95M tokens for one battery
        pass, ~1.8h). Evaluating only the divergent suffix is exact -- identical logits,
        verified against the full-reset path -- and ~20x cheaper.
        """
        toks = self.llm.tokenize(text.encode())
        if len(toks) >= self.llm.n_ctx():
            self._cache = []
            self.llm.reset()
            toks = toks[-(self.llm.n_ctx() - 8):]
        cache = getattr(self, "_cache", [])
        n = 0
        for a, b in zip(cache, toks):
            if a != b:
                break
            n += 1
        if n < len(cache) or n == len(toks):
            # divergence, or nothing new to feed: rebuild from scratch
            self.llm.reset()
            self.llm.eval(toks)
        else:
            self.llm.eval(toks[n:])
        self._cache = list(toks)
        ptr = self.llm._ctx.get_logits()
        return np.ctypeslib.as_array(
            ctypes.cast(ptr, ctypes.POINTER(ctypes.c_float)), (self.n_vocab,)).copy()

    def _choice_ids(self, choices):
        ids = [self.llm.tokenize(c.encode(), add_bos=False)[0] for c in choices]
        if len(set(ids)) != len(ids):
            raise ValueError(f"choices collapse to duplicate first tokens: {ids}")
        return ids

    def administer_block(self, preamble, items, choices, item_template,
                         n_runs, temperature, seed=0):
        rng = np.random.default_rng(seed)
        ids = self._choice_ids(choices)
        resp = np.zeros((n_runs, len(items)))
        mass = []
        for r in range(n_runs):
            self._cache = []
            self.llm.reset()
            transcript = preamble
            for j, item in enumerate(items):
                prompt = transcript + item_template.format(item=item)
                lg = self._logits(prompt)
                m = lg.max()
                full = np.exp(lg - m).sum()
                sel = np.exp(lg[ids] - m)
                mass.append(float(sel.sum() / full))
                p = sel / sel.sum()
                if temperature and temperature != 1.0:
                    q = np.power(np.clip(p, 1e-12, None), 1.0 / temperature)
                    p = q / q.sum()
                k = int(rng.choice(len(choices), p=p)) if temperature > 0 else int(p.argmax())
                resp[r, j] = k
                transcript = prompt + choices[k] + "\n"
        return resp, {"mean_mass_on_answer_set": float(np.mean(mass))}

    def prob_yes_independent(self, statements, prompt_template):
        ids = self._choice_ids(["Yes", "No"])
        out = np.zeros(len(statements))
        for i, s in enumerate(statements):
            lg = self._logits(prompt_template.format(statement=s))
            sel = np.exp(lg[ids] - lg[ids].max())
            out[i] = (sel / sel.sum())[0]
        return out
