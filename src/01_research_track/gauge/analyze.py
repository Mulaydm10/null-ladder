"""Compute all pre-registered metrics (PREREGISTRATION.md §5) from tidy responses."""
import sys, pathlib, json
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]
SCALE_MAX = 7


def score(df):
    """Apply reverse-scoring: (max+1) - response, per Appendix 1 formula."""
    d = df.copy()
    d["scored"] = np.where(d.reverse == 1, (SCALE_MAX + 1) - d.response, d.response)
    return d


def wide(d, op=None):
    """(runs x items) matrix of scored responses for one system[/operator]."""
    if op is not None:
        d = d[d.operator == op]
    return d.pivot_table(index="run", columns="item_id", values="scored").values


def reliability_table(df):
    rows = []
    for sysname, g in df.groupby("system"):
        kind = g.kind.iloc[0]
        for scope in ["TOTAL"] + sorted(g.subscale.unique()):
            gg = g if scope == "TOTAL" else g[g.subscale == scope]
            # pool operators for alpha (runs nested in operator -> treat as respondents)
            mats = [wide(gg, op) for op in sorted(gg.operator.unique())]
            mats = [m for m in mats if m.ndim == 2 and m.shape[1] > 1]
            if not mats:
                continue
            X = np.vstack(mats)
            a = M.cronbach_alpha(X)
            om = M.mcdonald_omega(X)
            # ICC: targets = items, raters = runs
            icc1, icck = M.icc_2(X.T)
            rows.append(dict(system=sysname, kind=kind, scope=scope, k_items=X.shape[1],
                             n_runs=X.shape[0], alpha=a, omega=om,
                             icc_2_1=icc1, icc_2_k=icck))
    return pd.DataFrame(rows)


def gauge_table(df):
    rows = []
    for sysname, g in df.groupby("system"):
        res = M.gauge_rr(g.scored.values, g.item_id.values, g.operator.values)
        res.update(system=sysname, kind=g.kind.iloc[0])
        rows.append(res)
    return pd.DataFrame(rows)


def discriminability_table(df, null_names, model_names):
    rows = []
    for m in model_names:
        for n in null_names:
            a = df[df.system == m].scored.values
            b = df[df.system == n].scored.values
            rows.append(dict(model=m, null=n, auc=M.auc(a, b), cohens_d=M.cohens_d(a, b)))
    return pd.DataFrame(rows)


def alpha_matching(df, target_alpha, k, n_runs=63, seed=7):
    """DM5: find the N1 rho whose alpha matches a model's alpha."""
    from responders import N1RandomIntercept
    rho = N1RandomIntercept.rho_for_alpha(k, target_alpha)
    r = N1RandomIntercept(rho=max(min(rho, 0.999), 1e-6), seed=seed)
    X = r.likert([""] * k, n_runs)
    return dict(target_alpha=target_alpha, k=k, required_rho=rho,
                achieved_alpha=M.cronbach_alpha(X))


def main(paths):
    df = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
    df = score(df)
    rel = reliability_table(df)
    gau = gauge_table(df)
    outdir = ROOT / "runs/gauge"
    rel.to_csv(outdir / "reliability.csv", index=False)
    gau.to_csv(outdir / "gauge_rr.csv", index=False)

    pd.set_option("display.width", 160, "display.max_rows", 200)
    print("\n=== RELIABILITY (pre-registered RM1-RM3) ===")
    print(rel[rel.scope == "TOTAL"].round(3).to_string(index=False))
    print("\n--- per subscale (alpha) ---")
    piv = rel[rel.scope != "TOTAL"].pivot(index="scope", columns="system", values="alpha")
    print(piv.round(3).to_string())
    print("\n=== GAUGE R&R (pre-registered RM4-RM5) ===")
    cols = ["system", "pct_RR", "ndc", "verdict", "EV_repeatability",
            "AV_reproducibility", "PV_part"]
    print(gau[[c for c in cols if c in gau.columns]].round(3).to_string(index=False))

    nulls = sorted(df[df.kind == "control"].system.unique())
    models = sorted(df[df.kind == "model"].system.unique())
    if models:
        dis = discriminability_table(df, nulls, models)
        dis.to_csv(outdir / "discriminability.csv", index=False)
        print("\n=== DISCRIMINABILITY (pre-registered DM1-DM2) ===")
        print(dis.round(3).to_string(index=False))
    return rel, gau


if __name__ == "__main__":
    main(sys.argv[1:])
