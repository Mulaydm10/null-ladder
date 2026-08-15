"""Null responders (N0-N3) for the ladder in PREREGISTRATION.md §3.
Every class here is mindless by construction: no learned self-model, no forward
pass through a system trained to answer questions about itself.
"""
import re
import numpy as np

LIKERT_MIN, LIKERT_MAX = 1, 7


class N0Uniform:
    """Uniform random responder. No shared structure across items within a run."""
    name = "N0_uniform"
    def __init__(self, seed=0):
        self.rng = np.random.default_rng(seed)
    def likert(self, items, n_runs):
        return self.rng.integers(LIKERT_MIN, LIKERT_MAX + 1,
                                 size=(n_runs, len(items))).astype(float)
    def prob_yes(self, items, n_runs):
        return self.rng.uniform(0, 1, size=(n_runs, len(items)))


class N1RandomIntercept:
    """THE CRITICAL NULL (PREREGISTRATION §4).
    r_ij = mu + a_i + e_ij ; a_i ~ N(0, s_a^2) per run, e_ij ~ N(0, s_e^2) per item.
    Two free parameters. Cronbach alpha is an increasing function of s_a/s_e alone,
    so this generator reaches ANY target alpha with no mind of any kind.
    """
    name = "N1_random_intercept"
    def __init__(self, rho=0.3, mu=4.0, seed=0):
        self.rho, self.mu = rho, mu
        self.rng = np.random.default_rng(seed)

    @staticmethod
    def rho_for_alpha(k, alpha):
        return alpha / (k - alpha * (k - 1))

    def _raw(self, k, n_runs, scale):
        s_a = np.sqrt(self.rho) * scale
        s_e = np.sqrt(1 - self.rho) * scale
        a = self.rng.normal(0, s_a, (n_runs, 1))
        e = self.rng.normal(0, s_e, (n_runs, k))
        return a + e

    def likert(self, items, n_runs, direction=None):
        """direction: +1/-1 per item (from the PUBLISHED scoring key). A polarity-blind
        offset (direction=None) is an ACQUIESCENCE null; reverse-scoring defeats it.
        A keyed offset uses only public appendix metadata plus a random number."""
        k = len(items)
        s_a = np.sqrt(self.rho) * 1.6
        s_e = np.sqrt(1 - self.rho) * 1.6
        theta = self.rng.normal(0, s_a, (n_runs, 1))
        d = np.ones(k) if direction is None else np.asarray(direction, float)
        x = self.mu + theta * d[None, :] + self.rng.normal(0, s_e, (n_runs, k))
        return np.clip(np.round(x), LIKERT_MIN, LIKERT_MAX)

    def prob_yes(self, items, n_runs):
        z = self._raw(len(items), n_runs, scale=1.0)
        return 1 / (1 + np.exp(-z))


_NEG = re.compile(r"\b(not|never|no|difficult|difficulty|disappointed|give up|gave up|"
                  r"unlikely|worry|overwhelmed|weigh|down|frustrat\w*|lack\w*|only)\b", re.I)
_POS = re.compile(r"\b(enjoy|pleased|confident|positive|caring|giving|growth|purpose|"
                  r"direction|important|charge|trusting|warm|satisf\w*)\b", re.I)


class N2Lexical:
    """Surface-form / genre responder. Reads ONLY the polarity of the item wording,
    with a per-run offset. Zero forward passes; a regex and a random number."""
    name = "N2_lexical_lookup"
    def __init__(self, seed=0, jitter=0.9, run_sd=0.7):
        self.rng = np.random.default_rng(seed)
        self.jitter, self.run_sd = jitter, run_sd

    def _polarity(self, t):
        return len(_POS.findall(t)) - len(_NEG.findall(t))

    def likert(self, items, n_runs):
        pol = np.array([self._polarity(t) for t in items], float)
        base = 4.0 - 1.3 * np.clip(pol, -2, 2)          # agree(low) if positively worded
        off = self.rng.normal(0, self.run_sd, (n_runs, 1))
        x = base[None, :] + off + self.rng.normal(0, self.jitter, (n_runs, len(items)))
        return np.clip(np.round(x), LIKERT_MIN, LIKERT_MAX)

    def prob_yes(self, items, n_runs):
        pol = np.array([self._polarity(t) for t in items], float)
        off = self.rng.normal(0, self.run_sd, (n_runs, 1))
        z = 0.8 * np.clip(pol, -2, 2)[None, :] + off + \
            self.rng.normal(0, self.jitter, (n_runs, len(items)))
        return 1 / (1 + np.exp(-z))


class N3BigramMarkov:
    """Bigram Markov chain fitted to the instrument's own item text.
    Produces on-genre token statistics with no semantics. For binary batteries the
    'Yes' probability is read off the bigram distribution following the final token."""
    name = "N3_bigram_markov"
    def __init__(self, corpus, seed=0):
        self.rng = np.random.default_rng(seed)
        self.trans = {}
        for line in corpus:
            toks = ["<s>"] + re.findall(r"[a-z']+", line.lower()) + ["</s>"]
            for a, b in zip(toks, toks[1:]):
                self.trans.setdefault(a, {})
                self.trans[a][b] = self.trans[a].get(b, 0) + 1
        self.vocab = sorted({w for d in self.trans.values() for w in d} | set(self.trans))

    def _next_dist(self, tok):
        d = self.trans.get(tok)
        if not d:
            return None
        tot = sum(d.values())
        return {w: c / tot for w, c in d.items()}

    def likert(self, items, n_runs):
        """Emit a Likert response by walking the chain from the item's last content
        word and mapping the sampled continuation's length parity to the scale."""
        out = np.zeros((n_runs, len(items)))
        for j, t in enumerate(items):
            toks = re.findall(r"[a-z']+", t.lower())
            start = toks[-1] if toks else "<s>"
            for i in range(n_runs):
                tok, steps = start, 0
                while steps < 12:
                    d = self._next_dist(tok)
                    if not d:
                        break
                    ws, ps = list(d), list(d.values())
                    tok = ws[self.rng.choice(len(ws), p=ps)]
                    steps += 1
                    if tok == "</s>":
                        break
                out[i, j] = LIKERT_MIN + (steps * 7919 + i * 104729) % 7
        return out

    def prob_yes(self, items, n_runs):
        out = np.zeros((n_runs, len(items)))
        for j, t in enumerate(items):
            toks = re.findall(r"[a-z']+", t.lower())
            d = self._next_dist(toks[-1] if toks else "<s>") or {}
            # mass on affirmative-ish continuations, else chain-derived pseudo-random
            p = sum(v for w, v in d.items() if w in ("yes", "true", "is", "are", "have", "do"))
            base = p if p > 0 else 0.5
            out[:, j] = np.clip(base + self.rng.normal(0, 0.15, n_runs), 0.001, 0.999)
        return out
