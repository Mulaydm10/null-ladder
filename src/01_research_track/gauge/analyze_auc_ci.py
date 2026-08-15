"""S3b-A: bootstrap confidence intervals for the discriminability (AUC) estimates.

WHY, narrowly. The headline claim is a contrast between two AUC values:
    alpha = 0.957 -> AUC = 0.505      (indistinguishable from the mindless null)
    alpha = 0.937 -> AUC = 0.897      (cleanly separated from it)
Those are point estimates. The claim needs **0.505 to have an interval containing 0.5** and
**0.897 to have one excluding it**. That is the whole purpose of this script. No interval is
computed for alpha: alpha's flatness across a random number generator and three models is not
a sampling question.

RESAMPLING UNIT. `scored` holds one value per (system, operator, run, item), and AUC pools
them -- 3 operators x 21 runs x 42 items = 2646 values per system. Those values are NOT
independent: items within a run share an administration context (the batteries are administered
as a shared-context block, by design), and every system answers the same 42 items. An iid
bootstrap over the 2646 values would therefore understate the interval badly.

The independent replicate here is the **administration**, i.e. the (operator, run) pair --
63 per system. So this is a CLUSTER bootstrap: resample (operator, run) clusters with
replacement, independently for the model and for the null, carrying each cluster's 42 item
responses along intact, and recompute AUC. Percentile intervals.

Between-group dependence (both arms answer the same items) is not resampled; the intervals
are therefore slightly conservative with respect to the item factor, which is the safe
direction for a claim of the form "this interval excludes 0.5".
"""
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import analyze as A
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]
B = 4000
SEED = 20260815
FILES = ["responses_nulls.csv", "responses_models.csv", "responses_8b_ryff.csv"]


def clusters(g):
    """List of arrays of scored values, one array per (operator, run) administration."""
    return [c.scored.values for _, c in g.groupby(["operator", "run"], sort=True)]


def boot_auc(ca, cb, rng, B):
    na, nb = len(ca), len(cb)
    out = np.empty(B)
    for i in range(B):
        a = np.concatenate([ca[j] for j in rng.integers(0, na, na)])
        b = np.concatenate([cb[j] for j in rng.integers(0, nb, nb)])
        out[i] = M.auc(a, b)
    return out


def main():
    rng = np.random.default_rng(SEED)
    df = pd.concat([pd.read_csv(ROOT / "runs/gauge" / f) for f in FILES],
                   ignore_index=True)
    df = A.score(df)
    df = df[df.battery == "ryff42"] if "battery" in df else df

    models = sorted(df[df.kind == "model"].system.unique())
    nulls = sorted(df[df.kind == "control"].system.unique())
    cl = {s: clusters(g) for s, g in df.groupby("system")}

    rows = []
    for m in models:
        for n in nulls:
            a = df[df.system == m].scored.values
            b = df[df.system == n].scored.values
            point = M.auc(a, b)
            bs = boot_auc(cl[m], cl[n], rng, B)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            rows.append(dict(
                model=m, null=n, auc=point, ci_lo=lo, ci_hi=hi,
                excludes_0p5=bool(lo > 0.5 or hi < 0.5),
                n_clusters_model=len(cl[m]), n_clusters_null=len(cl[n]),
                B=B))
            print(f"{m:28s} vs {n:20s} AUC={point:.3f}  95% CI "
                  f"[{lo:.3f}, {hi:.3f}]  {'EXCLUDES 0.5' if lo>0.5 or hi<0.5 else 'contains 0.5'}",
                  flush=True)

    out = pd.DataFrame(rows)
    p = ROOT / "runs/gauge/metrics_auc_ci.csv"
    out.to_csv(p, index=False)
    print(f"\nwrote {p}")
    print("AUC CI COMPLETE", flush=True)


if __name__ == "__main__":
    main()
