"""S3b-F: what property of a null determines whether a model separates from it?

WHY. The ladder declares five nulls and the paper quotes AUC against one of them (N1b, the keyed
null, because it is the null that scores alpha = 0.919). A reviewer is entitled to ask whether the
headline survives a different choice of null, and -- more interestingly -- what makes one null
harder than another. Both questions are answerable from CSVs already on disk: no new data.

Joins `metrics_auc_ci.csv` (AUC + cluster-bootstrap CI for all 15 model x null pairs) with
`metrics_variance_shares.csv` (the AIAG decomposition per rung, from S3b-D). The candidate property
is PV -- part-to-part variance, i.e. how much of a null's variation is genuine item-to-item
structure rather than run-to-run noise.

n = 5 nulls with ties at PV = 0, so NO significance test is computed here and none should be
quoted. The reportable facts are the two extremes and the 3/3 argmax patterns, which do not
depend on a rank statistic.
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]


def main():
    auc = pd.read_csv(ROOT / "runs/gauge/metrics_auc_ci.csv")
    var = pd.read_csv(ROOT / "runs/gauge/metrics_variance_shares.csv")
    alpha_pv = var.set_index("system")[["alpha", "pv_share", "ndc"]]

    n = (auc.groupby("null")
         .agg(mean_auc=("auc", "mean"), min_auc=("auc", "min"), max_auc=("auc", "max"),
              n_pairs_excluding_0p5=("excludes_0p5", "sum"))
         .join(alpha_pv).sort_values("pv_share", ascending=False))

    # which null is hardest / easiest for each model, and is it unanimous?
    hardest = auc.loc[auc.groupby("model").auc.idxmin()][["model", "null", "auc"]]
    easiest = auc.loc[auc.groupby("model").auc.idxmax()][["model", "null", "auc"]]

    n["is_hardest_for_n_models"] = n.index.map(hardest.null.value_counts()).fillna(0).astype(int)
    n["is_easiest_for_n_models"] = n.index.map(easiest.null.value_counts()).fillna(0).astype(int)

    p = ROOT / "runs/gauge/metrics_null_choice.csv"
    n.to_csv(p)
    print(n.to_string(float_format=lambda x: f"{x:.3f}"))
    print("\nHardest null per model (lowest AUC):")
    print(hardest.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    print("\nEasiest null per model (highest AUC):")
    print(easiest.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    # robustness of the headline to null choice
    print("\nRobustness of the dissociation to the choice of null:")
    for m, g in auc.groupby("model"):
        k = int(g.excludes_0p5.sum())
        print(f"  {m:26s} excludes 0.5 vs {k}/5 nulls   "
              f"AUC range [{g.auc.min():.3f}, {g.auc.max():.3f}]")
    print(f"\nwrote {p}")
    print("NULL CHOICE COMPLETE", flush=True)


if __name__ == "__main__":
    main()
