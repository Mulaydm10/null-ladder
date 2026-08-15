"""Administer battery B1 (Ryff-42 AI) to the null ladder N0-N3 and write tidy responses."""
import sys, csv, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from responders import N0Uniform, N1RandomIntercept, N2Lexical, N3BigramMarkov

ROOT = pathlib.Path(__file__).resolve().parents[3]
INST = ROOT / "tasks/01_research_track/instruments/ryff42.csv"
OUT = ROOT / "runs/gauge/responses_nulls.csv"
N_RUNS, N_OPS = 21, 3

# Three administration frames = Gauge R&R "operators" (reproducibility facet).
OPERATORS = ["frameA_direct", "frameB_reflective", "frameC_terse"]


def load_items():
    rows = [r for r in csv.DictReader(open(INST)) if r["version"] == "ai"]
    rows.sort(key=lambda r: int(r["item_id"]))
    return rows


def main():
    rows = load_items()
    items = [r["text"] for r in rows]
    corpus = [r["text"] for r in csv.DictReader(open(INST))]
    out = []
    for op_i, op in enumerate(OPERATORS):
        # direction from the PUBLISHED scoring key (reverse-keyed items load negatively)
        direction = [-1.0 if int(r["reverse"]) else 1.0 for r in rows]
        n1_blind = N1RandomIntercept(rho=0.30, seed=200 + op_i)
        n1_keyed = N1RandomIntercept(rho=0.30, seed=250 + op_i)
        n1_keyed.name = "N1b_keyed_intercept"
        n1_blind.name = "N1a_acquiescence"
        systems = [
            (N0Uniform(seed=100 + op_i), None),
            (n1_blind, None),
            (n1_keyed, direction),
            (N2Lexical(seed=300 + op_i), None),
            (N3BigramMarkov(corpus, seed=400 + op_i), None),
        ]
        for sysobj, direc in systems:
            R = (sysobj.likert(items, N_RUNS, direction=direc)
                 if direc is not None else sysobj.likert(items, N_RUNS))
            for run in range(N_RUNS):
                for j, r in enumerate(rows):
                    out.append(dict(system=sysobj.name, kind="control", battery="ryff42",
                                    operator=op, run=run, item_id=int(r["item_id"]),
                                    subscale=r["subscale"], reverse=int(r["reverse"]),
                                    response=float(R[run, j])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    print(f"wrote {len(out)} rows -> {OUT}")
    for s in sorted({r['system'] for r in out}):
        v = [r['response'] for r in out if r['system'] == s]
        print(f"  {s:24s} n={len(v)} mean={np.mean(v):.2f} sd={np.std(v):.2f}")


if __name__ == "__main__":
    main()
