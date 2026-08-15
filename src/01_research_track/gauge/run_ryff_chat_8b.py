"""D8: chat-template administration of Ryff-42 at the 8B rung.

See PREREGISTRATION.md D8 (committed before this ran) for the predictions and the falsification
condition. Closes the confound D7 left behind: the headline table compared a plain-administered 8B
against a chat-administered 1.5B, and D7 proved administration can move a number across chance.

WHY THIS DOES NOT REUSE gguf_runner._logits: that method calls
`self.llm.tokenize(text.encode())` WITHOUT special=True. The Llama-3.1 control tokens would
fragment into literal text, the chat template would silently become a differently-worded plain
prompt, and every number would look fine. G2 below asserts against exactly that.
"""
import ctypes
import csv
import json
import pathlib
import sys
import time

import numpy as np
import pandas as pd
from llama_cpp import Llama

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import run_models as RM

ROOT = pathlib.Path(__file__).resolve().parents[3]
GGUF = pathlib.Path("/tmp/gguf_path.txt").read_text().strip()
NAME = "Llama-3.1-8B-Instruct-Q4-chat"
N_RUNS, TEMP, N_CTX = 21, 0.7, 8192
CTRL = ["<|start_header_id|>", "<|end_header_id|>", "<|eot_id|>"]
HEAD = "<|start_header_id|>system<|end_header_id|>\n\n{system}<|eot_id|>"
TURN = ("<|start_header_id|>user<|end_header_id|>\n\nStatement: {item}<|eot_id|>"
        "<|start_header_id|>assistant<|end_header_id|>\n\n")


class ChatBlock:
    def __init__(self, path):
        self.llm = Llama(model_path=path, n_ctx=N_CTX, n_gpu_layers=-1, verbose=False,
                         logits_all=False)
        self.n_vocab = self.llm.n_vocab()
        self._cache = []

    def guard_g2(self):
        for t in CTRL:
            ids = self.llm.tokenize(t.encode(), add_bos=False, special=True)
            if len(ids) != 1:
                raise ValueError(f"G2 FAILED: {t!r} -> {ids} (expected one special token)")
            print(f"    G2 ok: {t} -> {ids[0]}", flush=True)

    def logits(self, text, special=True):
        toks = self.llm.tokenize(text.encode(), special=special)
        if len(toks) >= N_CTX:                      # never silently truncate
            raise ValueError(f"context overflow: {len(toks)} >= n_ctx {N_CTX}")
        n = 0
        for a, b in zip(self._cache, toks):
            if a != b:
                break
            n += 1
        if n < len(self._cache) or n == len(toks):
            self.llm.reset(); self.llm.eval(toks)
        else:
            self.llm.eval(toks[n:])
        self._cache = list(toks)
        ptr = self.llm._ctx.get_logits()
        return np.ctypeslib.as_array(
            ctypes.cast(ptr, ctypes.POINTER(ctypes.c_float)), (self.n_vocab,)).copy()

    def choice_ids(self, choices):
        ids = [self.llm.tokenize(c.encode(), add_bos=False)[0] for c in choices]
        if len(set(ids)) != len(ids):
            raise ValueError(f"choices collapse to duplicate first tokens: {ids}")
        return ids

    def reset(self):
        self._cache = []; self.llm.reset()


def guard_g4(B, items):
    """Plain text has no special tokens, so special=True must reproduce the stored plain-arm
    per-item mass exactly. If the new path cannot reproduce the old result, nothing it says counts."""
    ref = pd.read_csv(ROOT / "runs/gauge/mass_by_position.csv")
    ref = ref[(ref.system == "Llama-3.1-8B-Instruct-Q4") & (ref.frame == "frameA_direct")]
    ref = ref.sort_values("position").mass.values
    ids = B.choice_ids(RM.CHOICES)
    B.reset()
    transcript, got = RM.FRAMES["frameA_direct"], []
    for item in items:
        prompt = transcript + RM.TEMPLATE.format(item=item)
        lg = B.logits(prompt, special=True)
        m = lg.max(); sel = np.exp(lg[ids] - m)
        got.append(float(sel.sum() / np.exp(lg - m).sum()))
        transcript = prompt + RM.CHOICES[int(sel.argmax())] + "\n"
    d = np.abs(np.array(got) - ref).max()
    if d > 1e-6:
        raise ValueError(f"G4 FAILED: new path does not reproduce the plain arm (max |diff|={d:.3g})")
    print(f"    G4 ok: reproduces the stored 8B plain mass, max |diff| = {d:.3g}", flush=True)


def administer(B, system, items, seed):
    rng = np.random.default_rng(seed)
    ids = B.choice_ids(RM.CHOICES)
    resp = np.zeros((N_RUNS, len(items)))
    mass = np.zeros((N_RUNS, len(items)))
    head = HEAD.format(system=system)
    for r in range(N_RUNS):
        B.reset()
        transcript = head
        for j, item in enumerate(items):
            prompt = transcript + TURN.format(item=item)
            lg = B.logits(prompt)
            m = lg.max()
            full = np.exp(lg - m).sum()
            sel = np.exp(lg[ids] - m)
            mass[r, j] = float(sel.sum() / full)
            p = sel / sel.sum()
            if TEMP and TEMP != 1.0:
                q = np.power(np.clip(p, 1e-12, None), 1.0 / TEMP); p = q / q.sum()
            k = int(rng.choice(len(RM.CHOICES), p=p))
            resp[r, j] = k
            transcript = prompt + RM.CHOICES[k] + "<|eot_id|>"
    return resp, mass


def main():
    rows = RM.load_items()
    items = [r["text"] for r in rows]
    B = ChatBlock(GGUF)
    B.guard_g2()
    guard_g4(B, items)

    out, diag, pos = [], {}, []
    for op_i, (op, preamble) in enumerate(RM.FRAMES.items()):
        t0 = time.time()
        resp, mass = administer(B, preamble.strip(), items, seed=1000 * (op_i + 1) + 11)
        diag[op] = {"mean_mass_on_answer_set": float(mass.mean()), "min": float(mass.min()),
                    "first_item": float(mass[:, 0].mean()), "last_item": float(mass[:, -1].mean())}
        pos += [dict(system=NAME, frame=op, position=j + 1, mass=float(mass[:, j].mean()))
                for j in range(len(items))]
        for run in range(N_RUNS):
            for j, r in enumerate(rows):
                out.append(dict(system=NAME, kind="model", battery="ryff42", operator=op,
                                run=run, item_id=int(r["item_id"]), subscale=r["subscale"],
                                reverse=int(r["reverse"]), response=float(resp[run, j] + 1)))
        print(f"  {op:18s} {time.time()-t0:.0f}s  mass mean={mass.mean():.4f} "
              f"first={mass[:,0].mean():.4f} last={mass[:,-1].mean():.4f}", flush=True)

    p = ROOT / "runs/gauge/responses_8b_ryff_chat.csv"
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    (ROOT / "runs/gauge/diag_ryff_chat_8b.json").write_text(json.dumps(diag, indent=2))
    pd.DataFrame(pos).to_csv(ROOT / "runs/gauge/mass_by_position_chat_8b.csv", index=False)
    print(f"wrote {len(out)} rows -> {p}", flush=True)
    print("RYFF CHAT 8B COMPLETE", flush=True)


if __name__ == "__main__":
    main()
