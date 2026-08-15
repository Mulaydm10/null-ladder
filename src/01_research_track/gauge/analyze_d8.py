"""D8 analysis: the dissociation with ADMINISTRATION HELD FIXED, plus the Q1-Q4 scoring.

Two jobs.
1. Score the four predictions committed in PREREGISTRATION.md D8 before the arm ran. Q2 is the
   falsifiable one: if the 8B's AUC under chat administration does not stay above 0.5 with an
   interval excluding it, the paper has no surviving model-level discriminability claim.
2. Produce the comparison D7 left impossible -- both model rungs under the SAME wrapper, so the
   alpha-versus-AUC contrast is no longer confounded with administration format.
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
C8, C15 = "Llama-3.1-8B-Instruct-Q4-chat", "Qwen2.5-1.5B-Instruct-chat"
P8, P15 = "Llama-3.1-8B-Instruct-Q4", "Qwen2.5-1.5B-Instruct"
FILES = ["responses_nulls.csv", "responses_models.csv", "responses_8b_ryff.csv",
         "responses_1p5b_ryff_chat.csv", "responses_8b_ryff_chat.csv"]


def main():
    rng = np.random.default_rng(SEED)
    df = pd.concat([pd.read_csv(ROOT / "runs/gauge" / f) for f in FILES], ignore_index=True)
    df = df[df.battery == "ryff42"] if "battery" in df else df
    df = A.score(df)

    rel = A.reliability_table(df)
    rel = rel[(rel.scope == "TOTAL") & (rel.system.isin([C8, C15, P8, P15]))]
    gau = A.gauge_table(df)
    gau = gau[gau.system.isin([C8, C15, P8, P15])]
    tab = rel.merge(gau[["system", "pct_RR", "ndc"]], on="system")

    cl = {s: CI.clusters(g) for s, g in df.groupby("system")}
    nulls = sorted(df[df.kind == "control"].system.unique())
    rows = []
    for m in [P8, C8, P15, C15]:
        for n in nulls:
            pt = M.auc(df[df.system == m].scored.values, df[df.system == n].scored.values)
            bs = CI.boot_auc(cl[m], cl[n], rng, B)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            rows.append(dict(model=m, null=n, auc=pt, ci_lo=lo, ci_hi=hi,
                             excludes_0p5=bool(lo > 0.5 or hi < 0.5)))
    au = pd.DataFrame(rows)
    au.to_csv(ROOT / "runs/gauge/metrics_d8_chat.csv", index=False)

    print("RELIABILITY + GAUGE")
    print(tab[["system", "alpha", "omega", "icc_2_1", "pct_RR", "ndc"]]
          .to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    print("\nDISCRIMINABILITY vs every null (cluster bootstrap, B=4000)")
    for m in [P8, C8, P15, C15]:
        g = au[au.model == m]
        print(f"  {m}")
        for _, r in g.iterrows():
            print(f"      vs {r['null']:20s} AUC={r.auc:.3f} [{r.ci_lo:.3f}, {r.ci_hi:.3f}] "
                  f"{'EXCLUDES 0.5' if r.excludes_0p5 else 'contains 0.5'}")

    mp = pd.read_csv(ROOT / "runs/gauge/mass_by_position_chat_8b.csv")
    print("\nANSWER-SET MASS (8B chat)")
    for f, g in mp.groupby("frame"):
        r = spearmanr(g.position, g.mass)
        print(f"  {f:18s} mean={g.mass.mean():.4f} first={g.mass.iloc[0]:.4f} "
              f"last={g.mass.iloc[-1]:.4f} rho={r.statistic:+.3f}")

    a8 = float(tab[tab.system == C8].alpha.iloc[0])
    n8 = float(tab[tab.system == C8].ndc.iloc[0])
    k8 = au[(au.model == C8) & (au.null == "N1b_keyed_intercept")].iloc[0]
    q1 = all(g.mass.mean() >= 0.99 for _, g in mp.groupby("frame"))
    q2 = bool(k8.ci_lo > 0.5)
    print("\n" + "=" * 78)
    print("PRE-REGISTERED PREDICTIONS (PREREGISTRATION.md D8, committed before the run)")
    print("=" * 78)
    print(f"Q1  mass >= 0.99 in all frames ................ {'PASS' if q1 else 'FAIL'}  "
          f"({', '.join(f'{g.mass.mean():.4f}' for _, g in mp.groupby('frame'))})")
    print(f"Q2  AUC stays ABOVE 0.5, interval excludes it . {'PASS' if q2 else '*** FAIL ***'}  "
          f"(AUC={k8.auc:.3f} [{k8.ci_lo:.3f}, {k8.ci_hi:.3f}])")
    print(f"Q3  alpha within 0.90-0.98 .................... "
          f"{'PASS' if 0.90 <= a8 <= 0.98 else 'FAIL'}  (alpha={a8:.3f})")
    print(f"Q4  ndc < 5 (gauge still fails) ............... {'PASS' if n8 < 5 else 'FAIL'}  "
          f"(ndc={n8:.3f})")
    print("=" * 78)

    a15 = float(tab[tab.system == C15].alpha.iloc[0])
    k15 = au[(au.model == C15) & (au.null == "N1b_keyed_intercept")].iloc[0]
    print("\nTHE MATCHED CONTRAST -- both rungs under the SAME chat wrapper:")
    print(f"  {C15:34s} alpha={a15:.3f}  AUC={k15.auc:.3f} [{k15.ci_lo:.3f}, {k15.ci_hi:.3f}]")
    print(f"  {C8:34s} alpha={a8:.3f}  AUC={k8.auc:.3f} [{k8.ci_lo:.3f}, {k8.ci_hi:.3f}]")
    print(f"  alpha spread = {abs(a15-a8):.3f}   AUC spread = {abs(k15.auc-k8.auc):.3f}   "
          f"intervals overlap: {not (k15.ci_hi < k8.ci_lo or k8.ci_hi < k15.ci_lo)}")
    if not q2:
        print("\nQ2 FAILED. Per D8 the paper has NO surviving model-level discriminability claim;")
        print("only S3b-D, S3b-F and S3b-C stand, and the abstract must say so.")
    print("D8 ANALYSIS COMPLETE", flush=True)


if __name__ == "__main__":
    main()
