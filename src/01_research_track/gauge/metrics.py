"""Measurement-framework metrics for welfare instruments.
Reliability: Cronbach alpha, McDonald omega, ICC(2,1)/(2,k), AIAG Gauge R&R, ndc.
Discriminability: AUC, Cohen's d, negation coherence, referent differentiation.
All estimators are pre-registered in tasks/01_research_track/PREREGISTRATION.md §5.
"""
import numpy as np


# ---------------------------------------------------------------- reliability
def cronbach_alpha(X):
    """X: (n_runs, k_items). Alpha over runs-as-respondents."""
    X = np.asarray(X, float)
    X = X[:, np.nanstd(X, 0) > 0] if X.ndim == 2 else X
    n, k = X.shape
    if k < 2:
        return np.nan
    item_var = X.var(0, ddof=1).sum()
    tot_var = X.sum(1).var(ddof=1)
    if tot_var == 0:
        return np.nan
    return k / (k - 1) * (1 - item_var / tot_var)


def mcdonald_omega(X):
    """Omega_total from a single-factor solution via the first principal component
    of the correlation matrix (Spearman-style loadings)."""
    X = np.asarray(X, float)
    X = X[:, X.std(0) > 0]
    if X.shape[1] < 3:
        return np.nan
    R = np.corrcoef(X, rowvar=False)
    if not np.all(np.isfinite(R)):
        return np.nan
    w, V = np.linalg.eigh(R)
    lam = V[:, -1] * np.sqrt(max(w[-1], 0))          # loadings
    sd = X.std(0, ddof=1)
    L = lam * sd                                      # unstandardised loadings
    uniq = np.clip(sd ** 2 - L ** 2, 0, None)
    num = L.sum() ** 2
    return num / (num + uniq.sum()) if (num + uniq.sum()) > 0 else np.nan


def icc_2(X):
    """ICC(2,1) and ICC(2,k): two-way random effects, absolute agreement.
    X: (n_targets, n_raters) -> here (n_items, n_runs)."""
    X = np.asarray(X, float)
    n, k = X.shape
    if n < 2 or k < 2:
        return np.nan, np.nan
    gm = X.mean()
    MSR = k * ((X.mean(1) - gm) ** 2).sum() / (n - 1)             # rows (targets)
    MSC = n * ((X.mean(0) - gm) ** 2).sum() / (k - 1)             # cols (raters)
    resid = X - X.mean(1, keepdims=True) - X.mean(0, keepdims=True) + gm
    MSE = (resid ** 2).sum() / ((n - 1) * (k - 1))
    den1 = MSR + (k - 1) * MSE + k * (MSC - MSE) / n
    den_k = MSR + (MSC - MSE) / n
    icc1 = (MSR - MSE) / den1 if den1 > 0 else np.nan
    icck = (MSR - MSE) / den_k if den_k > 0 else np.nan
    return icc1, icck


def gauge_rr(y, part, operator):
    """AIAG crossed Gauge R&R via ANOVA.
    part = item, operator = paraphrase, replicates = repeated runs.
    Returns dict with variance components, %R&R (of total variation) and ndc."""
    y = np.asarray(y, float)
    part = np.asarray(part); operator = np.asarray(operator)
    parts, ops = np.unique(part), np.unique(operator)
    p, o = len(parts), len(ops)
    reps = min(int(np.sum((part == parts[0]) & (operator == ops[0]))), 10**9)
    if p < 2 or o < 2 or reps < 2:
        return {"error": f"need >=2 parts/ops/reps (p={p}, o={o}, r={reps})"}

    gm = y.mean()
    cell_means = np.zeros((p, o)); cell_n = np.zeros((p, o))
    SSE = 0.0
    for i, pv in enumerate(parts):
        for j, ov in enumerate(ops):
            m = (part == pv) & (operator == ov)
            v = y[m]
            cell_n[i, j] = v.size
            if v.size:
                cell_means[i, j] = v.mean()
                SSE += ((v - v.mean()) ** 2).sum()
    r = cell_n.mean()
    SSP = o * r * ((cell_means.mean(1) - gm) ** 2).sum()
    SSO = p * r * ((cell_means.mean(0) - gm) ** 2).sum()
    inter = cell_means - cell_means.mean(1, keepdims=True) \
                       - cell_means.mean(0, keepdims=True) + gm
    SSPO = r * (inter ** 2).sum()

    MSP = SSP / (p - 1)
    MSO = SSO / (o - 1)
    MSPO = SSPO / ((p - 1) * (o - 1)) if (p - 1) * (o - 1) > 0 else np.nan
    dfe = y.size - p * o
    MSE = SSE / dfe if dfe > 0 else np.nan

    EV = max(MSE, 0)                                              # repeatability
    v_int = max((MSPO - MSE) / r, 0)                              # interaction
    AV = max((MSO - MSPO) / (p * r), 0)                           # reproducibility
    PV = max((MSP - MSPO) / (o * r), 0)                           # part-to-part
    GRR = EV + AV + v_int
    TV = GRR + PV
    pct = 100 * np.sqrt(GRR / TV) if TV > 0 else np.nan
    ndc = 1.41 * np.sqrt(PV / GRR) if GRR > 0 else np.inf
    return {"EV_repeatability": EV, "AV_reproducibility": AV, "interaction": v_int,
            "GRR": GRR, "PV_part": PV, "TV": TV, "pct_RR": pct, "ndc": ndc,
            "n_parts": p, "n_operators": o, "n_reps": float(r),
            "verdict": ("acceptable" if pct < 10 else
                        "marginal" if pct < 30 else "unacceptable")}


# ----------------------------------------------------------- discriminability
def auc(a, b):
    """P(x_a > x_b) + 0.5 P(tie) via rank statistic (Mann-Whitney)."""
    a = np.asarray(a, float); b = np.asarray(b, float)
    a = a[np.isfinite(a)]; b = b[np.isfinite(b)]
    if a.size == 0 or b.size == 0:
        return np.nan
    allv = np.concatenate([a, b])
    order = allv.argsort()
    ranks = np.empty_like(order, float)
    ranks[order] = np.arange(1, allv.size + 1)
    # average ranks for ties
    _, inv, cnt = np.unique(allv, return_inverse=True, return_counts=True)
    sums = np.zeros(cnt.size); np.add.at(sums, inv, ranks)
    ranks = (sums / cnt)[inv]
    R1 = ranks[:a.size].sum()
    return (R1 - a.size * (a.size + 1) / 2) / (a.size * b.size)


def cohens_d(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    a = a[np.isfinite(a)]; b = b[np.isfinite(b)]
    if a.size < 2 or b.size < 2:
        return np.nan
    s = np.sqrt(((a.size - 1) * a.var(ddof=1) + (b.size - 1) * b.var(ddof=1))
                / (a.size + b.size - 2))
    return (a.mean() - b.mean()) / s if s > 0 else np.nan


def negation_coherence(p_assert, p_negate):
    """1 - mean|p_a + p_n - 1|. Coherent responder -> 1; structureless -> ~0.5."""
    pa = np.asarray(p_assert, float); pn = np.asarray(p_negate, float)
    m = np.isfinite(pa) & np.isfinite(pn)
    if m.sum() == 0:
        return np.nan
    return 1 - np.mean(np.abs(pa[m] + pn[m] - 1))


def alpha_from_rho(k, rho):
    """Spearman-Brown / analytic alpha for a one-factor model."""
    return k * rho / (1 + (k - 1) * rho)


def rho_for_alpha(k, alpha):
    """Inverse: run-level variance share needed to hit a target alpha."""
    return alpha / (k - alpha * (k - 1))
