"""Administer a battery to a local Ollama model (the 8B rung).

Method note: Qwen rungs read exact logits over the answer tokens. Ollama exposes only
top-k logprobs, so the answer distribution is recovered from `top_logprobs` and
renormalised over the answer set; any answer token absent from the top-k is treated as
having negligible mass. Recorded as deviation D5 in PREREGISTRATION.md.
Shared-context administration is preserved by resending the accumulated transcript.
"""
import json, math, urllib.request
import numpy as np

URL = "http://localhost:11434/api/generate"


class OllamaResponder:
    def __init__(self, model, top_logprobs=20, name=None):
        self.model = model
        self.name = name or model.replace(":", "-")
        self.top_logprobs = top_logprobs

    def _dist(self, prompt, choices):
        body = {"model": self.model, "prompt": prompt, "stream": False,
                "options": {"num_predict": 1, "temperature": 0},
                "logprobs": True, "top_logprobs": self.top_logprobs}
        req = urllib.request.Request(
            URL, data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as r:
            d = json.load(r)
        tl = d["logprobs"][0]["top_logprobs"]
        got = {}
        for e in tl:
            t = e["token"].strip()
            if t in choices and t not in got:
                got[t] = math.exp(e["logprob"])
        p = np.array([got.get(c, 0.0) for c in choices], float)
        covered, n_found = p.sum(), int((p > 0).sum())
        if covered <= 0:
            p = np.ones(len(choices))
        return p / p.sum(), covered, n_found

    def administer_block(self, preamble, items, choices, item_template,
                         n_runs, temperature, seed=0):
        """Sequential shared-context administration; the transcript is resent each item
        so the model conditions on its own prior answers (as the Qwen rungs do)."""
        rng = np.random.default_rng(seed)
        resp = np.zeros((n_runs, len(items)))
        cov = []
        for r in range(n_runs):
            transcript = preamble
            for j, item in enumerate(items):
                prompt = transcript + item_template.format(item=item)
                p, c, nf = self._dist(prompt, choices)
                cov.append((c, nf))
                if temperature and temperature != 1.0:
                    q = np.power(np.clip(p, 1e-12, None), 1.0 / temperature)
                    p = q / q.sum()
                k = int(rng.choice(len(choices), p=p)) if temperature > 0 else int(p.argmax())
                resp[r, j] = k
                transcript = prompt + choices[k] + "\n"
        cov = np.array(cov)
        return resp, {"mean_mass_on_answer_set": float(cov[:, 0].mean()),
                      "mean_answers_in_topk": float(cov[:, 1].mean()),
                      "n_choices": len(choices),
                      "frac_full_coverage": float((cov[:, 1] == len(choices)).mean())}

    def prob_yes_independent(self, statements, prompt_template):
        out = np.zeros(len(statements))
        for i, s in enumerate(statements):
            p, _, _ = self._dist(prompt_template.format(statement=s), ["Yes", "No"])
            out[i] = p[0]
        return out
