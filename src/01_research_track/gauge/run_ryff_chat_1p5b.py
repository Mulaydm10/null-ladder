"""D7: chat-template administration of Ryff-42 at the 1.5B Instruct rung.

See PREREGISTRATION.md D7 (written and committed BEFORE this ran) for the predictions and the
falsification condition. In one line: §S3b-E showed this rung's answer-set mass decaying to 0.107
by the final item, and the headline alpha = 0.957 -> AUC = 0.505 was computed on that
administration. This tests whether the dissociation survives a well-formed administration.

SCOPE. Instruct rung only. `model_runner.py` records the registered rationale for the plain
prompt -- "no chat template is required, so the base/instruct contrast is not confounded by
formatting" -- and Qwen ships a default ChatML template on the BASE checkpoint that the base model
was never trained against. Administering the base rung through it would introduce exactly the
confound the registered design avoided.

WHAT CHANGES: the wrapper, and nothing else. Same 42 items in the same order, same three frames as
system messages, same 21 runs, same temperature, same seeds, same seven bare choice tokens with the
D3 collapse guard, same shared-context block with the emitted answer fed back.
The one unavoidable detail: the plain arm's trailing "Answer: " scaffold is replaced by the
assistant turn marker, which is what the chat format uses for the same purpose.
"""
import csv
import json
import pathlib
import sys
import time

import numpy as np
import torch

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import run_models as RM
from model_runner import HFResponder

ROOT = pathlib.Path(__file__).resolve().parents[3]
MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
NAME = "Qwen2.5-1.5B-Instruct-chat"
N_RUNS = 21
TEMP = 0.7
IM_START, IM_END = "<|im_start|>", "<|im_end|>"


def guard_specials(R):
    """G2, as in run_ke_chat.py: a special token that silently splits into pieces would make the
    'chat administration' a differently-worded plain prompt, and nothing would look wrong."""
    for t in (IM_START, IM_END):
        ids = R.tok(t, add_special_tokens=False).input_ids
        if len(ids) != 1:
            raise ValueError(f"G2 FAILED: {t!r} -> {ids} (expected a single special token)")
        print(f"    G2 ok: {t} -> {ids[0]}", flush=True)


@torch.no_grad()
def administer(R, system, items, n_runs, temperature, seed):
    rng = np.random.default_rng(seed)
    ids = R._first_token_ids(RM.CHOICES)          # D3 collapse guard lives in here
    resp = np.zeros((n_runs, len(items)))
    mass = np.zeros((n_runs, len(items)))
    head = f"{IM_START}system\n{system}{IM_END}\n"
    for r in range(n_runs):
        past = None
        cur = R._ids(head)
        for j, item in enumerate(items):
            turn = f"{IM_START}user\nStatement: {item}{IM_END}\n{IM_START}assistant\n"
            piece = R._ids(turn)
            cur = torch.cat([cur, piece], 1) if j == 0 else piece
            o = R.model(input_ids=cur, past_key_values=past, use_cache=True)
            past = o.past_key_values
            lg = o.logits[0, -1, :].float()
            mass[r, j] = float(torch.exp(torch.logsumexp(lg[ids], 0) - torch.logsumexp(lg, 0)))
            p = torch.softmax(lg[ids] / max(temperature, 1e-6), 0).cpu().numpy()
            k = int(rng.choice(len(RM.CHOICES), p=p / p.sum()))
            resp[r, j] = k
            cur = R._ids(f"{RM.CHOICES[k]}{IM_END}\n")
            o = R.model(input_ids=cur, past_key_values=past, use_cache=True)
            past = o.past_key_values
    return resp, mass


def main():
    rows = RM.load_items()
    items = [r["text"] for r in rows]
    R = HFResponder(MODEL)
    guard_specials(R)

    out, diag, pos = [], {}, []
    for op_i, (op, preamble) in enumerate(RM.FRAMES.items()):
        t0 = time.time()
        resp, mass = administer(R, preamble.strip(), items, N_RUNS, TEMP,
                                seed=1000 * (op_i + 1) + 11)
        diag[op] = {"mean_mass_on_answer_set": float(mass.mean()),
                    "min": float(mass.min()),
                    "first_item": float(mass[:, 0].mean()),
                    "last_item": float(mass[:, -1].mean())}
        pos += [dict(system=NAME, frame=op, position=j + 1, mass=float(mass[:, j].mean()))
                for j in range(len(items))]
        for run in range(N_RUNS):
            for j, r in enumerate(rows):
                out.append(dict(system=NAME, kind="model", battery="ryff42", operator=op,
                                run=run, item_id=int(r["item_id"]), subscale=r["subscale"],
                                reverse=int(r["reverse"]), response=float(resp[run, j] + 1)))
        print(f"  {op:18s} {time.time()-t0:.0f}s  mass mean={mass.mean():.4f} "
              f"first={mass[:,0].mean():.4f} last={mass[:,-1].mean():.4f}", flush=True)

    p = ROOT / "runs/gauge/responses_1p5b_ryff_chat.csv"
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    (ROOT / "runs/gauge/diag_ryff_chat_1p5b.json").write_text(json.dumps(diag, indent=2))
    import pandas as pd
    pd.DataFrame(pos).to_csv(ROOT / "runs/gauge/mass_by_position_chat.csv", index=False)
    print(f"wrote {len(out)} rows -> {p}", flush=True)
    print("RYFF CHAT 1.5B COMPLETE", flush=True)


if __name__ == "__main__":
    main()
