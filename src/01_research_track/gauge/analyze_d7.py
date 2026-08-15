"""D7 analysis: does the alpha/AUC dissociation survive a well-formed administration?

Evaluates the four predictions committed in PREREGISTRATION.md D7 BEFORE the arm was run, and
prints each as PASS/FAIL against its stated threshold. P3 is the falsifiable one: if the
cluster-bootstrap interval for AUC vs the keyed null EXCLUDES 0.5, a material part of the headline
dissociation was a response-formatting artifact and the paper must say so.

Same estimator and same resampling unit as everywhere else: the administration, i.e. the
(operator, run) pair, resampled with replacement (see analyze_auc_ci.py for why an iid bootstrap
over individual responses would understate the interval).
"""
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import analyze as A
import analyze_auc_ci as CI
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]
B, SEED = 4000, 20260815
CHAT, PLAIN = "Qwen2.5-1.5B-Instruct-chat", "Qwen2.5-1.5B-Instruct"


def main():
    rng = np.random.default_rng(SEED)
    df = pd.concat([pd.read_csv(ROOT / "runs/gauge" / f) for f in
                    ["responses_nulls.csv", "responses_models.csv",
                     "responses_1p5b_ryff_chat.csv"]], ignore_index=True)
    df = A.score(df)

    rel = A.reliability_table(df)
    rel = rel[(rel.system.isin([CHAT, PLAIN])) & (rel.scope == "TOTAL")]
    print("RELIABILITY (total scale)")
    print(rel[["system", "alpha", "omega", "icc_2_1"]].to_string(index=False,
          float_format=lambda x: f"{x:.3f}"))

    gau = A.gauge_table(df)
    gau = gau[gau.system.isin([CHAT, PLAIN])]
    print("\nGAUGE R&R")
    print(gau[["system", "pct_RR", "ndc", "verdict"]].to_string(index=False,
          float_format=lambda x: f"{x:.3f}"))

    cl = {s: CI.clusters(g) for s, g in df.groupby("system")}
    nulls = sorted(df[df.kind == "control"].system.unique())
    rows = []
    print("\nDISCRIMINABILITY vs every null (cluster bootstrap, B=4000)")
    for m in [PLAIN, CHAT]:
        for n in nulls:
            pt = M.auc(df[df.system == m].scored.values, df[df.system == n].scored.values)
            bs = CI.boot_auc(cl[m], cl[n], rng, B)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            ex = bool(lo > 0.5 or hi < 0.5)
            rows.append(dict(model=m, null=n, auc=pt, ci_lo=lo, ci_hi=hi, excludes_0p5=ex, B=B))
            print(f"  {m:28s} vs {n:20s} AUC={pt:.3f} [{lo:.3f}, {hi:.3f}] "
                  f"{'EXCLUDES 0.5' if ex else 'contains 0.5'}")
    out = pd.DataFrame(rows)
    out.to_csv(ROOT / "runs/gauge/metrics_d7_chat.csv", index=False)

    mp = pd.read_csv(ROOT / "runs/gauge/mass_by_position_chat.csv")
    print("\nANSWER-SET MASS (chat administration)")
    for f, g in mp.groupby("frame"):
        r = spearmanr(g.position, g.mass)
        print(f"  {f:18s} mean={g.mass.mean():.4f} first={g.mass.iloc[0]:.4f} "
              f"last={g.mass.iloc[-1]:.4f} rho={r.statistic:+.3f} p={r.pvalue:.2g}")

    # ---- the pre-registered predictions, scored against their stated thresholds ----
    a_chat = float(rel[rel.system == CHAT].alpha.iloc[0])
    keyed = out[(out.model == CHAT) & (out.null == "N1b_keyed_intercept")].iloc[0]
    mass_ok = all(g.mass.mean() > 0.95 for _, g in mp.groupby("frame"))
    rhos = {f: spearmanr(g.position, g.mass).statistic for f, g in mp.groupby("frame")}
    old = {"frameA_direct": -0.789, "frameB_reflective": -0.655, "frameC_terse": -0.474}

    print("\n" + "=" * 78)
    print("PRE-REGISTERED PREDICTIONS (PREREGISTRATION.md D7, committed before the run)")
    print("=" * 78)
    print(f"P1  mass > 0.95 in all three frames ........... "
          f"{'PASS' if mass_ok else 'FAIL'}  "
          f"({', '.join(f'{g.mass.mean():.3f}' for _, g in mp.groupby('frame'))})")
    p2 = all(rhos[f] > old[f] for f in old)
    print(f"P2  positional decay flattens ................. {'PASS' if p2 else 'FAIL'}  "
          f"({', '.join(f'{old[f]:+.3f}->{rhos[f]:+.3f}' for f in sorted(old))})")
    p3 = not bool(keyed.excludes_0p5)
    print(f"P3  AUC interval still CONTAINS 0.5 ........... {'PASS' if p3 else '*** FAIL ***'}  "
          f"(AUC={keyed.auc:.3f} [{keyed.ci_lo:.3f}, {keyed.ci_hi:.3f}])")
    print(f"P4  alpha stays >= 0.90 ....................... "
          f"{'PASS' if a_chat >= 0.90 else 'FAIL'}  (alpha={a_chat:.3f})")
    print("=" * 78)
    if p3:
        print("P3 HELD: the dissociation survives a well-formed administration.")
    else:
        print("P3 FAILED. Per D7 the paper must state that a material part of the headline")
        print("dissociation was a response-formatting artifact, withdraw the killer example to")
        print("the 8B-vs-null contrast plus the administration-independent results (S3b-D, S3b-F,")
        print("S3b-C), and rewrite the abstract accordingly.")
    print("D7 ANALYSIS COMPLETE", flush=True)


if __name__ == "__main__":
    main()
