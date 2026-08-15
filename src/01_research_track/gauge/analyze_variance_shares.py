"""S3b-C: re-present the Gauge R&R as the answer to "why does alpha stay high?"

No new data. `gauge_rr.csv` already holds the AIAG decomposition (EV / AV / interaction /
PV / GRR / TV) for all eight rungs; this script converts those variance components into
shares of total variation, which is the form the argument needs.

THE POINT. Cronbach's alpha and an AIAG gauge study are computed on the same responses but
disagree about what the unit of analysis is:
  * alpha treats an ADMINISTRATION as a subject and items as its indicators, so
    between-administration variance is signal;
  * MSA treats an ITEM as the part being measured and an administration as one repeated
    measurement of it, so between-administration variance is measurement error.
Both readings are internally correct. That is why alpha can be 0.92 while %R&R is 100%:
the variance alpha counts as reliability is the variance MSA prices as error.

The keyed null (N1b) makes this a construction proof rather than an empirical coincidence.
`responders.py` draws one scalar theta per administration and applies it to all 42 items
through the published keying, plus iid noise -- there is NO item-specific parameter, so its
part-to-part variance is identically zero. The decomposition recovers that (PV = 0.000), and
it still scores alpha = 0.919.

Columns are variances; AIAG's %R&R is a ratio of standard deviations, hence sqrt() below.
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]

ALPHA = {  # from RESULTS.md RM1-RM3, runs/gauge/metrics_reliability.csv
    "N0_uniform": 0.058, "N1a_acquiescence": -0.715, "N1b_keyed_intercept": 0.919,
    "N2_lexical_lookup": -0.606, "N3_bigram_markov": -1.621,
    "Llama-3.1-8B-Instruct-Q4": 0.937, "Qwen2.5-1.5B": 0.946,
    "Qwen2.5-1.5B-Instruct": 0.957,
}


def main():
    d = pd.read_csv(ROOT / "runs/gauge/gauge_rr.csv")
    for c, s in [("EV_repeatability", "ev_share"), ("AV_reproducibility", "av_share"),
                 ("interaction", "int_share"), ("PV_part", "pv_share")]:
        d[s] = 100 * d[c] / d.TV
    d["alpha"] = d.system.map(ALPHA)
    d["pct_RR_check"] = 100 * (d.GRR ** 0.5) / (d.TV ** 0.5)
    assert (d.pct_RR_check - d.pct_RR).abs().max() < 1e-6, "variance/SD convention mismatch"

    out = d[["system", "kind", "alpha", "ev_share", "av_share", "int_share", "pv_share",
             "pct_RR", "ndc"]].sort_values("pv_share", ascending=False)
    p = ROOT / "runs/gauge/metrics_variance_shares.csv"
    out.to_csv(p, index=False)
    print(out.to_string(index=False, float_format=lambda x: f"{x:.3f}"), flush=True)
    print(f"\nwrote {p}")

    m = out[out.kind == "model"]
    print("\nWithin the three models, alpha rank and PV-share rank (post-hoc, n=3):")
    print(f"  alpha order (high->low): {list(m.sort_values('alpha', ascending=False).system)}")
    print(f"  PV    order (high->low): {list(m.sort_values('pv_share', ascending=False).system)}")
    print("VARIANCE SHARES COMPLETE", flush=True)


if __name__ == "__main__":
    main()
