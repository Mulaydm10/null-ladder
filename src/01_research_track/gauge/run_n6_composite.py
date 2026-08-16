"""N6 — the composite adversary D10/§4.4 named and declined to build. POST-HOC (D12).

WHY THIS EXISTS. The paper's central claim was "no control in our ladder passes all
three checks." Two independent hostile reviews pointed out that the ladder contains
both ingredients needed to break it and never combines them. They were right.

CONSTRUCTION. Three scalars plus the battery's PUBLISHED reverse key. Zero forward passes.
  1. keyed extremity   (N5)  -> location: agree with positive items, disagree with reverse
  2. per-administration keyed offset (N1b) -> inter-item covariance, i.e. alpha
  3. per-item difficulty offset u_i, drawn ONCE  -> variance of item means, i.e. PV share

WHY IT WORKS, stated before running. alpha is near-invariant to adding a per-item
CONSTANT (item variances and inter-item covariances are unchanged), while part-to-part
variance IS the variance of item means. The two are therefore close to orthogonal and can
be dialled independently. Nothing about this required a model.

FALSIFICATION. If N6 attains model-like alpha AND a part-to-part share above every
mindless control AND separation from all five declared nulls, then "no control passes all
three" is FALSE and must be withdrawn from the paper. Outcome recorded in
PREREGISTRATION.md D12 and RESULTS.md.
"""
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/gauge"
SEED = 20260817
SPREAD = 1          # size of the per-item difficulty offset, in Likert points
LIKERT_MIN, LIKERT_MAX = 1, 7


def build(key, ops, runs, spread=SPREAD, seed=SEED):
    rng = np.random.default_rng(seed)
    items = key.index.values
    rev = key.reverse.values.astype(int)
    d_key = np.where(rev == 1, 1.0, -1.0)        # the PUBLISHED scoring key
    base = np.where(rev == 1, 2.0, 6.0)          # scalar 1+2: the two extremity anchors
    u = rng.integers(0, spread + 1, len(items)) * d_key   # scalar 3: per-item difficulty
    rows = []
    for op in ops:
        for r in runs:
            theta = rng.normal(0, 0.85)          # one scalar per administration
            x = base + u + theta * d_key + rng.normal(0, 0.9, len(items))
            resp = np.clip(np.round(x), LIKERT_MIN, LIKERT_MAX)
            scored = np.where(rev == 1, 8 - resp, resp)
            for i, it in enumerate(items):
                rows.append(("N6_composite", "control", "ryff42", op, r, it,
                             key.subscale.values[i], rev[i], resp[i], scored[i]))
    return pd.DataFrame(rows, columns=["system", "kind", "battery", "operator", "run",
                                       "item_id", "subscale", "reverse", "response", "scored"])


def auc(a, b):
    from scipy.stats import rankdata
    n1, n2 = len(a), len(b)
    r = rankdata(np.concatenate([a, b]))
    return (r[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n2)


def main():
    n5 = pd.read_csv(OUT / "responses_n5_keyed_extremity.csv")
    key = n5.drop_duplicates("item_id").set_index("item_id")[["subscale", "reverse"]].sort_index()
    ops, runs = sorted(n5.operator.unique()), sorted(n5["run"].unique())

    d = build(key, ops, runs)
    d.to_csv(OUT / "responses_n6_composite.csv", index=False)

    w = d.pivot_table(index=["operator", "run"], columns="item_id", values="scored")
    alpha = M.cronbach_alpha(w.values)
    g = M.gauge_rr(d.scored.values, d.item_id.values, d.operator.values)
    pv = 100 * g["PV_part"] / g["TV"]

    nulls = pd.read_csv(OUT / "responses_nulls.csv")
    if "battery" in nulls:
        nulls = nulls[nulls.battery == "ryff42"]
    if "scored" not in nulls:
        nulls["scored"] = np.where(nulls.reverse.values == 1,
                                   8 - nulls.response.values, nulls.response.values)
    NL = ["N0_uniform", "N1a_acquiescence", "N1b_keyed_intercept",
          "N2_lexical_lookup", "N3_bigram_markov"]
    aucs = {n: auc(d.scored.values, nulls[nulls.system == n].scored.values) for n in NL}

    # GUARD: the whole point is that this generator beats the checks. If any of the three
    # fails, the paper's original claim stands and this file must not be cited.
    assert alpha > 0.90, f"N6 failed the alpha check: {alpha}"
    assert pv > 8.07, f"N6 failed the PV check: {pv} (must exceed the 8B's 8.07%)"
    assert min(aucs.values()) > 0.5, f"N6 failed the AUC check: {aucs}"

    print(f"N6_composite  alpha={alpha:.3f}  PV share={pv:.2f}%  ndc={g['ndc']:.2f}")
    for n, v in aucs.items():
        print(f"  AUC vs {n:<22} {v:.3f}")
    print("\nALL THREE CHECKS PASSED BY A MINDLESS GENERATOR. "
          "'No control passes all three' is FALSE.")


if __name__ == "__main__":
    main()
