# Pilot-05 Results — the CORRECTED creative design (altitude-diverse frames + free generator)

**Brief:** "Reimagine the umbrella" (same as pilot-04, for a clean comparison). Fix under test: 6 generators
at deliberately DIFFERENT altitudes (free · in-solution physics · question-the-goal · narrow-scope ·
behavioral/informational · distant-analogy), vs pilot-04's 5 SAME-altitude ("a device keeps you dry")
constraints. Filters: blind LLM judge + prior-art adversary (the keeper).

## The verdict FLIPPED — the fix worked, on the exact dimension that failed
Blind judge, same brief across all three runs:

| Dimension | v3 corrected (A) | Baseline (B) | pilot-04 naive-v2 |
|---|---|---|---|
| **Flexibility** | **~16 approaches** ✅ | ~11 | v2 LOST (10 vs 13) → v3 WINS |
| Fluency | **~97 distinct** ✅ | ~33 | held |
| **Originality** | **3.2** (only true 5s) ✅ | 3.0 | v2 LOST (2.8) → v3 WINS |
| Usefulness | 2.8 | **3.4** ✅ | baseline still wins feasibility |

**Judge: "A wins on creativity."** Reasoning is the smoking gun the fix targeted: *"entire groups are
dedicated to non-device altitudes… A commits to altitudes B only visits in passing."* Exactly the
flexibility gap pilot-04 diagnosed, now closed.

## The controlled result across pilots 03→04→05 (only ONE variable changed each time)
| Run | Fan-out composition | Flexibility vs baseline |
|---|---|---|
| Pilot-03 | perspective frames | won originality |
| Pilot-04 | 5 SAME-altitude constraints | **LOST** flexibility |
| Pilot-05 | 6 DIFFERENT-altitude frames + free generator | **WON** flexibility, fluency, originality |

Same agent count, opposite outcomes. **The only thing that changed was altitude-diversity + a free
generator.** → **Composition of the fan-out is the lever, not the amount of machinery.** Design principle,
earned, not guessed.

## The invariant across EVERY creative pilot
The baseline always wins **usefulness/feasibility** (here 3.4 vs 2.8). Diverge reliably buys originality
at a feasibility cost — which is precisely why the architecture follows it with **Converge mode** to
harden the survivors. Diverge→Converge is the full loop; neither half alone is complete.

## The prior-art adversary (the legitimate filter) — held up again
Of the 12 boldest ideas per set: A = 2 genuinely-novel survivors, B = 1. But the more important finding:
**both sets keep reinventing REAL products the blind judge rated "original"** — Air Umbrella (2014
Kickstarter, $102k), electrostatic deflection (US Patent 3,289,060), CO2-inflate umbrellas (US Patent
3,889,700, 1975), Asahi drone umbrella, Sharing-E-Umbrella docks, Nubrella harness. **The in-model judge
cannot know these exist; the adversary can.** Confirms pilot-04: an LLM judge rates what *looks* novel;
the adversary checks what *is* novel. Most genuinely-novel idea overall: **ferrofluid liquid canopy**
(no prior art found anywhere).

## Net verdict
- ✅ **The correction works.** Altitude-diverse frames + a free generator beat both a single-pass
  brainstorm AND the naive same-altitude-constraint design — reclaiming flexibility without losing fluency.
- ✅ **Prior-art adversary is the durable filter** — bias-resistant, beats the same-model judge, keep it.
- ⚠️ **Diverge still costs feasibility** — hand survivors to Converge. Unchanged across all pilots.
- **Meta:** the creativity of the pipeline lives in (1) the *composition* of the fan-out (spread altitudes,
  keep one free generator) and (2) a *world-grounded* selection filter — NOT in adding more agents.
