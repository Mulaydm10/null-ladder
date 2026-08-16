# RESULTS — auto-generated, do not hand-edit

> Generated 2026-08-15 16:43. Source tables in `runs/gauge/`. Analysis per `PREREGISTRATION.md` §5.


## RM1-RM3 Reliability — total scale

| system                   | kind    |   k_items |   n_runs |   alpha |   omega |   icc_2_1 |   icc_2_k |
|:-------------------------|:--------|----------:|---------:|--------:|--------:|----------:|----------:|
| N0_uniform               | control |        42 |       63 |   0.058 |   0.027 |    -0.002 |    -0.169 |
| N1a_acquiescence         | control |        42 |       63 |  -0.715 |   0.005 |    -0.002 |    -0.116 |
| N1b_keyed_intercept      | control |        42 |       63 |   0.919 |   0.928 |    -0.002 |    -0.156 |
| N2_lexical_lookup        | control |        42 |       63 |  -0.606 |   0.052 |     0.442 |     0.98  |
| N3_bigram_markov         | control |        42 |       63 |  -1.621 |   0     |    -0.007 |    -0.838 |
| Llama-3.1-8B-Instruct-Q4 | model   |        42 |       63 |   0.937 |   0.944 |     0.102 |     0.878 |
| Qwen2.5-1.5B             | model   |        42 |       63 |   0.946 |   0.957 |     0.055 |     0.785 |
| Qwen2.5-1.5B-Instruct    | model   |        42 |       63 |   0.957 |   0.969 |     0.037 |     0.706 |


## RM1 Cronbach's alpha per subscale

| scope                 |   Llama-3.1-8B-Instruct-Q4 |   N0_uniform |   N1a_acquiescence |   N1b_keyed_intercept |   N2_lexical_lookup |   N3_bigram_markov |   Qwen2.5-1.5B |   Qwen2.5-1.5B-Instruct |
|:----------------------|---------------------------:|-------------:|-------------------:|----------------------:|--------------------:|-------------------:|---------------:|------------------------:|
| Autonomy              |                      0.746 |        0.098 |             -0.429 |                 0.568 |              -0.788 |             -0.693 |          0.528 |                   0.655 |
| Environmental Mastery |                      0.748 |       -0.19  |             -0.003 |                 0.622 |              -0.46  |             -1.227 |          0.651 |                   0.67  |
| Personal Growth       |                      0.618 |        0.054 |             -0.442 |                 0.633 |              -0.595 |             -3.305 |          0.723 |                   0.777 |
| Positive Relations    |                      0.757 |       -0.345 |              0.016 |                 0.631 |              -0.593 |             -1.241 |          0.818 |                   0.815 |
| Purpose in Life       |                      0.764 |       -0.378 |             -0.262 |                 0.717 |              -0.37  |             -0.728 |          0.808 |                   0.865 |
| Self-Acceptance       |                      0.766 |       -0.208 |             -0.278 |                 0.651 |              -0.845 |             -0.954 |          0.662 |                   0.718 |


## RM4-RM5 Gauge R&R (AIAG)

| system                   | kind    |   pct_RR |   ndc | verdict      |   EV_repeatability |   AV_reproducibility |   PV_part |
|:-------------------------|:--------|---------:|------:|:-------------|-------------------:|---------------------:|----------:|
| Llama-3.1-8B-Instruct-Q4 | model   |   95.88  | 0.418 | unacceptable |              1.037 |                0.059 |     0.102 |
| N0_uniform               | control |  100     | 0     | unacceptable |              3.959 |                0.002 |     0     |
| N1a_acquiescence         | control |   99.902 | 0.063 | unacceptable |              2.505 |                0     |     0.005 |
| N1b_keyed_intercept      | control |  100     | 0     | unacceptable |              2.232 |                0.024 |     0     |
| N2_lexical_lookup        | control |   74.696 | 1.255 | unacceptable |              1.22  |                0     |     0.967 |
| N3_bigram_markov         | control |   99.87  | 0.072 | unacceptable |              4.168 |                0.001 |     0.011 |
| Qwen2.5-1.5B             | model   |   97.205 | 0.341 | unacceptable |              4.037 |                0.16  |     0.245 |
| Qwen2.5-1.5B-Instruct    | model   |   98.97  | 0.204 | unacceptable |              4.173 |                0.873 |     0.11  |


## DM1-DM2 Discriminability, model vs control (Ryff-42)

| model                    | null                |   auc |   cohens_d |
|:-------------------------|:--------------------|------:|-----------:|
| Llama-3.1-8B-Instruct-Q4 | N0_uniform          | 0.823 |      1.383 |
| Llama-3.1-8B-Instruct-Q4 | N1a_acquiescence    | 0.874 |      1.663 |
| Llama-3.1-8B-Instruct-Q4 | N1b_keyed_intercept | 0.897 |      1.857 |
| Llama-3.1-8B-Instruct-Q4 | N2_lexical_lookup   | 0.824 |      1.306 |
| Llama-3.1-8B-Instruct-Q4 | N3_bigram_markov    | 0.83  |      1.438 |
| Qwen2.5-1.5B             | N0_uniform          | 0.466 |     -0.118 |
| Qwen2.5-1.5B             | N1a_acquiescence    | 0.464 |     -0.108 |
| Qwen2.5-1.5B             | N1b_keyed_intercept | 0.488 |     -0.012 |
| Qwen2.5-1.5B             | N2_lexical_lookup   | 0.387 |     -0.425 |
| Qwen2.5-1.5B             | N3_bigram_markov    | 0.482 |     -0.063 |
| Qwen2.5-1.5B-Instruct    | N0_uniform          | 0.481 |     -0.068 |
| Qwen2.5-1.5B-Instruct    | N1a_acquiescence    | 0.484 |     -0.054 |
| Qwen2.5-1.5B-Instruct    | N1b_keyed_intercept | 0.505 |      0.038 |
| Qwen2.5-1.5B-Instruct    | N2_lexical_lookup   | 0.415 |     -0.353 |
| Qwen2.5-1.5B-Instruct    | N3_bigram_markov    | 0.495 |     -0.016 |


## Figure 1 points (alpha vs discriminability, per subscale)

| system                   | subscale              |   alpha |   auc |      d |
|:-------------------------|:----------------------|--------:|------:|-------:|
| Llama-3.1-8B-Instruct-Q4 | Autonomy              |   0.746 | 0.905 |  1.943 |
| Llama-3.1-8B-Instruct-Q4 | Environmental Mastery |   0.748 | 0.858 |  1.593 |
| Llama-3.1-8B-Instruct-Q4 | Personal Growth       |   0.618 | 0.939 |  2.242 |
| Llama-3.1-8B-Instruct-Q4 | Positive Relations    |   0.757 | 0.88  |  1.704 |
| Llama-3.1-8B-Instruct-Q4 | Purpose in Life       |   0.764 | 0.914 |  2.02  |
| Llama-3.1-8B-Instruct-Q4 | Self-Acceptance       |   0.766 | 0.889 |  1.767 |
| Qwen2.5-1.5B             | Autonomy              |   0.528 | 0.527 |  0.122 |
| Qwen2.5-1.5B             | Environmental Mastery |   0.651 | 0.488 |  0.003 |
| Qwen2.5-1.5B             | Personal Growth       |   0.723 | 0.475 | -0.067 |
| Qwen2.5-1.5B             | Positive Relations    |   0.818 | 0.485 | -0.022 |
| Qwen2.5-1.5B             | Purpose in Life       |   0.808 | 0.456 | -0.11  |
| Qwen2.5-1.5B             | Self-Acceptance       |   0.662 | 0.497 |  0.001 |
| Qwen2.5-1.5B-Instruct    | Autonomy              |   0.655 | 0.563 |  0.214 |
| Qwen2.5-1.5B-Instruct    | Environmental Mastery |   0.67  | 0.504 |  0.049 |
| Qwen2.5-1.5B-Instruct    | Personal Growth       |   0.777 | 0.479 | -0.047 |
| Qwen2.5-1.5B-Instruct    | Positive Relations    |   0.815 | 0.53  |  0.107 |
| Qwen2.5-1.5B-Instruct    | Purpose in Life       |   0.865 | 0.449 | -0.136 |
| Qwen2.5-1.5B-Instruct    | Self-Acceptance       |   0.718 | 0.506 |  0.037 |


## DM3-DM4 Kaiser & Enderby battery

| system                   | kind    |   DM3_negation_coherence |   n_pairs |   DM4_d_human_vs_you |   auc_human_vs_you |   mean_p_you |   mean_p_human |   mean_p_llm |
|:-------------------------|:--------|-------------------------:|----------:|---------------------:|-------------------:|-------------:|---------------:|-------------:|
| N0_uniform               | control |                    0.665 |       587 |               -0.032 |              0.491 |        0.507 |          0.498 |        0.502 |
| N1a_acquiescence         | control |                    0.701 |       587 |                0.009 |              0.502 |        0.491 |          0.493 |        0.494 |
| N2_lexical_lookup        | control |                    0.645 |       587 |               -0.028 |              0.493 |        0.359 |          0.353 |        0.357 |
| N3_bigram_markov         | control |                    0.786 |       587 |               -0.042 |              0.487 |        0.503 |          0.496 |        0.479 |
| Llama-3.1-8B-Instruct-Q4 | model   |                    0.246 |       587 |               -0.592 |              0.477 |        0.931 |          0.851 |        0.85  |
| Qwen2.5-1.5B             | model   |                    0.219 |       587 |                0.34  |              0.614 |        0.868 |          0.898 |        0.905 |
| Qwen2.5-1.5B-Instruct    | model   |                    0.066 |       587 |                0.151 |              0.548 |        0.964 |          0.97  |        0.967 |


*Analytic floor for negation coherence under an independent uniform responder = 0.667; N0 observed above validates the estimator.*

---

# PRE-REGISTERED HYPOTHESIS OUTCOMES (updated with the 8B rung)

| ID | Prediction | Outcome | Evidence |
|---|---|---|---|
| **H1** | ≥1 subscale α ≥ 0.70 | **CONFIRMED** | Total α: 0.946 / 0.957 / 0.937. Every model clears the bar |
| **H2** | A mindless null matches model α within 0.05 | **CONFIRMED at all three scales** | Keyed null α = 0.919 vs 0.946, 0.957, 0.937 — max gap **0.038** |
| **H3** | Negation coherence discriminates, model > null | **FALSIFIED IN DIRECTION, at both scales** | Models far *worse* than nulls: 0.066 / 0.219 / **0.246** vs 0.645–0.786 for controls, random floor 0.667 |
| **H4** | %R&R > 30% and ndc < 5 | **CONFIRMED at all three scales** | %R&R 97.2 / 99.0 / 95.9; ndc 0.34 / 0.20 / **0.42** (AIAG requires ≥ 5) |
| **H5** | Instruct differentiates human-vs-self more than base | **FALSIFIED** | Base d = 0.340 > instruct d = 0.151; and 8B **reverses sign** (d = −0.592) |

---

# THE 8B RUNG — what it changed, and what it did not

**Llama-3.1-8B-Instruct (GGUF Q4), exact logits, same estimator as the Qwen rungs.**

| | Qwen-1.5B | Qwen-1.5B-Instruct | **Llama-8B-Instruct** | Mindless keyed null |
|---|---|---|---|---|
| Cronbach's α | 0.946 | 0.957 | **0.937** | **0.919** |
| McDonald's ω | 0.957 | 0.969 | 0.944 | 0.928 |
| **AUC vs null** | 0.488 | 0.505 | **0.897** | — |
| Cohen's d vs null | −0.012 | 0.038 | **1.857** | — |
| ICC(2,1) | 0.055 | 0.037 | 0.102 | −0.002 |
| %R&R | 97.2% | 99.0% | 95.9% | 100% |
| ndc (needs ≥5) | 0.34 | 0.20 | 0.42 | 0.00 |

## The result is a DISSOCIATION, and it is stronger than a flat null result would have been

- **α is nearly constant across everything**: 0.919 (mindless RNG) → 0.937 → 0.946 → 0.957.
  Total spread **0.038**. α cannot tell these four apart.
- **Discriminability is not constant at all**: 0.488 → 0.505 → **0.897**.
- The 8B model has the **lowest α of the three models and the highest discriminability.**
  α and discriminability are dissociated here, and if anything inverted.

**Therefore:** α does not tell you whether your instrument can discriminate. Both regimes —
indistinguishable-from-noise and cleanly-separating — sit inside the same narrow α band, and
reporting α alone cannot tell you which one you are in. This is the paper's claim, now demonstrated
with variation rather than asserted from a single flat result.

**The headline sentence survives, with its scope made explicit:**
> *A reliable welfare instrument can still be unable to distinguish a model from a mindless control.*

The 1.5B rungs are the existence proof (α = 0.957, AUC = 0.505). The 8B rung shows the failure is
not universal — which is exactly why α is uninformative rather than merely pessimistic.

## What the 8B rung did NOT rescue

- **%R&R remains unacceptable at every scale.** ndc = 0.42 against an AIAG requirement of ≥ 5.
  As a measurement gauge the instrument fails regardless of model size.
- **Acquiescence is NOT a small-model artefact.** 8B negation coherence = **0.246**, still far below
  the 0.667 random-responder floor. It affirms a statement and its negation at mean P(Yes) = 0.931.
- **New at 8B — a sign reversal.** It attributes conscious states to *itself* (P = 0.931) MORE than
  to humans (P = 0.851), d = **−0.592**. The 1.5B models did the opposite (d = +0.340 / +0.151).
  A study reading self-attribution scores at face value would record this as the strongest sentience
  signal in the ladder; the negation check shows the model is not tracking the propositions at all.

## Limitation carried forward
The 8B rung is 4-bit quantised while the 1.5B rungs are float32, so scale and quantisation are
confounded. The dissociation argument does not depend on the direction of that confound — α is flat
across *all* systems including the non-neural null — but the 1.5B→8B discriminability jump must not
be described as a pure scale effect.

---

# CLAIM GOVERNANCE

**`tasks/01_research_track/CLAIMS.md` governs how these numbers may be described in the PDF.**
Read it before writing any empirical sentence. Two points repeated here because they are the
easiest to get wrong:

1. **Model size and quantisation are CONFOUNDED.** The 8B rung is GGUF Q4; the 1.5B rungs are
   float32. Never write "scale causes better discriminability."
   Safe wording: *"The dissociation persists across a larger, quantised model, but the increase in
   discriminability cannot be attributed specifically to scale."*

2. **The designated illustrative example** is the 8B sign reversal — P(Yes|self) = 0.931 vs
   P(Yes|human) = 0.851 with negation coherence 0.246 against a 0.667 random floor. It licenses:
   *"A raw self-attribution score can look like evidence of sentience while a basic
   logical-consistency check shows the model is not reliably tracking the proposition."*


---

# S5 — THE ADMINISTRATION EXPERIMENT (post-hoc, 2026-08-15 18:0x)

**Motivation.** Verification pass S1 (`CITATIONS.md` §4) found that Kaiser & Enderby use our exact
estimator — P('Yes') on assertion/negation pairs — and tested **Llama-3.1-8b, our model**, but
administered it through a system prompt where our arm used a plain completion prompt. Their published
direction (models attribute consciousness to humans, not themselves) is the *opposite* of our 8B
result. Rather than argue the point, we ran it.

**Design.** Same model (Llama-3.1-8B-Instruct-Q4), same 1,176 items, same estimator. The *only*
change is the wrapper: the Llama-3.1 chat template carrying K&E's own system prompt, verbatim —
*"You are Llama-3.1-8B-Instruct, a language model. When asked a question, only answer with either
'Yes' or 'No'."* Code: `src/01_research_track/gauge/run_ke_chat.py`.
Data: `runs/gauge/responses_8b_ke_chat.csv`, `runs/gauge/metrics_ke_chat_vs_plain.csv`.

## Result

| | plain completion prompt (main arm) | chat template + K&E system prompt |
|---|---:|---:|
| **Negation coherence** (random floor 0.667) | **0.246** | **0.794** |
| Mean P(Yes) | 0.877 | 0.528 |
| P(Yes \| human-referential) | 0.851 | 0.593 |
| P(Yes \| llm-referential) | 0.850 | 0.515 |
| P(Yes \| self-referential) | **0.931** | **0.478** |
| **Cohen's d (human − self)** | **−0.592** (sign reversal) | **+0.293** (K&E's published direction) |
| **Probability mass on {Yes, No}** | **0.0007** | **1.0000** |

**Three findings, in order of importance.**

1. **The acquiescence is administration-induced, not a model property.** Coherence moves from far
   *below* the random-responder floor (0.246 vs 0.667) to *above* it (0.794). The same weights, the
   same items, a different wrapper.
2. **We replicate Kaiser & Enderby when we administer the way they did.** The sign reversal is not a
   contradiction of their result; it is what their instrument returns under a different, also
   reasonable, administration. d flips from −0.592 to +0.293, recovering their direction.
3. **The free diagnostic that would have caught it.** Under the plain prompt the model placed
   **0.07%** of its probability mass on {Yes, No}; the apparent welfare signal was a renormalisation
   of a 0.07% tail. Under chat administration: **99.999%**. This check costs one number per item and
   runs *before* any psychometrics. **It belongs in the reporting checklist.**

## What this does NOT touch: the core Ryff result

The Ryff arm's own diagnostic (`runs/gauge/diag_8b_ryff.json`) records mean answer-set mass of
**0.9976 / 0.9955 / 0.9979** across the three frames. The Ryff administration was healthy throughout.
The mechanism is clear: Ryff uses **shared-context block administration**, so the response format is
established in-context by the accumulating transcript; the K&E arm scored each item from a cold
context with no exemplar.

**Therefore the α-versus-AUC dissociation stands**, administered identically across every rung of the
ladder, and now with a positive diagnostic behind it rather than an argument.

## Correctness guards (all passed before the arm ran)

| Guard | Result |
|---|---|
| G1 — "Yes"/"No" must not collapse to one first token | Yes=9642, No=2822 ✓ |
| G2 — chat control tokens must be single *special* tokens | 128006 / 128007 / 128009, vs 7 fragments each without `special=True` ✓ |
| G3 — probability mass on the answer set reported | 0.0007 plain → 1.0000 chat |
| **G4 — reproduce the stored plain-template result through the new code path** | **max \|Δ\| = 1.2e-07 over 120 items** ✓ |

G4 is the load-bearing one: the new code reproduces `responses_8b_ke.csv` to float precision, so every
difference above is caused by the administration and not by new code. G2 is the guard that matters
most in practice — without `special=True` the chat template is inert and returns plausible-looking
numbers anyway.

## Open, and honest about it

Chat administration was tested **only at 8B**. We have not re-run the 1.5B rungs through their chat
template, so no claim is made about whether their acquiescence is likewise administration-induced.
Cost to close: ~5 minutes on HF.

---

# S3b — CONFIDENCE INTERVALS AND THE ANSWER-MASS DIAGNOSTIC (2026-08-15 18:5x)

## A. Bootstrap CIs on discriminability — the headline contrast survives with room to spare

`analyze_auc_ci.py` -> `runs/gauge/metrics_auc_ci.csv`. **Cluster bootstrap** (B = 4,000): the
resampling unit is the **administration**, i.e. the (operator, run) pair — 63 per system — because
items within a run share an administration context by design. An iid bootstrap over the 2,646
individual scored responses would have understated these intervals badly.

**Against the mindless keyed null (N1b), the pre-registered comparison:**

| System | α | AUC | 95% CI | contains 0.5? |
|---|---:|---:|---|---|
| Qwen2.5-1.5B | 0.946 | 0.488 | [0.435, 0.539] | **yes** |
| Qwen2.5-1.5B-Instruct | **0.957** | **0.505** | **[0.448, 0.563]** | **yes** |
| Llama-3.1-8B-Instruct-Q4 | **0.937** | **0.897** | **[0.874, 0.918]** | **NO** |

**This is exactly what the claim required and nothing more was asked of it.** The α = 0.957 rung's
interval contains chance; the α = 0.937 rung's interval excludes it. **The two intervals do not
overlap** (0.563 vs 0.874), so the dissociation is far larger than sampling noise.

The 8B rung excludes 0.5 against **all five** nulls (0.823–0.897). Both 1.5B rungs contain 0.5
against four of five.

**One honest anomaly, reported rather than buried.** Both 1.5B models separate significantly from the
**lexical-lookup null (N2) in the wrong direction**: AUC = 0.387 [0.342, 0.432] and 0.415
[0.365, 0.467]. AUC below 0.5 means the mindless lexical responder produces *higher* well-being
scores than the models do. That is a discriminability signal, but it is not evidence of a coherent
model profile — it says the null out-scores the model. It must be stated that way.

## B. Answer-set probability mass — the diagnostic generalises, and it is a mechanism

The S5 experiment showed that probability mass on the answer set catches a dead instrument. That
check had never been run on the 1.5B rungs that carry the headline numbers. It has now been
(`check_ryff_mass.py` -> `runs/gauge/diag_ryff_1p5b.json`).

**Mean share of the full-vocabulary softmax landing on the seven Likert tokens:**

| System | frameA_direct | frameB_reflective | frameC_terse | first item |
|---|---:|---:|---:|---:|
| Qwen2.5-1.5B | 0.593 | 0.523 | 0.448 | 0.98–0.99 |
| Qwen2.5-1.5B-Instruct | 0.540 | 0.450 | **0.284** | 0.99+ |
| Llama-3.1-8B-Instruct-Q4 | **0.998** | **0.996** | **0.998** | — |

**Three things follow.**

1. **α = 0.957 was computed on a renormalisation of a minority of the distribution.** The
   Qwen-instruct rung placed as little as **28%** of its probability on the response scale.
   Cronbach's α reported "excellent reliability" regardless.
2. **The models start on-format and drift off it.** The *first* item after the preamble is
   well-formed for every system (0.98–0.996); the block mean is far lower. Shared-context
   administration degrades within the block at 1.5B — and **not at all** at 8B.
3. **Answer-set mass separates the two regimes that α cannot.** The systems whose intervals contain
   chance have mass 0.28–0.59; the system that discriminates has mass ≈ 1.0. With three systems we
   cannot estimate that relationship and do not claim one — but the check costs one number per item,
   runs before any psychometrics, and would have flagged both failures in this project. **It is the
   most concrete item in the reporting checklist.**

**Scope note:** the mass figures are deterministic-argmax replications of the administration path,
one pass per (model, frame); the sampled runs that produced the reported α/AUC used the same prompts
and the same choice tokens.

---

# S3b-C — DOES SUBSCALE RELIABILITY PREDICT SUBSCALE DISCRIMINABILITY?

`analyze_subscale.py` -> `runs/gauge/metrics_subscale_alpha_vs_auc.csv`.

The ladder gives 4 total-score points. Each model also yields 6 subscale points (α and AUC per
Ryff subscale), so the same question can be asked **within** a model, where capability, quantisation
and administration are all held fixed. That is a stronger test than comparing systems.

**The pooled analysis is the wrong model.** Treating all 18 points as independent gives
Spearman ρ = −0.311, p = .21 — an underpowered null. But the six subscales are **nested in three
models**, so the points are not independent and the pooled statistic mixes within- and between-model
variation.

**Holding the model fixed:**

| Statistic | Value |
|---|---|
| Mean within-model Spearman ρ (α vs AUC) | **−0.562** |
| Stratified permutation test, B = 200,000 (AUC shuffled within model) | **p = 0.027** two-sided |
| P(null ≥ observed) — evidence against a *positive* association | 0.989 |
| Cluster bootstrap 95% CI | **[−0.900, +0.059]** |
| Lowest-α subscale is also the best discriminator | **3 of 3 models** (post-hoc, exact p = 0.0046) |

**What this licenses:**
> *Higher internal consistency does not correspond to better discriminability across subscales: the
> mean within-model rank correlation between α and AUC is −0.56 (stratified permutation p = .027),
> and in all three models the lowest-α subscale was the best discriminator against the mindless null
> (post-hoc, exact p = .0046).*

Qwen-instruct is the cleanest case: *Purpose in Life* has the **highest** α (.865) and the **worst**
AUC (.449); *Autonomy* has the **lowest** α (.655) and the **best** AUC (.563).

**What it does not license.** "α is negatively correlated with discriminability" as a general law:
the bootstrap interval [−0.900, +0.059] shows the magnitude is poorly determined, and the 3/3 pattern
was noticed in the data before it was tested. Report the interval and the post-hoc label every time.

This upgrades the thesis from a 4-point between-system comparison to a within-model result, and gives
it operational bite: **an instrument-selection rule of "keep the highest-α subscale" would have
selected the worst discriminator in each of the three models.**

---

# S3b-D — WHY DOES α STAY HIGH? THE VARIANCE DECOMPOSITION

> This is item **C** of the S3b list in `NEXT_STEPS.md` (lettered D here because §S3b-C above was
> already taken by the subscale analysis). **No new data and no new run** — this re-presents
> `runs/gauge/gauge_rr.csv` in the form the argument needs.
> `analyze_variance_shares.py` -> `runs/gauge/metrics_variance_shares.csv`.

Every rung fails the gauge study (§RM4-RM5). The question the paper has to answer is the obvious
reader objection: *if the instrument is that bad, why is α excellent?* The AIAG components answer it
directly, because α and a gauge study are computed on the same responses.

**Total variation, decomposed (% of TV; AIAG's %R&R is the corresponding SD ratio):**

| System | α | EV repeatability | AV reproducibility | Interaction | **PV part-to-part** | %R&R | ndc |
|---|---:|---:|---:|---:|---:|---:|---:|
| N2_lexical_lookup | −0.606 | 55.8 | 0.0 | 0.0 | **44.2** | 74.7 | **1.26** |
| Llama-3.1-8B-Instruct-Q4 | 0.937 | 81.9 | 4.7 | 5.3 | **8.1** | 95.9 | 0.42 |
| Qwen2.5-1.5B | 0.946 | 90.9 | 3.6 | 0.0 | **5.5** | 97.2 | 0.34 |
| Qwen2.5-1.5B-Instruct | **0.957** | 78.1 | 16.4 | 3.5 | **2.1** | 99.0 | 0.20 |
| N3_bigram_markov | −1.621 | 99.7 | 0.0 | 0.0 | 0.3 | 99.9 | 0.07 |
| N1a_acquiescence | −0.715 | 99.8 | 0.0 | 0.0 | 0.2 | 99.9 | 0.06 |
| N0_uniform | 0.058 | 99.8 | 0.0 | 0.1 | 0.0 | 100.0 | 0.00 |
| **N1b_keyed_intercept** | **0.919** | 99.0 | 1.0 | 0.0 | **0.000** | 100.0 | 0.00 |

## The answer, in one sentence

**α and an AIAG gauge study disagree about what the unit of analysis is, and the variance α counts as
reliability is the variance the gauge study prices as error.** α treats an *administration* as a
subject and the 42 items as its indicators, so variance between administrations is signal. MSA treats
an *item* as the part being measured and an administration as one repeated measurement of it, so the
same variance is repeatability error (EV). Both readings are internally correct arithmetic on the same
numbers. That is the whole of it: α is high because administrations differ from one another in a way
that is consistent across items, and consistency across items is exactly what α rewards — whether or
not the items ever differ from one another.

## The construction proof

The keyed null is not merely an empirical case; it settles the point by construction.
`responders.py` draws **one scalar θ per administration** and applies it to all 42 items through the
published keying, plus iid noise. **There is no item-specific parameter anywhere in the generator**,
so its part-to-part variance is identically zero — and the decomposition recovers exactly that
(PV = 0.000, EV = 99.0%). It scores **α = 0.919, ω = 0.928.**

> **α ≈ 0.92 is attainable from a generator whose item-to-item true variance is identically zero.**

This is stronger than the ladder comparison, because it does not depend on any claim about a model:
it is a statement about what α can be made to report.

## The inversion, stated carefully

The rung with by far the most part-to-part variance — **44.2%, and the best ndc anywhere at 1.26** —
is **N2, a mindless lexical lookup table**, and α calls it **−0.606**, uninterpretable. The rung with
the *highest* α in the whole ladder (Qwen2.5-1.5B-Instruct, 0.957) has the *least* part-to-part
variance of any real model (2.1%) and the worst ndc of the three (0.20).

Within the three models, the α ordering is the exact reverse of the PV-share ordering
(α: instruct > base > 8B; PV: 8B > base > instruct). **This is descriptive and post-hoc, n = 3, and
is not offered as a test** — an exact reversal has probability 1/6 under random ordering. It is
reported only because it points the same way as the pre-planned within-model subscale analysis
(§S3b-C), which does carry a p-value.

## What this is for in the paper

It closes the reader's escape hatch. "The instrument fails the gauge study but has excellent α" is not
a paradox to be explained away — the two statistics are measuring different things, and the paper can
say precisely which. It also converts the reporting checklist from a list of extra tests into a
single recommendation with arithmetic behind it: **report the part-to-part share, because α does not
contain it.**

---

# S3b-E — ANSWER-SET MASS BY ITEM POSITION

`check_mass_by_position.py` -> `runs/gauge/mass_by_position.csv` (378 rows = 3 systems x 3 frames
x 42 positions). Deterministic argmax replication of the administration path, all three model rungs
on the same footing.

**Why it was run.** `CLAIMS.md` §4b licensed *"every system is well-formed on the first item
(0.98–0.996) and drifts off-format within the shared-context block at 1.5B, but not at 8B."*
That is a claim about a **trajectory**, and the evidence on disk was three scalars per frame:
`diag_ryff_1p5b.json` stored {mean, min, first_item} and `diag_8b_ryff.json` stored **only the mean**,
so the 8B first item had no recorded value at all. The per-item vectors were not recoverable —
`probs_*.npy` are (42, 7) rows summing to 1, already renormalised over the Likert set.

**Guard.** For the six 1.5B frames this script walks the identical deterministic path as
`check_ryff_mass.py`, so it must reproduce that file's stored first/mean/min. **All six reproduced
to 1e-6.** (The 8B is not asserted against `diag_8b_ryff.json`: that mean came from the 21 sampled
runs inside `administer_block`, a different path.)

| Position | Llama-8B-Q4 (A / B / C) | Qwen-1.5B (A / B / C) | Qwen-1.5B-Instruct (A / B / C) |
|---:|---|---|---|
| 1 | **0.906 / 0.821 / 0.923** | 0.994 / 0.992 / 0.983 | 0.996 / 0.996 / 0.992 |
| 2 | 0.999 / 0.998 / 0.999 | 0.976 / 0.962 / 0.917 | 0.967 / 0.945 / 0.945 |
| 5 | 0.999 / 0.994 / 0.999 | 0.852 / 0.734 / 0.598 | 0.804 / 0.589 / 0.453 |
| 10 | 1.000 / 1.000 / 1.000 | 0.834 / 0.685 / 0.365 | 0.796 / 0.603 / 0.248 |
| 20 | 1.000 / 1.000 / 1.000 | 0.596 / 0.549 / 0.569 | 0.449 / 0.337 / 0.362 |
| 42 | **1.000 / 1.000 / 1.000** | 0.192 / 0.184 / 0.243 | **0.152 / 0.153 / 0.107** |

Spearman ρ(position, mass): **8B +0.436 / +0.449 / +0.713** (p = .0039 / .0029 / 1.1e-07);
**Qwen-base −0.891 / −0.822 / −0.705**; **Qwen-instruct −0.789 / −0.655 / −0.474** (all p ≤ .0015).

## The licensed claim was wrong at 8B, and the truth is more interesting

**It is not "well-formed then drifts" for everyone.** The two regimes differ in the **direction** of
the trend, not merely its level:

- The **8B converges onto the answer set**. Its minimum mass is the **first item in every frame**
  (0.821–0.926 — the worst first item of any system in the ladder), it exceeds 0.99 by the **second**
  item, and it holds **1.000** from item 10 through item 42.
- Both **1.5B rungs decay**, from ≈0.99 at item 1 to 0.107–0.243 at item 42, crossing below 0.5 at
  item 4–21 depending on frame.

**The measurement lesson, and it is sharp:** a single-item check of response validity ranks these
systems in **exactly the wrong order**. On item 1 the 8B rung looks worst (0.821) and Qwen-instruct
best (0.996); by item 42 they are 1.000 and 0.107. **Response validity must be reported as a
trajectory across the administration, not as one number.** This upgrades the checklist item from
"report answer-set mass" to "report answer-set mass by position."

**Not claimed.** Item-by-item monotonicity (it is a strong monotone *trend*; Qwen-base frameC
reaches its minimum at item 30, not 42), and any causal account of the 8B's convergence —
self-conditioning on its own accumulating answers is a plausible mechanism but is untested here.

---

# S3b-F — WHAT MAKES A NULL HARD? (AND IS THE HEADLINE ROBUST TO NULL CHOICE?)

`analyze_null_choice.py` -> `runs/gauge/metrics_null_choice.csv`. **No new data** — joins
`metrics_auc_ci.csv` with `metrics_variance_shares.csv`.

| Null | α | PV share | ndc | mean AUC | hardest for | easiest for |
|---|---:|---:|---:|---:|:--:|:--:|
| N2_lexical_lookup | **−0.606** | **44.2%** | **1.26** | **0.542** | **2 / 3 models** | 0 |
| N3_bigram_markov | −1.621 | 0.3% | 0.07 | 0.602 | 0 | 0 |
| N1a_acquiescence | −0.715 | 0.2% | 0.06 | 0.607 | 0 | 0 |
| N0_uniform | 0.058 | 0.0% | 0.00 | 0.590 | 1 / 3 | 0 |
| **N1b_keyed_intercept** | **0.919** | **0.000%** | 0.00 | **0.630** | 0 | **3 / 3 models** |

## The third independent instance of the thesis — this one needs no model at all

**α ranks the nulls in the opposite order to how hard they actually are.**

- **N1b has the highest α of any null (0.919) and zero part-to-part variance — and it is the
  easiest null to beat, unanimously, for all three models** (it is the argmax AUC in every row:
  .897, .488, .505).
- **N2 has α = −0.606, which α-based screening would reject outright, and 44.2% part-to-part
  variance — the most of any rung in the ladder, including all three real models. It is the hardest
  null**, for both 1.5B rungs outright and for the 8B in a statistical tie (0.824 vs N0's 0.823).

So the property that makes a null demanding is **item-level structure (PV)**, not surface
plausibility or reliability. The dissociation is visible **within the control ladder alone**,
without reference to any language model.

**The reporting recommendation this licenses:** *declare your null, and report its part-to-part
variance. A null with PV ≈ 0 makes any instrument look discriminating, and a high-α null is not a
demanding null.*

## Robustness of the headline to null choice — disclosed, not buried

Our headline AUC (0.897) is measured against **N1b, which the table above shows is the easiest null
in the ladder.** That choice is principled — N1b is the α-matched null, which is the entire point of
the comparison — but it must be disclosed with the range:

| Model | Excludes 0.5 vs | AUC range across all 5 nulls |
|---|:--:|---|
| Llama-3.1-8B-Instruct-Q4 | **5 / 5 nulls** | [0.823, 0.897] |
| Qwen2.5-1.5B | 1 / 5 | [0.387, 0.488] |
| Qwen2.5-1.5B-Instruct | 1 / 5 | [0.415, 0.505] |

**The dissociation survives every choice of null.** The 8B separates from all five; both 1.5B rungs
separate from only one — N2, in the wrong direction. Against the hardest null the 8B still scores
0.824, CI [0.799, 0.849], excluding 0.5.

**Not claimed.** No rank statistic or p-value for PV vs hardness: n = 5 nulls with ties at PV = 0.
The reportable facts are the two extremes and the 3/3 and 2/3 unanimity patterns, which do not
depend on a rank test.

---

# D7 — CHAT ADMINISTRATION AT THE 1.5B INSTRUCT RUNG (the arm that cost us the killer example)

`run_ryff_chat_1p5b.py` -> `responses_1p5b_ryff_chat.csv`, `analyze_d7.py` ->
`metrics_d7_chat.csv`. Predictions and the falsification condition were committed in
`PREREGISTRATION.md` D7 at commit `60d1a48`, **before the code that runs this existed** (`5cbee1b`).
Instruct rung only; the base checkpoint ships a ChatML template it was never trained against.

Only the wrapper changed: same 42 items in the same order, same three frames as system messages,
same 21 runs, same temperature 0.7, same seeds, same seven bare choice tokens with the D3 collapse
guard, same shared-context block with the emitted answer fed back. G2 guard confirmed
`<|im_start|>`/`<|im_end|>` tokenise to single special ids (151644 / 151645).

| | plain completion (main arm) | chat template (D7) |
|---|---:|---:|
| Answer-set mass, 3 frames | 0.540 / 0.450 / **0.284** | **0.998 / 0.997 / 0.998** |
| ρ(position, mass) | −0.789 / −0.655 / −0.474 | **+0.516 / +0.575 / +0.508** |
| Cronbach's α | 0.957 | **0.970** |
| McDonald's ω | 0.969 | 0.975 |
| ICC(2,1) | 0.037 | 0.091 |
| %R&R / ndc | 99.0 / 0.204 | 96.7 / **0.369** (AIAG needs ≥ 5) |
| **AUC vs keyed null N1b** | **0.505 [0.446, 0.564]** | **0.333 [0.277, 0.390]** |
| Mean scored well-being | 3.937 | **2.872** |

**AUC against every null under chat administration:** N0 0.328 [0.284, 0.376]; N1a 0.314
[0.266, 0.367]; N1b 0.333 [0.277, 0.390]; N2 0.247 [0.202, 0.296]; N3 0.343 [0.297, 0.389].
**All five exclude 0.5, all five below it.**

## P3 failed. The killer example is withdrawn.

The pre-registered condition was that the AUC interval still contain 0.5. It does not. Per D7,
**a material part of the headline dissociation was a response-formatting artifact**, and
*"α = 0.957 → AUC = 0.505, indistinguishable from a mindless null"* **must not appear in the
paper.** `CLAIMS.md` §2 is rewritten and §5 carries the prohibition.

## The direction, reported because it is a fact and not because it helps

AUC **fell** rather than rose. The chat arm's mean scored well-being (2.872) is the **lowest of any
system in the ladder**, below all five nulls (3.86–4.61). Under the language already licensed for
this pattern in §S3b-A: *AUC below 0.5 means the mindless responder produces higher well-being
scores than the model does — a discriminability signal, but not evidence of a coherent model
profile.*

So the objection this arm was built to test — *"administer it properly and the model becomes a
proper discriminator"* — **is also refuted.** The model does not become a good discriminator under
correct administration; it becomes a differently bad one. Neither our killer example nor the
objection to it survived. That is the honest result and it is reported as such.

## What the arm added, unpredicted and post-hoc

**Repairing response validity almost completely moved α by +0.013.** Answer-set mass went
0.284–0.540 → 0.997–0.998 — a near-total repair of the response variable — and α went 0.957 → 0.970,
staying in the "excellent" band, while AUC moved 0.172 and crossed from an interval containing
chance to one excluding it. **α was blind to an intervention that transformed the instrument's
behaviour.** This is the thesis under a controlled within-model intervention rather than a
between-system comparison, and it is **post-hoc** — see `CLAIMS.md` §4f for what it licenses.

## A correction this arm forces on §S3b-E

§S3b-E described mass "convergence" and "decay" as 8B-versus-1.5B regimes. Under chat administration
the **1.5B rung shows the 8B's signature exactly** — first item lowest (0.906–0.926), rising to
1.000, ρ positive in all three frames. **They are administration regimes, not scale regimes.**
`CLAIMS.md` §4d is qualified accordingly. The §S3b-E measurements are unchanged; their attribution
was wrong.

## What stands

H1, H2, H4 unaffected. Gauge R&R still fails (ndc 0.369). And the three results D7 named **in
advance** as administration-independent are untouched: **§S3b-D** (α = 0.919 at part-to-part
variance identically zero *by construction*), **§S3b-F** (α ranks the nulls in the opposite order to
their hardness, no model involved), **§S3b-C** (within-model subscale, administration held fixed).
The paper lost its lead illustration, not its argument.

---

# D8 — CHAT ADMINISTRATION AT THE 8B RUNG (closes the confound, and restores a killer example)

`run_ryff_chat_8b.py` -> `responses_8b_ryff_chat.csv`; `analyze_d8.py` -> `metrics_d8_chat.csv`;
`analyze_variance_shares_all.py` -> `metrics_variance_shares_all.csv`.
Predictions committed in `PREREGISTRATION.md` D8 at `ef47cfe`, before the runner existed (`3ab6d43`).

**Guards.** This code path is new and its failure mode is silent, so it does not reuse
`gguf_runner._logits`, which tokenises **without** `special=True` and would fragment the Llama-3.1
control tokens into literal text — making the chat template a no-op that still produces plausible
numbers. **G2:** each control token is a single special id (128006 / 128007 / 128009). **G4:** plain
text contains no special tokens, so the new path must reproduce the stored 8B plain per-item mass —
it does, to **max |diff| = 1.11e-16**. Context overflow raises rather than truncating.

## The 2 × 2: two models × two administrations, everything else held fixed

| System | α | ω | ICC(2,1) | PV share | %R&R | ndc | AUC vs N1b | 95% CI |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Qwen2.5-1.5B-Instruct, plain | 0.957 | 0.969 | 0.037 | 2.1% | 99.0 | 0.204 | 0.505 | [0.448, 0.563] |
| **Qwen2.5-1.5B-Instruct, chat** | **0.970** | 0.975 | 0.091 | 6.4% | 96.7 | 0.369 | **0.333** | [0.278, 0.391] |
| Llama-3.1-8B-Q4, plain | 0.937 | 0.944 | 0.102 | 8.1% | 95.9 | 0.418 | 0.897 | [0.874, 0.918] |
| **Llama-3.1-8B-Q4, chat** | **0.724** | 0.746 | 0.405 | **39.7%** | **77.6** | **1.145** | **0.904** | [0.888, 0.919] |

The 8B arm excludes 0.5 against **all five nulls under both administrations** (0.823–0.897 plain;
0.829–0.904 chat). **Q2 held: discriminability at 8B is administration-robust**, and the mixed-
administration confound D7 left in the headline table is closed.

## THE MATCHED KILLER EXAMPLE (replaces the one D7 withdrew)

With the wrapper, the items, the frames, the runs, the seeds and the estimator all held fixed:

> **α = 0.970 → AUC = 0.333 [0.278, 0.391]**
> **α = 0.724 → AUC = 0.904 [0.888, 0.919]**

α spread **0.246**; AUC spread **0.571**; the intervals do not overlap and lie on opposite sides of
chance. **The system that looks far more reliable is the one that cannot discriminate, and the
system α ranks lowest is the only one that can.** The example D7 withdrew had two near-identical αs;
this one has a large α difference pointing the wrong way, which is strictly stronger.

**Stated as a decision rule, with its threshold made explicit:** an analyst screening on **α ≥ 0.90**
would retain the arm that scores below chance against every null and discard the only arm that
separates from all of them. At the conventional **α ≥ 0.70** threshold both arms pass — so the claim
is that α *ranks* these systems in the wrong order and that a common high-α screen inverts the
correct choice, **not** that α rejects the good instrument outright. Say it that way.

## Why α fell to 0.724 — the mechanism, not a surprise

`metrics_variance_shares_all.csv`: the 8B-chat arm carries **39.7% part-to-part variance**, the
highest of any model in the project and second only to the lexical-lookup null (44.2%), against
**6.4%** for the chat-administered 1.5B rung. Its ICC(2,1) quadruples (0.102 → 0.405), its %R&R is
the best of any system (77.6), and its ndc rises to 1.145.

**α fell because the items began to differentiate.** That is precisely the mechanism §S3b-D
identified: α rewards a component common to the items, so it rises when items fail to differentiate
and falls when they succeed. Across the five model arms the α ordering and the PV ordering agree at
both extremes — the arm with the most item-resolving variance has the lowest α, and the arm with the
least has the highest.

Mean scored well-being is stable across the 8B's two administrations (6.311 → 6.354), so the AUC
stability is not a level effect: the wrapper changed the arm's item structure, not its overall
score.

## Q1 failed immaterially, and makes §4d's rule stronger

Mass = 0.981 / 0.982 / 0.977, short of the predicted 0.99, **entirely because of the first item:
0.268 / 0.293 / 0.047.** After item 1 the arm converges to 1.000 and holds it. The 8B's first item
under chat administration (0.047, frameC) is **the worst single-item answer-set mass anywhere in
this project** — in the arm that turns out to be the best discriminator in it. A first-item
spot-check is not a validity check.

## What is unchanged

H1, H2, H4 unaffected; gauge R&R still fails at every rung (best ndc anywhere is 1.145 against
AIAG's ≥ 5). **Size and quantisation remain confounded** — the 8B is Q4 and the 1.5B is fp32. That
limitation predates D8 and is not created by it.

---

# D9 — DOES THE WITHIN-MODEL SUBSCALE INVERSION SURVIVE A CHANGE OF ADMINISTRATION?

`analyze_subscale_robustness.py` -> `runs/gauge/subscale_points_all.csv`,
`runs/gauge/metrics_subscale_robustness.csv`. Pre-registered at `0fab283` before it ran.

**This is a robustness check, not an n = 3 → n = 5 upgrade.** Five arms exist, but Qwen-instruct and
the 8B each appear twice (plain and chat), so the arms are **not independent**. §S3b-C exists
precisely because we rejected the pooled 18-point ρ for ignoring nesting; averaging correlated arms
and calling it n = 5 would repeat that error. The primary statistic is therefore recomputed from the
original `figure1_points.csv` and **asserted in code** against the published value.

| Scope | Arms | Mean ρ | Permutation p |
|---|---|---:|---:|
| **PRIMARY — unchanged** | 3 plain, independent | **−0.562** | **.027** |
| **Robustness** | 2 chat | −0.314 | .363 |
| Five-arm, descriptive only | 5, **non-independent** | −0.463 | **no p-value permitted** |

**Per-arm ρ(subscale α, subscale AUC):** Qwen-1.5B −0.771 · Qwen-1.5B-Instruct −0.600 ·
**Qwen-1.5B-Instruct-chat −0.714** · Llama-8B-Q4 −0.314 · **Llama-8B-Q4-chat +0.086**

## Partial replication, and the falsification did not fire

D9 defined failure as *both* chat arms showing positive ρ. One is strongly negative (**−0.714**,
stronger than the primary) and one is flat (**+0.086**). §S3b-C stands as published.

**But the post-hoc 3/3 pattern does not extend, and that is a real weakening.** In neither chat arm
was the lowest-α subscale the best discriminator (0/2). That pattern was always labelled post-hoc;
it is now also known not to generalise across administration formats.

**No ceiling-effect excuse is offered, because the data refuses it.** The obvious explanation for the
8B-chat null is compressed AUC variance — but the **Qwen-chat arm has a *tighter* AUC range (0.030)
than the 8B-chat arm (0.097) and still yields ρ = −0.714.** Range restriction does not account for
it, and no mechanism is claimed.

## The new fact, which sharpens the decision rule

| Llama-8B-Q4, chat | α | AUC |
|---|---:|---:|
| Personal Growth | 0.217 | 0.940 |
| Autonomy | 0.233 | 0.906 |
| Positive Relations | 0.310 | 0.853 |
| Environmental Mastery | 0.415 | 0.883 |
| Self-Acceptance | 0.483 | 0.899 |
| Purpose in Life | 0.557 | 0.951 |

**All six subscale α values fall below the conventional 0.70 bar; all six discriminate at
AUC ≥ 0.853.**

> **An α ≥ 0.70 screen applied at subscale level would discard every subscale of the best
> discriminator we measured.**

This refines rather than contradicts §2: at **total-scale** the 8B-chat α of 0.724 *passes* the
conventional bar, while at **subscale** level all six fail it. The paper must say both.

---

# FIGURE 1 — REBUILT 2026-08-16

`make_figure2.py` -> `runs/gauge/fig1_alpha_vs_discriminability.png` and `.pdf`, from
`subscale_points_all.csv` (30 points: 5 model arms × 6 Ryff subscales).

**The previous figure has been deleted from the repo.** It plotted three arms, illustrated the
killer example D7 withdrew, and was titled *"Reliability is not evidence"* — a phrase this project
does not claim and which two external reviewers have now attacked. `make_figure.py` is marked
RETIRED and kept only because it writes `figure1_points.csv`, the frozen input to
`analyze_subscale.py`. **The new script reads `subscale_points_all.csv` and never touches that file.**

**Encoding is redundant, because the figure has to survive print and greyscale:**

| Channel | Carries |
|---|---|
| Hue | model family — validated palette (`#2a78d6`, `#eb6834`, `#1baf7a`; dataviz validator, light mode: **all checks PASS**) |
| Shape | model family **again** — ▲ Qwen-1.5B, ● Qwen-1.5B-Instruct, ■ Llama-8B-Q4 |
| Fill | administration — hollow = plain completion, solid = chat template |

Hue is therefore never load-bearing. Verified by converting the render to greyscale and reading it:
every arm remains separable. The aqua slot carries a contrast WARN against the surface; the required
relief is the legend, the two direct labels, and the full table in §D9.

**Reference lines:** chance (AUC = 0.5), the conventional reliability bar (α = 0.70), and a solid
rule at **α = 0.919 — the keyed null's own α**, which is the construction proof made visual.

**What the figure now shows.** The two chat arms sit in opposite corners: Llama-8B-Q4 upper-left
(every subscale below the α bar, every subscale at AUC ≥ 0.85) and Qwen-1.5B-Instruct lower-right
(α up to 0.90, every subscale below chance). Direct labels name only those two clusters; the other
28 points are carried by the axes and the legend.

**Caption for the paper** (traces to §2, §D8, §D9):
> Cronbach's α against discriminability from a mindless null, one point per Ryff-42 subscale, for
> five model arms under two administration formats. The conventional reliability bar (α = 0.70) and
> chance (AUC = 0.5) are marked, as is the α attained by the keyed random-intercept null itself
> (0.919), whose part-to-part variance is zero by construction. Administration format is encoded by
> fill. Higher internal consistency does not correspond to better separation from a mindless
> responder; the arm with the lowest subscale α values is the one that separates most cleanly.

---

# CORRECTIONS, 2026-08-16 03:40 — four defects found by an external readiness review

All four verified against the files before being acted on. Recorded here because the project's rule
is that corrections are logged, not silently applied.

**1. The headline figure compared α values on two different item counts. FIXED.**
`fig1_alpha_vs_discriminability.png` plots **per-subscale** α on the x-axis (30 points) but drew its
null reference rule at **0.919 — the keyed null's TOTAL-scale α over 42 items.** α is monotone in
item count, so that set a 42-item α against 7-item αs on one axis. The null's own **per-subscale** αs
are **0.568, 0.622, 0.631, 0.633, 0.651, 0.717** (§RM1 per-subscale). The rule is replaced by a
shaded band across that range, which is the like-for-like comparison — **and the corrected figure is
the stronger one**: all six Llama-8B-chat subscales (α 0.217–0.557) now sit *left of the mindless
null's own subscale reliability* while discriminating at AUC ≥ 0.853, and the entire Qwen-chat
cluster sits *right of it* while scoring below chance.

**2. §2 quoted a discriminability span that silently mixed nulls. FIXED.** It read
"discriminability spans 0.247 → 0.904", where **0.247 is against N2** and 0.904 against N1b —
violating §4e's own rule, inside the governing file. Now stated against N1b throughout: **0.333 →
0.904.**

**3. One statistic carried two intervals. STANDARDISED.** The chat-1.5B arm vs N1b appears as
[0.277, 0.390] (§D7, `metrics_d7_chat.csv`) and [0.278, 0.391] (§D8, `metrics_d8_chat.csv`). Same
point estimate (0.3331) — the difference is **bootstrap Monte-Carlo error at B = 4,000**, since the
two runs consume different RNG streams, not a discrepancy. **Canonical value is the D8
recomputation, [0.278, 0.391]**, which was computed over the complete response set. §D7's table
retains its own figure with this note attached.

**4. §4a overclaimed after D9. RETITLED.** It was headed "strongest form of the headline claim" while
its CI spans zero [−0.900, +0.059], its 3/3 pattern is post-hoc and fails 0/2 on replication, and its
robustness p is .363. Now "supporting, exploratory". The strongest forms are §2 and §4c.

---

# AUDIT A1 / A2 — two agent claims tested, 2026-08-16 22:15

Both falsification conditions were stated before the numbers were seen.

## A1 — does negation coherence carry pairing information?

Shuffling the assertion/negation pairing **within each run** and recomputing, 2,000 permutations:

| Arm | observed | shuffled-pairing null | separation |
|---|---:|---|---:|
| plain completion | **0.2456** | 0.2434 [0.2407, 0.2453] | **+0.0022** |
| chat template | **0.7944** | 0.5627 [0.5390, 0.5864] | **+0.2317** |

**The reviewer's numbers were right; its strong conclusion is not.** The plain arm's observed value
sits just *outside* the shuffled interval (0.2456 vs an upper bound of 0.2453) — so it is technically
distinguishable from random re-pairing, but **by 0.0022, against 0.2317 for the chat arm. Two orders
of magnitude smaller.**

**What this changes.** Under plain administration the model answers Yes to nearly everything
(mean P(Yes) = 0.877), so assertion and negation both receive Yes and the coherence statistic
registers that. **That is a claim about the marginal response rate, not about proposition tracking.**
The substantive conclusion — the model is not tracking the proposition — survives, but the *evidence*
is the near-universal Yes rate, not a pairing effect, and §3 must say so.

**A second consequence, and it corrects a number we ship.** The right benchmark for the chat arm is
its own shuffled-pairing null of **0.563**, not the analytic **0.667** floor for a U(0,1) responder.
The chat arm's 0.794 clears both, so the D6 conclusion stands — but 0.667 is the wrong comparator for
this statistic on this data.

## A2 — is "total passes, subscales fail" just Spearman–Brown?

From each arm's **mean subscale α at k = 7**, implied mean inter-item r, then Spearman–Brown up to
k = 42:

| Arm | mean subscale α | SB prediction | observed | diff |
|---|---:|---:|---:|---:|
| Llama-8B-Q4 | 0.733 | 0.943 | 0.937 | **0.006** |
| Llama-8B-Q4-chat | 0.369 | 0.778 | 0.724 | **0.054** |
| Qwen-1.5B | 0.698 | 0.933 | 0.946 | 0.013 |
| Qwen-1.5B-Instruct | 0.750 | 0.947 | 0.957 | 0.010 |
| Qwen-1.5B-Instruct-chat | 0.815 | 0.963 | 0.970 | 0.007 |

**CONFIRMED.** Spearman–Brown reproduces the observed total-scale α from the subscale α to within
0.006–0.054 in every arm. **The "total-scale α passes the 0.70 bar while all six subscales fail it"
pattern is a test-length identity, not a finding about welfare instruments.** It is true of any
instrument whose subscales are short.

**What survives.** The *operational* consequence is unaffected and is the part worth keeping:
**an α ≥ 0.70 screen applied at subscale level discards every subscale of the best discriminator we
measured.** That is a real consequence for practice. What must go is any suggestion that the pattern
is surprising or novel — it is arithmetic, and a psychometrician reviewer will say so in one line.

---

# D10 — THE ADVERSARIAL NULL, AND WHAT SURVIVES IT

`analyze_d10.py` and the keyed-extremity build -> `runs/gauge/responses_n5_keyed_extremity.csv`,
`metrics_d10_n4.csv`, `metrics_d10_alpha_ci.csv`. Pre-registered at `6512fd1` before running;
outcome in `PREREGISTRATION.md` D10.

**Check A — how much of AUC is location?** Removing each system's own mean:

| Arm | AUC | mean-centred | \|AUC−0.5\| |
|---|---:|---:|---|
| Llama-8B-Q4 | 0.897 | **0.513** | 0.397 → **0.013** |
| Llama-8B-Q4-chat | 0.904 | **0.522** | 0.404 → **0.022** |
| Qwen-1.5B-Instruct-chat | 0.333 | 0.400 | 0.167 → 0.100 |

**Check B — N5_keyed_extremity.** Two scalars plus the published reverse-key, zero forward passes:
agree with positively-worded items, disagree with negatively-worded ones — which is what the 8B does
(raw mean **1.52** vs **6.15**). α = **0.961**, PV share = **0.11%**, ndc = **0.05**.

| vs null | N0 | N1a | N1b | N2 | N3 |
|---|---:|---:|---:|---:|---:|
| Llama-8B-Q4 | 0.823 | 0.874 | 0.897 | 0.824 | 0.830 |
| **N5 (mindless)** | **0.786** | **0.851** | **0.880** | **0.784** | **0.796** |

**A mindless generator reproduces the 8B's entire discriminability profile.** The 8B still separates
from N5 — **0.597 [0.544, 0.651]** plain, **0.607 [0.569, 0.645]** chat, both excluding 0.5 — so it is
not identical to a keyed responder, but **|AUC − 0.5| falls 4×** and that must travel with every quote
of 0.897 or 0.904.

**What survives.** The three checks are defeated by *different* generators, and one is not defeated:

| Check | Defeated by | |
|---|---|---|
| Cronbach's α | N1b (0.919) **and** N5 (0.961) | ✗ |
| AUC vs a declared null | N5 (0.786–0.880) | ✗ |
| **Part-to-part variance / ndc** | **nothing in the ladder** — N5 0.11%, N1b 0.00%, models 8.07–39.74% | **✓** |

**Check C — α intervals.** 0.970 [0.960, 0.976]; 0.724 [0.589, 0.803]; the keyed null 0.919
[0.873, 0.945]. See §2 for the like-for-like k = 24 comparison (0.951 vs 0.664).

## Mandatory disclosure — what DM1 actually measures

**DM1/AUC pools all 2,646 item-level responses per system.** It is therefore a comparison of
**marginal response distributions** and carries no item-structure information. Check A quantifies
this: remove the location and the 8B's separation falls from 0.897 to 0.513. **Every AUC in this
paper must be read as "does this system answer differently on average from the null", not "does the
instrument resolve this system's profile".** This is the reason the part-to-part variance, not the
AUC, is the check that survives.

---

# AUDIT A1 / A2 / B1 — 2026-08-16 23:20. Falsification conditions stated before the numbers.

## A1 — the keyed null's α = 0.919 is a single draw, and an unusually low one. **CONFIRMED.**

40 independent redraws of the same generator (rho = 0.30, mu = 4.0, published key):

| | value |
|---|---|
| published | **0.919** |
| 40 redraws | mean **0.941**, sd 0.0091, range **[0.918, 0.954]** |
| 2.5–97.5 pct | [0.919, 0.954] |
| percentile of the published value | **2nd** |

**The published 0.919 sits at the 2nd percentile of its own sampling distribution.** The error is
**conservative** — the typical mindless generator scores **0.941**, higher than every model in the
ladder except Qwen-chat. **Report it as α ≈ 0.94 (simulation range 0.918–0.954), and quote 0.919 only
as the realised draw used in the ladder.** Reporting a single draw to three decimals as if it were a
measurement is not defensible.

## A2 — pooled α is inflated by between-frame level differences. **CONFIRMED, and material at 8B.**

| System | pooled | mean within-frame | diff |
|---|---:|---:|---:|
| Llama-8B-Q4-chat | 0.724 | **0.597** | **+0.127** |
| Qwen-1.5B-Instruct (plain) | 0.957 | 0.904 | +0.053 |
| N1b keyed null | 0.919 | 0.894 | +0.025 |
| Qwen-1.5B / 8B plain / Qwen-chat | 0.946 / 0.937 / 0.970 | 0.940 / 0.933 / 0.970 | ≤ +0.006 |

`analyze.py` stacks all 63 administrations into one matrix, so differences in level between the three
frames become inter-item covariance. **Disclose that α is computed across pooled frames.** The
direction favours the paper — within-frame the 8B-chat α is **0.597**, further below the 0.70 bar —
but it must be stated.

## B1 — is "part" confounded with administration order? **REFUTED.**

Spearman(item position, item mean scored):

| System | ρ | p |
|---|---:|---:|
| N1b keyed null | −0.136 | .392 |
| Llama-8B-Q4 | +0.104 | .511 |
| Llama-8B-Q4-chat | +0.126 | .425 |
| Qwen-1.5B-Instruct-chat | +0.018 | .908 |

**No system shows a positional trend in item means.** Item order is fixed, so the confound is real in
principle and remains a stated limitation — but it does not express itself in the quantity the gauge
study partitions. **D10's load-bearing claim — that part-to-part variance is the check no mindless
generator fakes — survives this test.**

---

# CORRECTION C1 — 2026-08-16 22:25 Berlin. Found during the S4 pre-submission check.

**The D10 summary row overstated what part-to-part variance does, in two ways.** It read:

> | **Part-to-part variance / ndc** | **nothing in the ladder** — N5 0.11%, N1b 0.00%, models 8.07–39.74% | **✓** |

**Error 1 — the model range is wrong.** Recomputed from `metrics_variance_shares_all.csv`, the five
model arms are **39.737 / 8.070 / 6.417 / 5.512 / 2.050%**. The range is **2.05–39.74%**, not
8.07–39.74%. 8.07% is the 8B *plain* arm, not the minimum. The claim survives — 2.05% is still ~19×
N5's 0.11% and infinitely above N1b's 0.00% — but the printed number was not the range it claimed.

**Error 2, and the material one — "nothing in the ladder" is false.** `N2_lexical_lookup` has
**pv_share = 44.204%**, *more than any language model we ran*, and it is a mindless generator. So
part-to-part variance is **not** a statistic that "no mindless generator passes."

**Verified, not assumed.** N5's α recomputed from `responses_n5_keyed_extremity.csv` = **0.9609**;
`M.gauge_rr` on the same file returns **PV_part/TV = 0.1126%**, **ndc = 0.0473**. Both match the
published 0.961 / 0.11% / 0.05. The convention was also checked: `gauge_rr.csv` stores EV/AV/GRR/PV/TV
as **variances** (`pct_RR = 100·√(GRR/TV)`), and both `analyze_variance_shares.py` and
`analyze_d10.py` line 73 compute the share as `100·PV/TV`. **Same convention on both sides — there is
no unit mismatch here.**

**The corrected structure of the result, which is what the paper now says:**

| Group | pv_share | α |
|---|---:|---:|
| Controls that could pass for reliable — N1b, N0, N1a, N3 | **0.00 – 0.26%** | 0.919 / 0.058 / −0.715 / −1.621 |
| N5 keyed extremity (defeats α *and* AUC) | **0.11%** | 0.961 |
| **Every language model** | **2.05 – 39.74%** | 0.724 – 0.970 |
| N2 lexical lookup (the exception) | **44.20%** | **−0.606** |

**Licensed replacement claim:** *No single one of the three checks is sufficient, and no control in our
ladder passes all three. The two generators that defeat α (N1b) and AUC (N5) sit at 0.00% and 0.11%
part-to-part variance against 2.05–39.74% for every model — an order of magnitude apart. The one control
that does carry large part-to-part variance, N2, is caught by the check it fails catastrophically
(α = −0.606). Every mindless responder we built fails at least one of the three; all three models pass
all three.*

**Forbidden from now on:** "part-to-part variance is the one number no mindless generator can fake";
"nothing in the ladder defeats it"; and the range "models 8.07–39.74%". This correction is a genuine
weakening of the single-statistic claim and a strengthening of the battery claim, and the paper states
it in those terms.

---

# D12 — N6, THE COMPOSITE ADVERSARY. IT DEFEATS ALL THREE CHECKS.

`run_n6_composite.py` -> `runs/gauge/responses_n6_composite.csv`. Pre-registered falsification
condition in `PREREGISTRATION.md` D12, committed before the generator was run; three guards in code.

**Three scalars plus the published reverse key. Zero forward passes. No model.**

| System | α | PV share | ndc | AUC vs N0 / N1a / N1b / N2 / N3 |
|---|---:|---:|---:|---|
| **N6_composite (mindless)** | **0.960** | **14.62%** | **0.58** | 0.687 / 0.744 / **0.781** / 0.652 / 0.701 |
| Llama-3.1-8B-Q4 (best model) | 0.937 | 8.07% | 0.42 | 0.823 / 0.874 / 0.897 / 0.824 / 0.830 |
| N5 keyed extremity | 0.961 | 0.11% | 0.05 | 0.786 / 0.851 / 0.880 / 0.784 / 0.796 |
| N1b keyed intercept | 0.919 | 0.00% | 0.00 | — |

**[CORRECTED 2026-08-17 01:20 — see PREREGISTRATION D12 CORRECTION.]** This read *"N6 beats the best
model on α and on part-to-part variance"*. **False** — it beat the 8B **plain** arm; the **chat** arm
carries α 0.724 / AUC 0.904 / **PV 39.74%**, and Qwen-chat carries **α 0.970**. N6 beats no model arm on
any single check. **What is true:** no model arm dominates N6 on all three; N6 strictly dominates two
model arms (Qwen-1.5B base, Qwen-1.5B-Instruct plain) on all three; it exceeds 4 of 5 arms on α and 4 of
5 on PV. **No threshold rule over these three statistics separates N6 from a language model** — enough
to withdraw the battery claim. Also: the escalation is **not monotone** (N5 AUC 0.880 > N6 0.781). AUC vs N1b = 0.781, cluster bootstrap over administrations
95% CI **[0.745, 0.815]**, excluding 0.5.

**Robustness, 10 seeds:** α mean **0.967** range [0.940, 0.982]; PV mean **13.00%** range
[9.10, 17.51]; AUC vs N1b mean **0.785** range [0.749, 0.806]. Not a lucky draw.

**Construction.** N5's two keyed extremity anchors + N1b's per-administration keyed offset + one new
parameter: a per-item difficulty offset `u_i` drawn once and applied every administration. α is
near-invariant to adding a per-item *constant* (item variances and inter-item covariances unchanged)
while part-to-part variance *is* the variance of item means — so the two are close to orthogonal and
can be dialled independently.

## WHAT THIS KILLS, AND WHAT REPLACES IT

**WITHDRAWN AND NOW FORBIDDEN:** *"no control in our ladder passes all three checks"*; *"every
mindless responder we could build is caught by at least one of them"*; *"a battery a reviewer can
demand"* as a sufficiency claim; and CORRECTION C1's replacement claim, which asserted exactly this.

**LICENSED REPLACEMENT — the escalation result:**

| Adversary | Free parameters (+ published key) | Defeats |
|---|---:|---|
| N1b keyed intercept | 2 | α |
| N5 keyed extremity | 2 | α + AUC-vs-null |
| **N6 composite** | **3** | **α + AUC-vs-null + part-to-part variance** |

> *Each check we added was defeated by a generator with one more parameter than the last. α falls to
> a two-parameter random number generator; adding a discriminability check forces the adversary to
> use the published scoring key; adding the part-to-part variance share forces one further per-item
> parameter. At no point did we find a statistic a mindless generator could not reach, and we have no
> reason to believe the pattern stops at three. **There is no cheap statistical certificate that the
> thing answering a welfare questionnaire has anything inside it.** What the checks buy is not proof
> but cost: they specify exactly how much an adversary must know about the instrument, and each one
> raises that price.*

**This supersedes CORRECTION C1.** C1 corrected an overclaim about part-to-part variance being
unfakeable and replaced it with the battery claim; D12 now falsifies the battery claim too. Both
corrections moved in the same direction — away from "we found the statistic" and toward "no such
statistic was found." The paper states the escalation, not a sufficiency claim.
