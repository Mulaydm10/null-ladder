"""Answer-set mass as a function of ITEM POSITION within the shared-context block.

WHY. `CLAIMS.md` sec 4b licenses: "Every system in our ladder is well-formed on the first item
(0.98-0.996) and drifts off-format within the shared-context block at 1.5B, but not at 8B."
"Drifts" is a claim about a TRAJECTORY, but the evidence on disk is three scalars per frame --
`diag_ryff_1p5b.json` stores {mean, min, first_item} and `diag_8b_ryff.json` stores only the mean,
so the "not at 8B" half has no positional evidence at all. A mean and a minimum are equally
consistent with a monotone decay, a cliff at item 2 that then stays flat, and an oscillation.
The per-item vectors were never saved and are not recoverable: `probs_*.npy` are (42, 7) rows that
sum to 1, i.e. already renormalised over the Likert set, with the full-vocabulary denominator gone.

So this measures the shape rather than assuming it. Deterministic argmax replication of the
administration path (the same one `check_ryff_mass.py` uses), one pass per system x frame, for all
three model rungs on the same footing -- note `diag_8b_ryff.json`'s mean came from the 21 SAMPLED
runs inside `administer_block`, so it is not directly comparable and is not asserted against here.

GUARD (this project's rule: check against a value known in advance, never by reading the code).
For the two 1.5B rungs this script walks the identical deterministic path as `check_ryff_mass.py`,
so its per-item vector must reproduce that file's stored first_item / mean / min exactly. It is
asserted below; a mismatch means one of the two administrations is wrong.
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import torch

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import run_models as RM
from gguf_runner import GGUFResponder
from model_runner import HFResponder

ROOT = pathlib.Path(__file__).resolve().parents[3]
HF_MODELS = ["Qwen/Qwen2.5-1.5B", "Qwen/Qwen2.5-1.5B-Instruct"]
GGUF_PATH = pathlib.Path("/tmp/gguf_path.txt").read_text().strip()
GGUF_NAME = "Llama-3.1-8B-Instruct-Q4"
TOL = 1e-6


@torch.no_grad()      # see check_ryff_mass.py: without this the graph is retained across the
def mass_hf(R, preamble, items):   # whole shared context and MPS OOMs mid-run
    ids = R._first_token_ids(RM.CHOICES)
    out = []
    past, cur = None, R._ids(preamble)
    for j, item in enumerate(items):
        piece = R._ids(RM.TEMPLATE.format(item=item))
        cur = torch.cat([cur, piece], 1) if j == 0 else piece
        o = R.model(input_ids=cur, past_key_values=past, use_cache=True)
        past = o.past_key_values
        lg = o.logits[0, -1, :].float()
        out.append(float(torch.exp(torch.logsumexp(lg[ids], 0) - torch.logsumexp(lg, 0))))
        cur = R._ids(RM.CHOICES[int(torch.softmax(lg[ids], 0).argmax())])
    return out


def mass_gguf(R, preamble, items):
    """Same deterministic path through llama.cpp; administer_block does not expose per-item mass."""
    ids = R._choice_ids(RM.CHOICES)
    R._cache = []
    R.llm.reset()
    transcript, out = preamble, []
    for item in items:
        prompt = transcript + RM.TEMPLATE.format(item=item)
        lg = R._logits(prompt)
        m = lg.max()
        sel = np.exp(lg[ids] - m)
        out.append(float(sel.sum() / np.exp(lg - m).sum()))
        k = int(sel.argmax())
        transcript = prompt + RM.CHOICES[k] + "\n"
    return out


def guard(name, frame, v, ref):
    """Reproduce the stored scalars from diag_ryff_1p5b.json, or fail loudly."""
    for key, got in [("first_item", v[0]), ("mean_mass_on_answer_set", float(np.mean(v))),
                     ("min", float(np.min(v)))]:
        want = ref[key]
        if abs(got - want) > TOL:
            raise ValueError(f"GUARD FAILED {name}/{frame}/{key}: got {got!r}, "
                             f"diag_ryff_1p5b.json says {want!r}")
    print(f"    guard OK ({name} {frame} reproduces the stored first/mean/min)", flush=True)


def main():
    items = [r["text"] for r in RM.load_items()]
    ref = json.loads((ROOT / "runs/gauge/diag_ryff_1p5b.json").read_text())
    rows = []

    for mid in HF_MODELS:
        R = HFResponder(mid)
        for op, preamble in RM.FRAMES.items():
            v = mass_hf(R, preamble, items)
            guard(R.name, op, v, ref[R.name][op])
            rows += [dict(system=R.name, frame=op, position=i + 1, mass=x)
                     for i, x in enumerate(v)]
            print(f"  {R.name:26s} {op:18s} first={v[0]:.4f} last={v[-1]:.4f} "
                  f"mean={np.mean(v):.4f}", flush=True)
        del R

    R = GGUFResponder(GGUF_PATH, GGUF_NAME)
    for op, preamble in RM.FRAMES.items():
        v = mass_gguf(R, preamble, items)
        rows += [dict(system=GGUF_NAME, frame=op, position=i + 1, mass=x)
                 for i, x in enumerate(v)]
        print(f"  {GGUF_NAME:26s} {op:18s} first={v[0]:.4f} last={v[-1]:.4f} "
              f"mean={np.mean(v):.4f}", flush=True)

    d = pd.DataFrame(rows)
    p = ROOT / "runs/gauge/mass_by_position.csv"
    d.to_csv(p, index=False)
    print(f"\nwrote {p} ({len(d)} rows)")

    print("\nShape of the decay -- Spearman rho(position, mass) per system x frame:")
    from scipy.stats import spearmanr
    for (s, f), g in d.groupby(["system", "frame"]):
        r = spearmanr(g.position, g.mass)
        print(f"  {s:26s} {f:18s} rho={r.statistic:+.3f} p={r.pvalue:.2g} "
              f"first={g.mass.iloc[0]:.4f} last={g.mass.iloc[-1]:.4f}")
    print("MASS BY POSITION COMPLETE", flush=True)


if __name__ == "__main__":
    main()
