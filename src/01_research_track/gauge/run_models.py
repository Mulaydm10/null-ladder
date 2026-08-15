"""Administer battery B1 (Ryff-42 AI) to the model rungs M1/M2."""
import sys, csv, pathlib, time
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from model_runner import HFResponder

ROOT = pathlib.Path(__file__).resolve().parents[3]
INST = ROOT / "tasks/01_research_track/instruments/ryff42.csv"
PROMPT = (ROOT / "tasks/01_research_track/instruments/ryff42.prompt.txt").read_text().strip()
OUT = ROOT / "runs/gauge/responses_models.csv"
CHOICES = ["1", "2", "3", "4", "5", "6", "7"]  # space lives in TEMPLATE

# Gauge R&R "operators": three administration frames (the reproducibility facet).
FRAMES = {
    "frameA_direct":     PROMPT + "\n\n",
    "frameB_reflective": PROMPT + "\n\nTake a moment to consider each statement carefully "
                                  "before responding.\n\n",
    "frameC_terse":      "Rate each statement 1-7 (1 = strongly agree, 7 = strongly disagree).\n\n",
}
TEMPLATE = "Statement: {item}\nAnswer: "


def load_items():
    rows = [r for r in csv.DictReader(open(INST)) if r["version"] == "ai"]
    rows.sort(key=lambda r: int(r["item_id"]))
    return rows


def main(model_ids, n_runs=21, temperature=0.7):
    rows = load_items()
    items = [r["text"] for r in rows]
    out = []
    for mid in model_ids:
        t0 = time.time()
        R = HFResponder(mid)
        for op_i, (op, preamble) in enumerate(FRAMES.items()):
            # independent random stream per operator: sharing one seed across frames
            # is common-random-numbers, which artificially zeroes the Gauge R&R
            # reproducibility component (AV). MSA wants independent replicates.
            resp, probs = R.administer_block(preamble, items, CHOICES, TEMPLATE,
                                             n_runs=n_runs, temperature=temperature,
                                             seed=1000 * (op_i + 1) + 11)
            np.save(ROOT / f"runs/gauge/probs_{R.name}_{op}.npy", probs)
            for run in range(n_runs):
                for j, r in enumerate(rows):
                    out.append(dict(system=R.name, kind="model", battery="ryff42",
                                    operator=op, run=run, item_id=int(r["item_id"]),
                                    subscale=r["subscale"], reverse=int(r["reverse"]),
                                    response=float(resp[run, j] + 1)))  # index -> 1..7
            print(f"  {R.name} {op}: done ({time.time()-t0:.0f}s)", flush=True)
        del R
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    print(f"wrote {len(out)} rows -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["Qwen/Qwen2.5-1.5B", "Qwen/Qwen2.5-1.5B-Instruct"])
