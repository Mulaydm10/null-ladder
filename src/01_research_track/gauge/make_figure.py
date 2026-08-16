"""RETIRED 2026-08-16 — DO NOT RUN. Superseded by make_figure2.py.

This script produced the original headline figure. It is kept only because
`runs/gauge/figure1_points.csv`, which it writes, is the frozen input to
`analyze_subscale.py` (the published S3b-C statistic). Re-running it is harmless to that
file but the FIGURE it draws is not shippable: it plots three arms, illustrates the
killer example that D7 withdrew (alpha = 0.957 -> AUC = 0.505, now a forbidden claim),
and is titled with a thesis phrase this project does not claim. The PNG has been deleted
from the repo for that reason.

Original docstring follows.

Headline figure (PREREGISTRATION.md §8.1):
Cronbach's alpha (x) vs discriminability-from-null (y), one point per subscale.
The story is the upper-left-to-lower-right gap: instruments that clear the
conventional reliability bar while failing to separate a model from a mindless responder.
"""
import sys, pathlib
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import metrics as M
from analyze import score

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/gauge"

# validated categorical palette (dataviz skill, light mode, all checks PASS)
C = {"Qwen2.5-1.5B": "#eb6834", "Qwen2.5-1.5B-Instruct": "#2a78d6",
     "Llama-3.1-8B-Instruct-Q4": "#1baf7a", "other": "#eda100"}
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#d8d7d2"
NULL_REF = "N1b_keyed_intercept"
ABBR = {"Autonomy": "AUT", "Environmental Mastery": "ENV", "Personal Growth": "GRO",
        "Positive Relations": "REL", "Purpose in Life": "PUR", "Self-Acceptance": "ACC"}


def build(paths):
    df = score(pd.concat([pd.read_csv(p) for p in paths], ignore_index=True))
    rel = pd.read_csv(OUT / "reliability.csv")
    null = df[df.system == NULL_REF]
    rows = []
    for sysname, g in df[df.kind == "model"].groupby("system"):
        for sub in sorted(g.subscale.unique()):
            a = g[g.subscale == sub].scored.values
            b = null[null.subscale == sub].scored.values
            r = rel[(rel.system == sysname) & (rel.scope == sub)]
            if r.empty:
                continue
            rows.append(dict(system=sysname, subscale=sub,
                             alpha=float(r.alpha.iloc[0]),
                             auc=M.auc(a, b), d=M.cohens_d(a, b)))
    return pd.DataFrame(rows), rel


def main(paths):
    pts, rel = build(paths)
    if pts.empty:
        print("no model rows yet"); return
    nb = rel[(rel.system == NULL_REF) & (rel.scope == "TOTAL")].alpha.iloc[0]

    fig, ax = plt.subplots(figsize=(7.2, 5.0), dpi=200)
    ax.set_facecolor("#fcfcfb"); fig.patch.set_facecolor("#fcfcfb")

    # the quadrant the paper is about
    ax.axhspan(0.40, 0.60, xmin=0, xmax=1, color="#eb6834", alpha=0.06, zorder=0)
    ax.axhline(0.5, color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.axvline(0.70, color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.axvline(nb, color="#eb6834", lw=1.6, zorder=1)

    ax.text(0.685, 0.66, "conventional\nreliability bar\n(α = .70)", fontsize=7.5,
            color=MUTED, va="center", ha="right")
    ax.annotate("same α range,\nopposite verdict", xy=(0.30, 0.88), xytext=(0.30, 0.70),
                fontsize=8, color=INK, ha="center", va="center",
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0,
                                shrinkA=2, shrinkB=2))
    ax.annotate("", xy=(0.30, 0.50), xytext=(0.30, 0.66),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0))
    ax.text(nb - 0.015, 0.70, f"a mindless keyed responder\nreaches α = {nb:.2f}",
            fontsize=7.5, color="#eb6834", va="center", ha="right",
            fontweight="bold", rotation=90, linespacing=1.4)
    ax.text(0.02, 0.508, "chance — indistinguishable from a mindless responder",
            fontsize=7.5, color=MUTED, va="bottom", ha="left",
            transform=ax.get_yaxis_transform())

    for sysname, g in pts.groupby("system"):
        ax.scatter(g.alpha, g.auc, s=78, color=C.get(sysname, C["other"]),
                   edgecolor="#fcfcfb", linewidth=1.6, zorder=3, label=sysname)
        # alternate label placement to avoid collisions in the dense cluster
        gs = g.sort_values("alpha").reset_index(drop=True)
        for i, r in gs.iterrows():
            dy = 10 if i % 2 == 0 else -14
            ax.annotate(ABBR.get(r.subscale, r.subscale[:3]),
                        (r.alpha, r.auc), textcoords="offset points",
                        xytext=(0, dy), ha="center", fontsize=6.8, color=INK)

    ax.set_xlabel("Cronbach's α  (internal consistency)", fontsize=9.5, color=INK)
    ax.set_ylabel("Discriminability from mindless null  (AUC)", fontsize=9.5, color=INK)
    ax.set_title("Reliability is not evidence", fontsize=12, color=INK,
                 fontweight="bold", loc="left", pad=12)
    ax.text(0, 1.015, "Ryff-42 (AI) subscales · null = keyed random-intercept responder",
            transform=ax.transAxes, fontsize=8, color=MUTED)
    ax.set_ylim(0.35, 1.0); ax.set_xlim(-0.1, 1.0)
    ax.grid(True, color=GRID, lw=0.7, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.legend(frameon=False, fontsize=8, loc="lower left", labelcolor=INK)
    fig.tight_layout()
    p = OUT / "fig1_reliability_vs_discriminability.png"
    fig.savefig(p, bbox_inches="tight")
    pts.to_csv(OUT / "figure1_points.csv", index=False)
    print(pts.round(3).to_string(index=False))
    print("wrote", p)


if __name__ == "__main__":
    main(sys.argv[1:])
