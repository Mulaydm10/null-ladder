"""D10: is our discriminability a location contrast? And does alpha = 0.724 survive an interval?

See PREREGISTRATION.md D10 (committed before this ran). Three checks:
  A  mean-centred AUC -- how much of the reported separation is location rather than structure
  B  N4_keyed_offset -- the null our own section 4e reasoning predicts but that was never run:
     two scalars plus the PUBLISHED reverse-key, with a nonzero location offset. Declared as an
     ORACLE null: the offset is matched to the 8B's scored mean, a number it could not know.
  C  cluster-bootstrap CI for Cronbach's alpha on the two headline arms. analyze_auc_ci.py asserts
     no interval is needed for alpha; that was true of the OLD headline (alpha flat while AUC moved)
     and is false of the current one, which is a claim about an alpha DIFFERENCE.
"""
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import analyze as A
import analyze_auc_ci as CI
import metrics as M
from responders import N1RandomIntercept

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/gauge"
FILES = ["responses_nulls.csv", "responses_models.csv", "responses_8b_ryff.csv",
         "responses_1p5b_ryff_chat.csv", "responses_8b_ryff_chat.csv"]
NULL = "N1b_keyed_intercept"
ARMS = ["Llama-3.1-8B-Instruct-Q4", "Llama-3.1-8B-Instruct-Q4-chat",
        "Qwen2.5-1.5B-Instruct", "Qwen2.5-1.5B-Instruct-chat"]
B, SEED = 4000, 20260816


def main():
    rng = np.random.default_rng(SEED)
    df = pd.concat([pd.read_csv(OUT / f) for f in FILES], ignore_index=True)
    df = df[df.battery == "ryff42"] if "battery" in df else df
    df = A.score(df)
    rows_items = [r for r in __import__("run_models").load_items()]
    direction = np.array([-1.0 if int(r["reverse"]) == 1 else 1.0 for r in rows_items])

    # ---------- CHECK A: how much of AUC is location? ----------
    print("CHECK A -- AUC before and after removing each system's own mean")
    cen = df.copy()
    cen["scored"] = cen.scored - cen.groupby("system").scored.transform("mean")
    for m in ARMS:
        raw = M.auc(df[df.system == m].scored.values, df[df.system == NULL].scored.values)
        ctr = M.auc(cen[cen.system == m].scored.values, cen[cen.system == NULL].scored.values)
        print(f"  {m:30s} AUC={raw:.3f}  mean-centred={ctr:.3f}  "
              f"|AUC-.5| {abs(raw-.5):.3f} -> {abs(ctr-.5):.3f}")

    # ---------- CHECK B: the null we never ran ----------
    target = float(df[df.system == "Llama-3.1-8B-Instruct-Q4"].response.mean())
    print(f"\nCHECK B -- N4_keyed_offset (oracle: offset matched to 8B raw mean {target:.2f})")
    frames = sorted(df.operator.unique())
    n4 = []
    for i, op in enumerate(frames):
        g = N1RandomIntercept(rho=0.30, mu=target, seed=900 + i)
        resp = g.likert(rows_items, n_runs=21, direction=direction)
        for run in range(21):
            for j, r in enumerate(rows_items):
                n4.append(dict(system="N4_keyed_offset", kind="control", battery="ryff42",
                               operator=op, run=run, item_id=int(r["item_id"]),
                               subscale=r["subscale"], reverse=int(r["reverse"]),
                               response=float(resp[run, j])))
    n4 = A.score(pd.DataFrame(n4))
    n4.to_csv(OUT / "responses_n4_keyed_offset.csv", index=False)

    X = np.vstack([A.wide(n4, op) for op in frames])
    a4 = M.cronbach_alpha(X)
    gr = M.gauge_rr(n4.scored.values, n4.item_id.values, n4.operator.values)
    print(f"  N4: alpha={a4:.3f}  scored mean={n4.scored.mean():.2f}  "
          f"PV share={100*gr['PV_part']/gr['TV']:.2f}%  ndc={gr['ndc']:.2f}")

    both = pd.concat([df, n4], ignore_index=True)
    cl = {s: CI.clusters(g) for s, g in both.groupby("system")}
    print("  AUC of each arm against N4 (cluster bootstrap):")
    res = []
    for m in ARMS:
        pt = M.auc(both[both.system == m].scored.values, n4.scored.values)
        bs = CI.boot_auc(cl[m], cl["N4_keyed_offset"], rng, B)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        old = M.auc(df[df.system == m].scored.values, df[df.system == NULL].scored.values)
        res.append(dict(model=m, auc_vs_N4=pt, ci_lo=lo, ci_hi=hi, auc_vs_N1b=old))
        print(f"    {m:30s} vs N4: {pt:.3f} [{lo:.3f}, {hi:.3f}]   (vs N1b was {old:.3f})")
    pd.DataFrame(res).to_csv(OUT / "metrics_d10_n4.csv", index=False)

    # ---------- CHECK C: bootstrap CI for alpha ----------
    print("\nCHECK C -- cluster-bootstrap CI for Cronbach's alpha")
    out = []
    for s in ["Qwen2.5-1.5B-Instruct-chat", "Llama-3.1-8B-Instruct-Q4-chat", NULL]:
        g = df[df.system == s]
        mats = [A.wide(g, op) for op in sorted(g.operator.unique())]
        Xs = np.vstack(mats)
        pooled = M.cronbach_alpha(Xs)
        r2 = np.random.default_rng(SEED)
        bs = np.array([M.cronbach_alpha(Xs[r2.integers(0, len(Xs), len(Xs))]) for _ in range(2000)])
        lo, hi = np.percentile(bs, [2.5, 97.5])
        per = [M.cronbach_alpha(m) for m in mats]
        out.append(dict(system=s, alpha=pooled, ci_lo=lo, ci_hi=hi,
                        per_frame=";".join(f"{x:.3f}" for x in per),
                        frames_below_0p70=int(sum(x < 0.70 for x in per))))
        print(f"  {s:30s} alpha={pooled:.3f} [{lo:.3f}, {hi:.3f}]  "
              f"per-frame {['%.3f' % x for x in per]}  below .70: {sum(x<0.70 for x in per)}/3")
    pd.DataFrame(out).to_csv(OUT / "metrics_d10_alpha_ci.csv", index=False)
    print("D10 COMPLETE", flush=True)


if __name__ == "__main__":
    main()
