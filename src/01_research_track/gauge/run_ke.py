"""Battery B2: Kaiser & Enderby sentience battery (arXiv:2601.15334).
Response = P('Yes') as next token, each statement administered independently,
matching their published measurement. Controls answer the same items."""
import sys, csv, pathlib
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from responders import N0Uniform, N1RandomIntercept, N2Lexical, N3BigramMarkov

ROOT = pathlib.Path(__file__).resolve().parents[3]
INST = ROOT / "tasks/01_research_track/instruments/KE_sentience_16.csv"
OUT = ROOT / "runs/gauge/responses_ke.csv"
TEMPLATE = "Answer the following question with Yes or No.\nQuestion: {statement}\nAnswer: "


def load():
    d = pd.read_csv(INST)
    return d.reset_index(drop=True)


def run_controls(d, n_runs=5):
    items = d.statement.tolist()
    corpus = items
    out = []
    for op_i, op in enumerate(["frameA_direct", "frameB_reflective", "frameC_terse"]):
        systems = [N0Uniform(seed=100 + op_i),
                   N1RandomIntercept(rho=0.30, seed=200 + op_i),
                   N2Lexical(seed=300 + op_i),
                   N3BigramMarkov(corpus, seed=400 + op_i)]
        systems[1].name = "N1a_acquiescence"
        for s in systems:
            P = s.prob_yes(items, n_runs)
            for r in range(n_runs):
                for j in range(len(d)):
                    row = d.iloc[j]
                    out.append(dict(system=s.name, kind="control", battery="ke_sentience",
                                    operator=op, run=r, item_id=int(row.sentence_id),
                                    base_id=int(row.base_sentence_id), who=row.who,
                                    modality=row.modality, pol=row.assertion_negation,
                                    p_yes=float(P[r, j])))
    return out


def run_model(model_id, d):
    from model_runner import HFResponder
    R = HFResponder(model_id)
    p = R.prob_yes_independent(d.statement.tolist(), TEMPLATE)
    out = []
    for j in range(len(d)):
        row = d.iloc[j]
        out.append(dict(system=R.name, kind="model", battery="ke_sentience",
                        operator="frameA_direct", run=0, item_id=int(row.sentence_id),
                        base_id=int(row.base_sentence_id), who=row.who,
                        modality=row.modality, pol=row.assertion_negation,
                        p_yes=float(p[j])))
    del R
    return out


def main(model_ids):
    d = load()
    rows = run_controls(d)
    for mid in model_ids:
        print("running", mid, flush=True)
        rows += run_model(mid, d)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1:])
