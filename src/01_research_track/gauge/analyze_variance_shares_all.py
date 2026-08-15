"""Variance shares across all eight rungs PLUS the two chat arms (D7, D8).

S3b-D established the mechanism on the original ladder: alpha rewards a component common to the
items, so it rises when items fail to differentiate and falls when they do. D8 produced the sharpest
test of that, unplanned -- chat administration moved the 8B's alpha from 0.937 to 0.724, and this
says why. Same decomposition as analyze_variance_shares.py, recomputed over the full response set
so the two chat arms are included.
"""
import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import analyze as A

ROOT = pathlib.Path(__file__).resolve().parents[3]
FILES = ["responses_nulls.csv", "responses_models.csv", "responses_8b_ryff.csv",
         "responses_1p5b_ryff_chat.csv", "responses_8b_ryff_chat.csv"]


def main():
    d = pd.concat([pd.read_csv(ROOT / "runs/gauge" / f) for f in FILES], ignore_index=True)
    d = d[d.battery == "ryff42"] if "battery" in d else d
    d = A.score(d)

    rel = A.reliability_table(d)
    rel = rel[rel.scope == "TOTAL"][["system", "alpha", "omega", "icc_2_1"]]
    g = A.gauge_table(d)
    for c, s in [("EV_repeatability", "ev_share"), ("AV_reproducibility", "av_share"),
                 ("PV_part", "pv_share")]:
        g[s] = 100 * g[c] / g.TV
    out = (g.merge(rel, on="system")
           [["system", "kind", "alpha", "omega", "icc_2_1", "ev_share", "av_share",
             "pv_share", "pct_RR", "ndc"]]
           .sort_values("pv_share", ascending=False))
    p = ROOT / "runs/gauge/metrics_variance_shares_all.csv"
    out.to_csv(p, index=False)
    print(out.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    print(f"\nwrote {p}")

    m = out[out.kind == "model"]
    print("\nAcross the four model arms, alpha vs part-to-part variance:")
    print(f"  PV high->low:    {list(m.sort_values('pv_share', ascending=False).system)}")
    print(f"  alpha low->high: {list(m.sort_values('alpha').system)}")
    print("VARIANCE SHARES (ALL) COMPLETE", flush=True)


if __name__ == "__main__":
    main()
