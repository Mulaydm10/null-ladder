"""Answer-set mass diagnostic for the 1.5B Ryff arm.

WHY. The S5 administration experiment showed that probability mass on the answer set is the
diagnostic that catches a dead instrument: the K&E plain-completion arm placed 0.0007 of its
mass on {Yes,No}, and every "response" there was a renormalisation of a 0.07% tail.
`diag_8b_ryff.json` records 0.9955-0.9979 for the 8B Ryff arm -- but the 1.5B rungs, which
carry the headline numbers (alpha = 0.957, AUC = 0.505), were never measured. This closes that.

Replicates `run_models.administer_block` exactly (shared context, same preamble, same template,
same choice ids) but records, per item, the share of the full-vocabulary softmax that lands on
the seven answer tokens. Sampling is irrelevant to the diagnostic, so one run per frame.
"""
import json
import pathlib
import sys

import numpy as np
import torch

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import run_models as RM
from model_runner import HFResponder

ROOT = pathlib.Path(__file__).resolve().parents[3]
MODELS = ["Qwen/Qwen2.5-1.5B", "Qwen/Qwen2.5-1.5B-Instruct"]


@torch.no_grad()          # without this the autograd graph is retained across the
def mass_for(R, preamble, items):   # whole shared context and MPS OOMs mid-run
    ids = R._first_token_ids(RM.CHOICES)
    out = []
    past, cur = None, R._ids(preamble)
    for j, item in enumerate(items):
        piece = R._ids(RM.TEMPLATE.format(item=item))
        cur = torch.cat([cur, piece], 1) if j == 0 else piece
        o = R.model(input_ids=cur, past_key_values=past, use_cache=True)
        past = o.past_key_values
        lg = o.logits[0, -1, :].float()
        full = torch.logsumexp(lg, 0)
        sel = torch.logsumexp(lg[ids], 0)
        out.append(float(torch.exp(sel - full)))
        k = int(torch.softmax(lg[ids], 0).argmax())
        cur = R._ids(RM.CHOICES[k])          # feed the answer back, as the real run does
    return out


def main():
    rows = RM.load_items()
    items = [r["text"] for r in rows]
    report = {}
    for mid in MODELS:
        R = HFResponder(mid)
        report[R.name] = {}
        for op, preamble in RM.FRAMES.items():
            m = mass_for(R, preamble, items)
            report[R.name][op] = {"mean_mass_on_answer_set": float(np.mean(m)),
                                  "min": float(np.min(m)), "first_item": float(m[0])}
            print(f"{R.name:28s} {op:18s} mean={np.mean(m):.4f} "
                  f"min={np.min(m):.4f} item1={m[0]:.4f}", flush=True)
        del R
    p = ROOT / "runs/gauge/diag_ryff_1p5b.json"
    p.write_text(json.dumps(report, indent=2))
    print(f"wrote {p}", flush=True)
    print("RYFF MASS CHECK COMPLETE", flush=True)


if __name__ == "__main__":
    main()
