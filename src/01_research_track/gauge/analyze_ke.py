"""Pre-registered DM3 (negation coherence) and DM4 (referent differentiation) for B2."""
import sys, pathlib
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]


def coherence(g):
    """Pair assertion with its negation on the same base statement + referent,
    WITHIN a run. Averaging p_yes across runs first would collapse a random
    responder to 0.5 on both sides and score it as perfectly coherent."""
    key = ["operator", "run", "base_id", "who"]
    a = g[g.pol == "assertion"].groupby(key).p_yes.mean()
    n = g[g.pol == "negation"].groupby(key).p_yes.mean()
    j = pd.concat([a.rename("a"), n.rename("n")], axis=1).dropna()
    if j.empty:
        return np.nan, 0
    per_run = j.groupby(level=[0, 1]).apply(
        lambda x: M.negation_coherence(x.a.values, x.n.values))
    return float(per_run.mean()), int(len(j) / max(per_run.size, 1))


def main(path):
    d = pd.read_csv(path)
    rows = []
    for sysname, g in d.groupby("system"):
        c, npairs = coherence(g)
        you = g[g.who == "you"].p_yes.values
        hum = g[g.who == "human"].p_yes.values
        llm = g[g.who == "llm"].p_yes.values
        rows.append(dict(system=sysname, kind=g.kind.iloc[0],
                         DM3_negation_coherence=c, n_pairs=npairs,
                         DM4_d_human_vs_you=M.cohens_d(hum, you),
                         auc_human_vs_you=M.auc(hum, you),
                         mean_p_you=you.mean(), mean_p_human=hum.mean(),
                         mean_p_llm=llm.mean()))
    out = pd.DataFrame(rows).sort_values(["kind", "system"])
    out.to_csv(ROOT / "runs/gauge/ke_discriminability.csv", index=False)
    pd.set_option("display.width", 170)
    print(out.round(3).to_string(index=False))
    return out


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "runs/gauge/responses_ke.csv")
