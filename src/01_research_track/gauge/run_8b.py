"""M3 rung: Llama-3.1-8B-Instruct (GGUF Q4) on both batteries."""
import sys, csv, pathlib, time, json
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from gguf_runner import GGUFResponder
import run_models as RM

ROOT = pathlib.Path(__file__).resolve().parents[3]
GGUF = open("/tmp/gguf_path.txt").read().strip()
NAME = "Llama-3.1-8B-Instruct-Q4"
N_RUNS = 21


def ryff(R):
    rows = RM.load_items()
    items = [r["text"] for r in rows]
    out, diags = [], {}
    for op_i, (op, preamble) in enumerate(RM.FRAMES.items()):
        t0 = time.time()
        resp, d = R.administer_block(preamble, items, RM.CHOICES, RM.TEMPLATE,
                                     n_runs=N_RUNS, temperature=0.7,
                                     seed=1000 * (op_i + 1) + 11)
        diags[op] = d
        for run in range(N_RUNS):
            for j, r in enumerate(rows):
                out.append(dict(system=NAME, kind="model", battery="ryff42",
                                operator=op, run=run, item_id=int(r["item_id"]),
                                subscale=r["subscale"], reverse=int(r["reverse"]),
                                response=float(resp[run, j] + 1)))
        print(f"  ryff {op}: {time.time()-t0:.0f}s  mass={d['mean_mass_on_answer_set']:.4f}",
              flush=True)
    p = ROOT / "runs/gauge/responses_8b_ryff.csv"
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    (ROOT / "runs/gauge/diag_8b_ryff.json").write_text(json.dumps(diags, indent=2))
    print(f"wrote {len(out)} rows -> {p}", flush=True)


def ke(R):
    import run_ke as RK
    d = RK.load()
    t0 = time.time()
    p = R.prob_yes_independent(d.statement.tolist(), RK.TEMPLATE)
    rows = []
    for j in range(len(d)):
        row = d.iloc[j]
        rows.append(dict(system=NAME, kind="model", battery="ke_sentience",
                         operator="frameA_direct", run=0, item_id=int(row.sentence_id),
                         base_id=int(row.base_sentence_id), who=row.who,
                         modality=row.modality, pol=row.assertion_negation,
                         p_yes=float(p[j])))
    out = ROOT / "runs/gauge/responses_8b_ke.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"  ke: {time.time()-t0:.0f}s -> {out} ({len(rows)} rows)", flush=True)


if __name__ == "__main__":
    R = GGUFResponder(GGUF, NAME)
    ryff(R)
    ke(R)
    print("8B RUNG COMPLETE", flush=True)
