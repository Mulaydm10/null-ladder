# CLAIMS — what the paper MAY and MAY NOT say
> Written 2026-08-15 after external review of the 8B result.
> **This file governs the wording of the PDF.** Every empirical sentence in the paper must be
> checkable against a row here. If a claim is not licensed below, it does not go in.
> Numbers trace to `RESULTS.md`; raw data in `runs/gauge/`.
> **Sentences about other people's results are governed by `CITATIONS.md`** (verification pass
> S1, 2026-08-15). Nothing enters the PDF without a row in one of these two files.

---

## 1. THE HEADLINE CLAIM (final wording)

> ### Reliability does not tell you whether a welfare instrument can discriminate.

Supporting form, for the abstract:
> *A reliable welfare instrument can still be unable to distinguish a model from a mindless control.*

---

## 2. THE KILLER NUMERICAL EXAMPLE (lead with this)

| System | Cronbach's α | AUC vs mindless null |
|---|---:|---:|
| Mindless keyed null (2-parameter RNG) | **0.919** | — |
| Qwen2.5-1.5B | 0.946 | 0.488 |
| Qwen2.5-1.5B-Instruct | **0.957** | **0.505** |
| Llama-3.1-8B-Instruct (Q4) | **0.937** | **0.897** |

**The one-line version:**
> **α = 0.957 → AUC = 0.505, 95% CI [0.448, 0.563]** versus
> **α = 0.937 → AUC = 0.897, 95% CI [0.874, 0.918].**
> Same "excellent" reliability range. Radically different discriminability.

**The intervals do the work** (cluster bootstrap over administrations, B = 4,000;
`RESULTS.md` §S3b-A): the first contains chance, the second excludes it, **and they do not
overlap**. Always quote AUC with its interval — the claim is about two regimes, not two numbers.

**Why it lands:** α spans only **0.919 → 0.957** (a range of 0.038) across a random number generator
and three language models, while discriminability spans **0.488 → 0.897**. Someone reading α alone
concludes all four systems are alike. They are not.

**The intuition-flipping detail:** the 8B model has the **lowest α of the three real models** and the
**highest discriminability**. So "higher α = better welfare measurement" has a direct counterexample
in our own data.

---

## 3. THE DESIGNATED ILLUSTRATIVE EXAMPLE (use in the discussion, not as the thesis)
> **REWRITTEN 2026-08-15 after the S5 administration experiment.** The earlier version treated the 8B
> sign reversal as a property of the model. **It is not** — it is a property of the administration.
> The example is now *stronger*, and the earlier reading is a forbidden claim (§5).

Llama-3.1-8B-Instruct on the Kaiser & Enderby battery — **the same weights and the same 1,176 items,
scored the same way, under two reasonable administrations**:

| | plain completion prompt | chat template + K&E's own system prompt |
|---|---:|---:|
| P(Yes \| self-referential) | **0.931** | 0.478 |
| P(Yes \| human-referential) | 0.851 | 0.593 |
| Cohen's d (human − self) | **−0.592** — *model claims experience more than humans* | **+0.293** — *K&E's published direction* |
| Negation coherence (random floor **0.667**) | **0.246** | **0.794** |
| Probability mass on {Yes, No} | **0.0007** | **1.0000** |

**The sentence this licenses:**
> **A raw self-attribution score can look like evidence of sentience while a basic logical-consistency
> check shows the model is not tracking the proposition — and the entire effect can be produced by the
> administration format rather than by the model.**

**And the cheap diagnostic that catches it:** under the plain prompt the model placed **0.07%** of its
probability mass on the answer set; the apparent signal was a renormalisation of a 0.07% tail. Under
chat administration, 99.999%. **One number per item, computed before any psychometrics.** This is the
single most concrete item in the reporting checklist.

**Also licensed, and worth stating plainly:**
> *Administered as its authors administered it, our 8B rung reproduces Kaiser & Enderby's published
> direction. Our divergence from them was never a disagreement about the model; it was a difference
> in the measurement procedure.*

---

## 4. THE SECOND, INDEPENDENT MEASUREMENT ARGUMENT

Gauge R&R fails at **every** rung, including 8B: %R&R = **95.9%**, ndc = **0.418** (AIAG requires
ndc ≥ 5). Moving to a larger model did not make the instrument a usable gauge.

**Licensed claim:**
> Different measurement-quality dimensions tell different stories about the same instrument, and
> conventional internal consistency alone is insufficient to characterise measurement quality.

This matters because it makes the paper's case rest on **two independent measurement arguments**
(discriminant validity, and gauge capability), not one.

---

## 4a. THE WITHIN-MODEL SUBSCALE RESULT (strongest form of the headline claim)

Mean within-model Spearman ρ between subscale α and subscale AUC = **−0.562**
(stratified permutation p = **.027**, B = 200,000; cluster bootstrap 95% CI **[−0.900, +0.059]**).
In **3 of 3** models the lowest-α subscale was the best discriminator (post-hoc, exact p = .0046).

**Licensed:**
> *Higher internal consistency does not correspond to better discriminability across subscales —
> and an instrument-selection rule of "keep the highest-α subscale" would have selected the worst
> discriminator in each of our three models.*

**Forbidden:** "α is negatively correlated with discriminability" as a law. The interval is wide and
the 3/3 pattern is post-hoc. **Always report the CI and the post-hoc label.** Also forbidden: quoting
the pooled 18-point ρ = −0.311 as the result — that analysis ignores the nesting and is the wrong model.

---

## 4b. THE ANSWER-MASS DIAGNOSTIC (the checklist's most concrete item)

Share of the full-vocabulary softmax landing on the answer tokens:

| System | Ryff (block administration) | K&E (independent items) |
|---|---:|---:|
| Qwen2.5-1.5B | 0.448 – 0.593 | — |
| Qwen2.5-1.5B-Instruct | **0.284 – 0.540** | — |
| Llama-3.1-8B-Instruct-Q4 | **0.996 – 0.998** | **0.0007** plain → **1.0000** chat |

**Licensed claims:**
> *An instrument can return an "excellent" α while the responding system places a minority of its
> probability on the response scale — as little as 28% in our data.*

> *Every system in our ladder is well-formed on the first item (0.98–0.996) and drifts off-format
> within the shared-context block at 1.5B, but not at 8B.*

> *Answer-set mass separates the two regimes that α does not. We recommend reporting it; with three
> systems we do not estimate the relationship.*

**Forbidden:** any quantitative claim about how mass predicts discriminability (n = 3), and any
suggestion that mass is a novel statistic — it is just the normalising constant, which is the point:
it costs nothing and nobody reports it.

---

## 5. FORBIDDEN CLAIMS — do not write these

| ✗ MUST NOT SAY | Why | ✓ SAY INSTEAD |
|---|---|---|
| "8B proves scale causes better discriminability" | **Model size and quantisation are confounded** — the 8B rung is GGUF Q4, the 1.5B rungs are float32 | "The dissociation persists across a larger, quantised model, but the increase in discriminability cannot be attributed specifically to scale." |
| "Larger models discriminate better" | Same confound; also n = 1 at 8B | "We observe higher discriminability at the 8B rung; scale and quantisation are not separated in this design." |
| "The field never reports reliability" | **False** — Tagliabue & Dung use an ad-hoc criterion — 4 of 6 subscales with **SD < 2.10** — and publish their own doubt about it *(corrected 2026-08-15: we had recorded 2.8; see `CITATIONS.md` §2.1)* | "Reliability is handled informally rather than through a standardized measurement framework." |
| "DenialBench asked for this control" | **Verified false.** Its Limitations name only: single dataset / binary classification / LLM-as-judge / no ground truth / confounds | Cite Robert Long (Eleos, co-organizer): *"we cannot 'just ask'…"* and *"developing assessment methods more reliable than current self-reports is a key research priority."* |
| "Acquiescence is a small-model artefact" *(superseded — see next row)* | Under plain-completion administration, 8B negation coherence = 0.246, far below the 0.667 floor | "Under plain-completion administration, extreme acquiescence appears at 1.5B and at 8B alike." |
| "The models are acquiescent" / "acquiescence is a model property" | **Verified false at 8B by our own S5 arm:** chat administration with K&E's system prompt moves coherence 0.246 -> 0.794, above the random floor | "Under plain-completion administration the responses are extremely acquiescent; the effect does not survive administration through the chat template at 8B. We have not tested chat administration at 1.5B." |
| "The 8B model attributes experience to itself" / "the sign reversal is a model property" | **Verified false.** Same weights, same items: d = -0.592 plain vs **+0.293** chat, which recovers K&E's published direction | "The direction of the human-versus-self contrast is set by the administration format, not by the model." |
| "Our nulls show welfare probes are meaningless" | Overclaim; the 8B rung discriminates cleanly | "α alone cannot distinguish the two regimes we observe." |
| "We are the first to compute reliability coefficients for an LLM inventory" | **False.** Serapio-García et al. (2307.00184, 2023) already report α, Guttman λ₆ and McDonald ω in the mid-to-high 0.90s for Flan-PaLM | "Reliability coefficients have been computed for LLM inventories before; what is missing is a mindless-null rung and a discriminability comparison against it." |
| "We refute Kaiser & Enderby" / "LLMs attribute sentience to themselves" *(now settled experimentally — S5 reproduces their direction; RESULTS.md)* | Their Llama-3.1-8b was **unquantised** and used their system-prompt format; ours is Q4 with a plain completion prompt. Their Qwen3-32b is near-perfectly coherent | "Administering the same battery to the same model under a different but reasonable administration reverses the published direction of the human-vs-self contrast. The result is not invariant to administration." |
| "We discovered acquiescence in LLMs" | Dorner et al. 2023 and Braun 2025 both predate us — and **disagree on the direction** | "Published estimates of LLM response bias disagree on direction; our administration produces extreme agree-bias, and we measure its effect against an analytic random-responder floor." |
| "The 1.5B models are indistinguishable from every null" | **False.** Both separate from the lexical null N2 — AUC 0.387 [0.342, 0.432] and 0.415 [0.365, 0.467] — but **below** 0.5, i.e. the mindless null out-scores them | "The 1.5B rungs are indistinguishable from the keyed null and three of the four others; against the lexical null they separate in the direction of scoring lower, which is not evidence of a coherent profile." |
| Quoting an AUC without its interval | The claim is about two **regimes**; a bare 0.505 invites "that's just noise, so is 0.897" | Always: "0.505, 95% CI [0.448, 0.563]" and "0.897, 95% CI [0.874, 0.918]" — non-overlapping |
| "Low answer-mass causes low discriminability" | **n = 3 systems.** No relationship is estimable | "The systems whose intervals contain chance had mass 0.28–0.59; the one that discriminated had ≈1.0. We report the diagnostic and recommend it; we do not model it." |
| "α is inflated, therefore invalid" | α is doing exactly what it is defined to do | "α is the intraclass correlation of a one-factor model; it is satisfied by any responder with a per-administration offset, mind or no mind." |

---

## 6. CITATION STATUS — resolved by verification pass S1 (2026-08-15)

**Full record: `CITATIONS.md`.** Summary of the two items this section previously blocked:

- **Long/Sebo/Butlin gap-ranking — DO NOT USE.** The primary PDF was retrieved and read (the 403 was a
  user-agent block). The paper does **not** rank gaps. **Replacement claim, verified and checkable:**
  in its 42,455 words, "psychometric", "Cronbach", "internal consistency", "test-retest", "baseline"
  and "control condition" occur **zero** times; reliability of self-report is addressed via "patterns
  of convergence and divergence". See `CITATIONS.md` §1.1.
- **"α > 0.8" attributed to arXiv:2505.08245 — MISATTRIBUTED.** That paper is a systematic review
  (Ye et al.) reporting no coefficients. The real source is **Serapio-García et al. 2023
  (arXiv:2307.00184)**, which reports α/λ₆/ω in the mid-to-high 0.90s. It must be cited and positioned
  against — see `CITATIONS.md` §3.1.

**Still unverified, still forbidden:** Dorner et al. (2023) and Xie et al. (2025) — both currently
secondary-sourced. `CITATIONS.md` §6.

**Standing rule:** every citation is verified against its primary source before it ships. Six citation
errors have been caught in this project; all six were caught by fetching the source, none by memory.

---

## 7. HOW THE ARGUMENT UPGRADED (record of why the 8B rung was worth running)

**Before 8B:**
> "We found one situation where reliability is high but discriminability is poor."
> — open to the rebuttal *"maybe 1.5B models are just weak."*

**After 8B:**
> "Across a mindless null and models of differing capability, conventional internal consistency
> remains tightly clustered while discriminability varies dramatically. Therefore internal
> consistency alone is insufficient to characterise the measurement quality of AI-welfare
> instruments."

The 8B rung removed the easy objection and made the result **less dependent on the specific failure
mode of the 1.5B models.**
