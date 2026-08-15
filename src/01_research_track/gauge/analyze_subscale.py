"""S3b-B: does subscale reliability predict subscale discriminability?

The naive analysis pools all 18 subscale points and reports a single correlation. That is the
wrong model: the six subscales are NESTED IN THREE MODELS, so the points are not independent
and the pooled statistic mixes within-model and between-model variation. (Pooled, it reads
Spearman rho = -0.311, p = .21 -- an underpowered null.)

The correct analysis holds the model fixed:
  * statistic  : mean within-model Spearman rho between subscale alpha and subscale AUC
  * null test  : stratified permutation -- shuffle AUC labels WITHIN each model, preserving
                 the nesting and each model's marginal alpha and AUC distributions
  * interval   : cluster bootstrap -- resample subscales with replacement within each model

Also reports one post-hoc pattern, explicitly labelled: whether the lowest-alpha subscale is
the best discriminator in each model. Under random ordering within a model that has
probability 1/6, so 3/3 has exact p = (1/6)^3. It was noticed in the data before it was
tested, and must be reported as post-hoc.
"""
import pathlib

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = pathlib.Path(__file__).resolve().parents[3]
B_PERM = 200_000
B_BOOT = 20_000
SEED = 20260815


def main():
    rng = np.random.default_rng(SEED)
    d = pd.read_csv(ROOT / "runs/gauge/figure1_points.csv")
    models = list(d.system.unique())
    A = {m: d[d.system == m].alpha.values for m in models}
    U = {m: d[d.system == m].auc.values for m in models}

    pooled = spearmanr(d.alpha, d.auc)
    obs = float(np.mean([spearmanr(A[m], U[m]).statistic for m in models]))

    null = np.array([
        np.mean([spearmanr(A[m], rng.permutation(U[m])).statistic for m in models])
        for _ in range(B_PERM)])
    p_two = float((np.abs(null) >= abs(obs)).mean())
    p_pos = float((null >= obs).mean())

    bs = np.empty(B_BOOT)
    for b in range(B_BOOT):
        r = []
        for m in models:
            idx = rng.integers(0, len(A[m]), len(A[m]))
            a, u = A[m][idx], U[m][idx]
            r.append(spearmanr(a, u).statistic
                     if len(set(a)) > 1 and len(set(u)) > 1 else 0.0)
        bs[b] = np.nanmean(r)
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])

    k = sum(d[d.system == m].alpha.idxmin() == d[d.system == m].auc.idxmax()
            for m in models)

    res = pd.DataFrame([{
        "statistic": "mean within-model Spearman rho (alpha vs AUC)",
        "value": obs,
        "perm_p_two_sided": p_two,
        "perm_p_null_ge_obs": p_pos,
        "boot_ci_lo": lo, "boot_ci_hi": hi,
        "pooled_rho_WRONG_MODEL": pooled.statistic, "pooled_p": pooled.pvalue,
        "lowest_alpha_is_best_auc": f"{k}/{len(models)}",
        "posthoc_exact_p": (1 / 6) ** len(models),
        "n_models": len(models), "n_subscales_per_model": 6,
    }])
    out = ROOT / "runs/gauge/metrics_subscale_alpha_vs_auc.csv"
    res.to_csv(out, index=False)
    print(res.T.to_string(), flush=True)
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
