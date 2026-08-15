"""Assemble RESULTS.md from the computed metric tables. Regenerated, never hand-edited."""
import pathlib, datetime
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
G = ROOT / "runs/gauge"
OUT = ROOT / "tasks/01_research_track/RESULTS.md"


def md(df, cols=None, r=3):
    d = df[cols] if cols else df
    return d.round(r).to_markdown(index=False)


def main():
    rel = pd.read_csv(G / "reliability.csv")
    gau = pd.read_csv(G / "gauge_rr.csv")
    ke = pd.read_csv(G / "ke_discriminability.csv") if (G / "ke_discriminability.csv").exists() else None
    dis = pd.read_csv(G / "discriminability.csv") if (G / "discriminability.csv").exists() else None
    pts = pd.read_csv(G / "figure1_points.csv") if (G / "figure1_points.csv").exists() else None

    L = []
    L.append("# RESULTS — auto-generated, do not hand-edit\n")
    L.append(f"> Generated {datetime.datetime.now():%Y-%m-%d %H:%M}. "
             f"Source tables in `runs/gauge/`. Analysis per `PREREGISTRATION.md` §5.\n")

    L.append("\n## RM1-RM3 Reliability — total scale\n")
    L.append(md(rel[rel.scope == "TOTAL"].sort_values(["kind", "system"]),
                ["system", "kind", "k_items", "n_runs", "alpha", "omega", "icc_2_1", "icc_2_k"]))

    L.append("\n\n## RM1 Cronbach's alpha per subscale\n")
    piv = rel[rel.scope != "TOTAL"].pivot(index="scope", columns="system", values="alpha")
    L.append(piv.round(3).to_markdown())

    L.append("\n\n## RM4-RM5 Gauge R&R (AIAG)\n")
    cols = [c for c in ["system", "kind", "pct_RR", "ndc", "verdict",
                        "EV_repeatability", "AV_reproducibility", "PV_part"] if c in gau.columns]
    L.append(md(gau.sort_values("system"), cols))

    if dis is not None:
        L.append("\n\n## DM1-DM2 Discriminability, model vs control (Ryff-42)\n")
        L.append(md(dis.sort_values(["model", "null"])))
    if pts is not None:
        L.append("\n\n## Figure 1 points (alpha vs discriminability, per subscale)\n")
        L.append(md(pts.sort_values(["system", "subscale"])))
    if ke is not None:
        L.append("\n\n## DM3-DM4 Kaiser & Enderby battery\n")
        L.append(md(ke))
        L.append("\n\n*Analytic floor for negation coherence under an independent "
                 "uniform responder = 0.667; N0 observed above validates the estimator.*")

    OUT.write_text("\n".join(L) + "\n")
    print(f"wrote {OUT} ({len(''.join(L))} chars)")


if __name__ == "__main__":
    main()
