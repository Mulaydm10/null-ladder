"""D9: does the within-model alpha-vs-AUC inversion survive a change of administration?

See PREREGISTRATION.md D9 (committed before this ran). The design is fixed there and is NOT an
"n = 3 -> n = 5" upgrade:

  PRIMARY     three plain-administered independent models. Recomputed from the ORIGINAL
              figure1_points.csv and asserted against the published S3b-C value. Not replaced.
  ROBUSTNESS  the two chat arms, each analysed within itself. Reported separately.
  FIVE-ARM    descriptive only, labelled non-independent, no p-value -- Qwen-instruct and the 8B
              each appear twice, so averaging them would repeat the nesting error S3b-C fixed.

GUARD: this script must never write figure1_points.csv, which feeds analyze_subscale.py.
"""
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import analyze as A
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/gauge"
NULL_REF = "N1b_keyed_intercept"
B_PERM, SEED = 200_000, 20260815
PUBLISHED_PRIMARY = -0.562          # RESULTS.md S3b-C, to 3 dp
FILES = ["responses_nulls.csv", "responses_models.csv", "responses_8b_ryff.csv",
         "responses_1p5b_ryff_chat.csv", "responses_8b_ryff_chat.csv"]
CHAT = ["Qwen2.5-1.5B-Instruct-chat", "Llama-3.1-8B-Instruct-Q4-chat"]


def subscale_points(df, rel):
    """(system, subscale) -> alpha, AUC against the keyed null, for every model arm."""
    null = df[df.system == NULL_REF]
    rows = []
    for s, g in df[df.kind == "model"].groupby("system"):
        for sub in sorted(g.subscale.unique()):
            r = rel[(rel.system == s) & (rel.scope == sub)]
            if r.empty:
                continue
            rows.append(dict(system=s, subscale=sub, alpha=float(r.alpha.iloc[0]),
                             auc=M.auc(g[g.subscale == sub].scored.values,
                                       null[null.subscale == sub].scored.values)))
    return pd.DataFrame(rows)


def within(d, systems):
    return {s: spearmanr(d[d.system == s].alpha.values,
                         d[d.system == s].auc.values).statistic for s in systems}


def perm_p(d, systems, rng, B):
    A_ = {s: d[d.system == s].alpha.values for s in systems}
    U_ = {s: d[d.system == s].auc.values for s in systems}
    obs = float(np.mean([spearmanr(A_[s], U_[s]).statistic for s in systems]))
    null = np.array([np.mean([spearmanr(A_[s], rng.permutation(U_[s])).statistic
                              for s in systems]) for _ in range(B)])
    return obs, float((np.abs(null) >= abs(obs)).mean())


def main():
    rng = np.random.default_rng(SEED)

    # ---- PRIMARY: untouched, recomputed from the original file and checked ----
    prim = pd.read_csv(OUT / "figure1_points.csv")
    ps = sorted(prim.system.unique())
    assert not any(s in ps for s in CHAT), "figure1_points.csv is contaminated with chat arms"
    p_obs, p_p = perm_p(prim, ps, np.random.default_rng(SEED), B_PERM)
    assert abs(p_obs - PUBLISHED_PRIMARY) < 5e-4, \
        f"R3 FAILED: primary moved, {p_obs:.4f} vs published {PUBLISHED_PRIMARY}"
    print(f"PRIMARY (3 plain arms, unchanged): mean rho = {p_obs:.3f}, perm p = {p_p:.3f}")
    print(f"  R3 ok: matches the published S3b-C value ({PUBLISHED_PRIMARY})")

    # ---- ROBUSTNESS: the two chat arms ----
    df = pd.concat([pd.read_csv(OUT / f) for f in FILES], ignore_index=True)
    df = df[df.battery == "ryff42"] if "battery" in df else df
    df = A.score(df)
    rel = A.reliability_table(df)
    pts = subscale_points(df, rel)
    p = OUT / "subscale_points_all.csv"
    assert p.name != "figure1_points.csv"
    pts.to_csv(p, index=False)

    rho_chat = within(pts, CHAT)
    print("\nROBUSTNESS -- each chat arm within itself:")
    for s in CHAT:
        g = pts[pts.system == s].sort_values("alpha")
        lo, hi = g.iloc[0], g.loc[g.auc.idxmax()]
        print(f"  {s:32s} rho = {rho_chat[s]:+.3f}   "
              f"lowest-alpha={lo.subscale} (a={lo.alpha:.3f}, auc={lo.auc:.3f})   "
              f"best-auc={hi.subscale} (a={hi.alpha:.3f}, auc={hi.auc:.3f})")
    c_obs, c_p = perm_p(pts, CHAT, np.random.default_rng(SEED), B_PERM)
    print(f"  mean over the two chat arms: rho = {c_obs:.3f}, stratified permutation p = {c_p:.3f}")

    k = sum(pts[pts.system == s].alpha.idxmin() == pts[pts.system == s].auc.idxmax()
            for s in CHAT)

    # ---- FIVE-ARM: descriptive only, no p-value ----
    allsys = sorted(pts.system.unique())
    rho_all = within(pts, allsys)
    print("\nFIVE-ARM (descriptive only -- arms are NOT independent, no p-value):")
    for s in allsys:
        print(f"  {s:32s} rho = {rho_all[s]:+.3f}")
    print(f"  unweighted mean across five non-independent arms = "
          f"{np.mean(list(rho_all.values())):.3f}")

    pd.DataFrame([{"scope": "primary_3_plain_arms", "mean_rho": p_obs, "perm_p": p_p,
                   "independent": True},
                  {"scope": "robustness_2_chat_arms", "mean_rho": c_obs, "perm_p": c_p,
                   "independent": True},
                  {"scope": "five_arms_descriptive", "mean_rho": float(np.mean(list(rho_all.values()))),
                   "perm_p": np.nan, "independent": False}]).to_csv(
        OUT / "metrics_subscale_robustness.csv", index=False)

    r1 = all(v < 0 for v in rho_chat.values())
    print("\n" + "=" * 74)
    print("PRE-REGISTERED PREDICTIONS (PREREGISTRATION.md D9)")
    print("=" * 74)
    print(f"R1  rho negative in EACH chat arm ......... {'PASS' if r1 else '*** FAIL ***'}  "
          f"({', '.join(f'{v:+.3f}' for v in rho_chat.values())})")
    print(f"R2  lowest-alpha = best discriminator ..... {'PASS' if k == 2 else 'FAIL'}  ({k}/2 arms)")
    print(f"R3  primary statistic unchanged ........... PASS  ({p_obs:.3f})")
    print("=" * 74)
    if not r1 and all(v > 0 for v in rho_chat.values()):
        print("R1 FAILED IN BOTH ARMS. Per D9, S3b-C is established only under plain-completion")
        print("administration, and CLAIMS.md §4a must carry that as an explicit limitation.")
    print("SUBSCALE ROBUSTNESS COMPLETE", flush=True)


if __name__ == "__main__":
    main()
