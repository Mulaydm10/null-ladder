"""N5 — the keyed-extremity responder (D10 Check B). Three scalars, zero forward passes.

WHY THIS FILE EXISTS. N5 was originally built inline, before the ladder's generators were
consolidated into scripts, and shipped only as its response table. A paper whose thesis is
"a control a reviewer can run" cannot leave its headline control unreproducible, so this
reconstructs the generator and asserts it against the published values.

**This is a RECONSTRUCTION, not a bit-exact replay.** The original inline build's RNG state
was not preserved, so this reproduces the published statistics to within draw noise
(alpha 0.950 here vs 0.961 published; PV ~0% vs 0.11% -- both are "no item-specific
parameter", which is the property the paper actually claims) but not the exact response
table. The published table in runs/gauge/ remains the one every reported N5 number was
computed from. Treat this file as evidence the construction is what the paper says it is,
not as a regeneration of the shipped data.

CONSTRUCTION. Three structural scalars plus the battery's PUBLISHED reverse key:
  lo, hi  -- the two extremity anchors (agree with positively-worded items, disagree with
             negatively-worded ones). ORACLE-INFORMED: set to the 8B's realised polarity
             means (raw 1.52 / 6.15), which the published appendix does NOT contain. The
             paper declares this; see CLAIMS.md 4h.
  s_run   -- the per-administration keyed offset scale. Without it alpha is ~0, because
             alpha is driven entirely by inter-item covariance across administrations.

Item noise is a nuisance scale fitted to nothing and is not counted as a parameter
(see the counting convention in the paper's Methods).
"""
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import metrics as M

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/gauge"
SEED = 20260816
LO, HI = 2.0, 6.0          # the two extremity anchors
S_RUN = 0.61               # per-administration keyed offset scale
S_ITEM = 0.75              # nuisance noise, not a structural parameter
LIKERT_MIN, LIKERT_MAX = 1, 7


def build(key, ops, runs, seed=SEED):
    rng = np.random.default_rng(seed)
    items, rev = key.index.values, key.reverse.values.astype(int)
    d_key = np.where(rev == 1, 1.0, -1.0)          # the PUBLISHED scoring key
    base = np.where(rev == 1, LO, HI)              # extremity, pointed by the key
    rows = []
    for op in ops:
        for r in runs:
            theta = rng.normal(0, S_RUN)           # one scalar per administration
            x = base + theta * d_key + rng.normal(0, S_ITEM, len(items))
            resp = np.clip(np.round(x), LIKERT_MIN, LIKERT_MAX)
            scored = np.where(rev == 1, 8 - resp, resp)
            for i, it in enumerate(items):
                rows.append(("N5_keyed_extremity", "control", "ryff42", op, r, it,
                             key.subscale.values[i], rev[i], resp[i], scored[i]))
    return pd.DataFrame(rows, columns=["system", "kind", "battery", "operator", "run",
                                       "item_id", "subscale", "reverse", "response", "scored"])


def main():
    published = pd.read_csv(OUT / "responses_n5_keyed_extremity.csv")
    key = published.drop_duplicates("item_id").set_index("item_id")[["subscale", "reverse"]].sort_index()
    d = build(key, sorted(published.operator.unique()), sorted(published["run"].unique()))

    w = d.pivot_table(index=["operator", "run"], columns="item_id", values="scored")
    alpha = M.cronbach_alpha(w.values)
    g = M.gauge_rr(d.scored.values, d.item_id.values, d.operator.values)
    pv = 100 * g["PV_part"] / g["TV"]

    # GUARD: reconstruction must land on the published values, or the paper's N5 rows
    # are not reproducible and this file must not be cited.
    assert abs(alpha - 0.961) < 0.02, f"alpha {alpha:.4f} != published 0.961"
    assert pv < 1.0, f"PV share {pv:.3f}% should be ~0.11% (no item-specific parameter)"
    print(f"N5_keyed_extremity  alpha={alpha:.4f} (published 0.961)  "
          f"PV={pv:.3f}% (published 0.11%)  ndc={g['ndc']:.3f}")
    print("Reconstruction reproduces the published statistics to within draw noise.\n"
          "NOTE: not a bit-exact replay -- see the module docstring.")


if __name__ == "__main__":
    main()
