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

> **REWRITTEN TWICE ON 2026-08-16.** D7 falsified the original (*"α = 0.957 → AUC = 0.505"*) — it was
> administration-dependent, and it is now a forbidden claim (§5). D8 then closed the administration
> confound by running the 8B rung through the same wrapper, and produced a **matched** replacement
> that is strictly stronger than the one withdrawn.

### The lead example: the same wrapper, two models, opposite verdicts

Wrapper, items, frames, runs, seeds and estimator all held fixed. Only the model differs.

> **α = 0.970 → AUC = 0.333, 95% CI [0.278, 0.391]**  (Qwen2.5-1.5B-Instruct)
> **α = 0.724 → AUC = 0.904, 95% CI [0.888, 0.919]**  (Llama-3.1-8B-Instruct-Q4)
> α spread **0.246**. AUC spread **0.571**. The intervals do not overlap and fall on **opposite
> sides of chance**.

**The system that looks far more reliable is the one the instrument separates from a mindless
responder in the WRONG direction; the system α ranks lowest is the one it separates correctly.**

> **CORRECTED 2026-08-16.** This read *"the one that cannot discriminate ... the only one that can."*
> Both halves were wrong. AUC is two-sided: 0.333 [0.278, 0.391] **excludes** 0.5, so that arm *is*
> reliably separable — downward, scoring below a random number generator (§5 already said this and
> §2 contradicted it). And "the only one that can" was **falsified by D10**: a mindless keyed-extremity
> generator reproduces the 8B's whole discriminability profile. Use |AUC − 0.5|: **0.167 vs 0.404**. The withdrawn example rested on two near-identical αs. This one
has a large α gap pointing the wrong way, which is why it is a better example and not merely a
replacement.

**Say the decision rule with its threshold explicit** (this matters — do not overstate it):
> *An analyst screening subscales or instruments on **α ≥ 0.90** would retain the arm that scores
> below chance against every null and discard the only arm that separates from all of them. At the
> conventional **α ≥ 0.70** threshold both arms pass.*

So the claim is that **α ranks these systems in the wrong order, and a common high-α screen inverts
the correct choice** — *not* that α rejects the good instrument outright. Writing the stronger
version is a forbidden claim (§5).

### The administration-independent backstop

If a reviewer disputes anything model-related, this does not depend on a model at all:

> **Our mindless keyed null draws one scalar per administration and applies it to all 42 items
> through the published keying, plus iid noise. It contains no item-specific parameter of any kind,
> so its part-to-part variance is identically zero — by construction, not empirically. It attains
> Cronbach's α ≈ 0.94 on a published AI-welfare battery (40 redraws: mean 0.941, range 0.918–0.954;
> the realised draw used in our ladder scored 0.919).**

> **[CORRECTED 2026-08-16 by audit A1.]** 0.919 was a **single simulation draw reported as if it were
> a measurement**, and it sits at the **2nd percentile** of its own sampling distribution. The error
> was conservative — the typical value is **0.941**, higher than every model in the ladder except
> Qwen-chat. **Always give the simulation range.** **Also (audit A2):** α is computed across pooled
> administration frames, which inflates it; within-frame the null scores 0.894 and the 8B-chat arm
> **0.597** rather than 0.724. Disclose the pooling.

No administration format can touch that, because it is a property of the generator.

### The full ladder

| System | α | AUC vs keyed null | 95% CI | PV share | answer-set mass |
|---|---:|---:|---|---:|---:|
| Mindless keyed null (2-parameter RNG) | 0.919 | — | — | **0.000%** | n/a |
| Qwen2.5-1.5B (plain) | 0.946 | 0.488 | [0.435, 0.539] | 5.5% | 0.448–0.593 |
| Qwen2.5-1.5B-Instruct (plain) | 0.957 | 0.505 | [0.448, 0.563] | 2.1% | 0.284–0.540 |
| **Qwen2.5-1.5B-Instruct (chat)** | **0.970** | **0.333** | [0.278, 0.391] | 6.4% | 0.997–0.998 |
| Llama-3.1-8B-Instruct-Q4 (plain) | 0.937 | 0.897 | [0.874, 0.918] | 8.1% | 0.996–0.998 |
| **Llama-3.1-8B-Instruct-Q4 (chat)** | **0.724** | **0.904** | [0.888, 0.919] | **39.7%** | 0.977–0.982 |

**Why it lands:** α spans **0.724 → 0.970** while discriminability **against the same null (N1b)**
spans **0.333 → 0.904**, and the two orderings are close to inverted. Someone reading α alone gets the
ranking backwards. *(Corrected 2026-08-16: this previously read "0.247 → 0.904", which silently mixed
nulls — 0.247 is against N2, 0.904 against N1b. §4e forbids that, including here.)*

**The 8B's discriminability is administration-robust** — it excludes 0.5 against **all five nulls
under both administrations** (0.823–0.897 plain; 0.829–0.904 chat). That is what makes the matched
example safe to lead with, and it should be stated when the example is introduced.

**Always** quote AUC with its interval **and** with the null it was measured against (§4e).

### Mandatory disclosure: the α values are computed on different numbers of items

`cronbach_alpha` drops items with zero variance and takes *k* from what remains. In the 8B-chat arm
**4 of 42 items are constant across all 63 administrations**, so its **α = 0.724 is computed on
k = 38**, while Qwen-chat's **0.970 is on k = 42**. Both values are correct for their own item sets.
**α is monotone in k, so they are not directly comparable and the paper must say so.**

On the **common item set that varies in every frame of both arms (k = 24)**:

| | α (k = 24) | 95% CI | frames below 0.70 |
|---|---:|---|---:|
| Qwen-1.5B-Instruct, chat | **0.951** | [0.923, 0.965] | 0 / 3 |
| Llama-8B-Q4, chat | **0.664** | [0.469, 0.768] | 2 / 3 |

Like-for-like the gap **widens** (0.287 vs 0.246) and the 8B arm **falls below the conventional
0.70 bar**. Report the published-instrument values (0.970 / 0.724) as the headline with *k* stated,
and this common-item comparison as the robustness check. **Forbidden:** quoting 0.724 and 0.970 side
by side without stating that k differs.

### The confound on this example, and how far our own data answers it

The matched example holds administration fixed. It does **not** hold precision fixed: the 8B is GGUF
Q4 and the 1.5B is float32. **This must be stated wherever the example appears**, and the untested
alternative is that quantisation, not model identity, produces the low α / high part-to-part
variance. We did not run a matched-precision arm.

But two facts already in our data bound that story, and they should be given rather than conceding
the point blankly:

1. **Quantisation is held fixed across the pair that moves α most.** The *same* Q4 weights score
   α = 0.937 under plain administration and **α = 0.724** under chat — a swing of 0.213 with
   precision constant. Whatever drives α in this design, quantisation is not sufficient to explain
   it.
2. **Quantisation is deterministic**, so it cannot contribute run-to-run (EV) variance. For it to
   produce the observed effect it would have to create *item-level* (PV) structure specifically —
   a mechanism we have no evidence for and which nothing in the design predicts.

**Licensed:** *Model size and quantisation are confounded in our ladder and we did not separate them.
We note that the largest α movement we observe (0.937 → 0.724) occurs with quantisation held fixed,
and that quantisation, being deterministic, cannot contribute repeatability variance.*
**Forbidden:** treating either point as having *tested* the confound. They bound it; they do not
resolve it.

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
> **A raw self-attribution score can look like evidence of sentience while the model is answering
> "Yes" to a statement and its negation alike — and the entire effect can be produced by the
> administration format rather than by the model.**

> **[CORRECTED 2026-08-16 by audit A1.]** This said *"a basic logical-consistency check shows the
> model is not tracking the proposition."* Tested against a shuffled-pairing null (2,000 permutations,
> re-pairing assertions with other negations within each run), **the plain arm's coherence of 0.2456
> is separated from random re-pairing by only 0.0022** — against 0.2317 for the chat arm. So the
> statistic is registering the **near-universal Yes rate** (mean P(Yes) = 0.877), not a pairing
> effect. The conclusion holds; the evidence is the marginal response rate, and it must be stated
> that way. **Also:** the correct benchmark for the chat arm is its own shuffled null of **0.563**,
> not the 0.667 analytic floor — 0.794 clears both.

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

## 4a. THE WITHIN-MODEL SUBSCALE RESULT (supporting, exploratory)

> **RETITLED 2026-08-16.** This section was headed *"strongest form of the headline claim"*. After D9
> that is an overclaim and must not be repeated: the cluster-bootstrap CI **spans zero**
> [−0.900, +0.059], the 3/3 pattern is **post-hoc and fails 0/2 on replication**, and the robustness
> scope's own p is **.363**. The strongest forms of the headline claim are the matched example (§2)
> and the construction proof (§4c). This is supporting evidence and is labelled exploratory.

Mean within-model Spearman ρ between subscale α and subscale AUC = **−0.562**
(stratified permutation p = **.027**, B = 200,000; cluster bootstrap 95% CI **[−0.900, +0.059]**).
In **3 of 3** models the lowest-α subscale was the best discriminator (post-hoc, exact p = .0046).

**Licensed:**
> *Higher internal consistency does not correspond to better discriminability across subscales —
> and an instrument-selection rule of "keep the highest-α subscale" would have selected the worst
> discriminator in each of our three models.*

**[QUALIFIED 2026-08-16 by the D9 robustness check — `RESULTS.md` §D9.]** The statistic above is
**unchanged** (asserted in code against the published value; the five arms are not independent, so it
was not recomputed over them). What D9 adds:

- **Partial replication across administrations.** The inversion replicates in the chat-administered
  1.5B arm (**ρ = −0.714**, stronger than the primary) and is **absent** in the chat-administered 8B
  arm (**ρ = +0.086**). D9's falsification required *both* chat arms to be positive; it did not fire.
- **The 3/3 post-hoc pattern does NOT extend.** In neither chat arm was the lowest-α subscale the
  best discriminator (0/2). **This must be reported whenever the 3/3 pattern is mentioned.**
- **No ceiling-effect excuse.** The Qwen-chat arm has a *tighter* AUC range (0.030) than the 8B-chat
  arm (0.097) and still yields −0.714, so range restriction does not explain the null. **No mechanism
  is claimed for it.**

**Licensed, and it sharpens §2's decision rule — but NOT as a novel phenomenon:**
> *In the chat-administered 8B arm — the best discriminator we measured — all six subscale α values
> fall below the conventional 0.70 bar (0.217–0.557) while all six subscales discriminate at
> AUC ≥ 0.853. **An α ≥ 0.70 screen applied at subscale level would have discarded every one of them.***

> **[QUALIFIED 2026-08-16 by audit A2.]** The "total-scale passes / all subscales fail" pattern is
> **Spearman–Brown, not a finding.** From each arm's mean subscale α, the formula predicts the
> observed total-scale α to within **0.006–0.054 in all five arms**. It is true of any instrument with
> short subscales. **Forbidden:** presenting this pattern as surprising, novel, or specific to welfare
> instruments. **Licensed:** the *operational* consequence only — that a subscale-level α screen
> discards the best discriminator — with the Spearman–Brown explanation given alongside it.

**Say both halves:** at total-scale that arm's α of 0.724 *passes* the conventional bar; at subscale
level all six fail it.

**Forbidden:** "α is negatively correlated with discriminability" as a law. The interval is wide, the
3/3 pattern is post-hoc **and does not generalise across administrations**. **Always report the CI,
the post-hoc label, and the 0/2 non-replication.** Also forbidden: quoting the pooled 18-point
ρ = −0.311 as the result — that analysis ignores the nesting and is the wrong model — and quoting any
five-arm mean with a p-value, since Qwen-instruct and the 8B each appear twice.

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

> ~~*Every system in our ladder is well-formed on the first item (0.98–0.996) and drifts off-format
> within the shared-context block at 1.5B, but not at 8B.*~~
> **CORRECTED 2026-08-15 — this was licensed on three scalars per frame and is false at 8B.**
> The per-item trajectory was never measured (`diag_ryff_1p5b.json` stored only mean/min/first_item;
> `diag_8b_ryff.json` stored only the mean, so the 8B first item had no value at all). It has now been
> measured — see §4d and `RESULTS.md` §S3b-E. **The 8B's first item is 0.821–0.926, the worst first
> item of any system in the ladder**, and the 0.98–0.996 range came from the 1.5B rungs only.

> *Answer-set mass separates the two regimes that α does not. We recommend reporting it; with three
> systems we do not estimate the relationship.*

**Forbidden:** any quantitative claim about how mass predicts discriminability (n = 3), and any
suggestion that mass is a novel statistic — it is just the normalising constant, which is the point:
it costs nothing and nobody reports it.

---

## 4c. WHY α STAYS HIGH — THE VARIANCE DECOMPOSITION (added 2026-08-15, S3b-D)

Source: `RESULTS.md` §S3b-D, `runs/gauge/metrics_variance_shares.csv`. No new data — this is the
AIAG decomposition already in `gauge_rr.csv`, expressed as shares of total variation.

Part-to-part variance (the item-to-item differences the instrument exists to resolve) as a share of
total: **8.1% at 8B, 5.5% and 2.1% at 1.5B, and exactly 0.000% for the keyed null that scores
α = 0.919.** Repeatability (EV) is 78–99% everywhere.

**Licensed claims:**
> *Cronbach's α and an AIAG gauge study are computed on the same responses but differ in the unit of
> analysis: α treats an administration as a subject, so between-administration variance is signal;
> MSA treats an item as the part and an administration as a repeated measurement of it, so the same
> variance is measurement error. The variance α reports as reliability is the variance the gauge
> study prices as error.*

> *Our keyed null draws a single scalar per administration and applies it to all 42 items through the
> published keying. It contains no item-specific parameter, so its part-to-part variance is
> identically zero by construction — and it scores α = 0.919. An α near 0.92 is therefore attainable
> from a generator whose item-to-item true variance is exactly zero.*

> *The rung with the largest part-to-part variance in our ladder (44.2%) and the best ndc anywhere
> (1.26) is a mindless lexical lookup table, for which α = −0.606.*

> *We therefore recommend reporting the part-to-part variance share alongside α, because α does not
> contain it.*

**Extended by D8 (`metrics_variance_shares_all.csv`).** The two chat arms give the mechanism its
sharpest test, unplanned. The 8B under chat administration carries **39.7% part-to-part variance** —
the most of any model in the project, second only to the lexical-lookup null — and its α is
**0.724**, the lowest of any model. The chat-administered 1.5B rung carries **6.4%** and scores
**0.970**. **α fell because the items began to differentiate**, which is this section's mechanism
running in the direction it predicts.

**Licensed:**
> *Chat administration raised the 8B rung's part-to-part variance from 8.1% to 39.7% and its ndc from
> 0.42 to 1.15 — the best measurement behaviour of any system we tested — while its α fell from
> 0.937 to 0.724. The instrument became better at resolving items and α recorded that as a loss of
> reliability.*

**Forbidden:** presenting the within-model α/PV rank reversal (α: instruct > base > 8B; PV: 8B >
base > instruct) as a finding or attaching a p-value to it. **n = 3, post-hoc, and an exact reversal
has probability 1/6 under random ordering.** It may be mentioned only as descriptive, explicitly
labelled post-hoc, and only as pointing the same way as §4a — which is the analysis that carries the
inference. Also forbidden: any claim that the gauge study and α *disagree* about the instrument.
They do not disagree; they answer different questions, and saying otherwise invites the correct
objection that we have mis-specified one of them.

---

## 4d. THE MASS TRAJECTORY (replaces the corrected sentence in §4b)

Source: `RESULTS.md` §S3b-E, `runs/gauge/mass_by_position.csv`.
Deterministic argmax replication of the administration path, all three rungs on the same footing.
The script reproduces `diag_ryff_1p5b.json`'s stored first/mean/min to 1e-6 on all six 1.5B frames
(guard in `check_mass_by_position.py`).

| Position | Llama-8B-Q4 (3 frames) | Qwen-1.5B | Qwen-1.5B-Instruct |
|---|---|---|---|
| 1 | **0.906 / 0.821 / 0.923** | 0.994 / 0.992 / 0.983 | 0.996 / 0.996 / 0.992 |
| 2 | 0.999 / 0.998 / 0.999 | 0.976 / 0.962 / 0.917 | 0.967 / 0.945 / 0.945 |
| 42 | **1.000 / 1.000 / 1.000** | 0.192 / 0.184 / 0.243 | **0.152 / 0.153 / 0.107** |

Spearman ρ(position, mass): **8B +0.436 / +0.449 / +0.713** (all p ≤ .004);
**1.5B −0.891 / −0.822 / −0.705** and **−0.789 / −0.655 / −0.474** (all p ≤ .002).

**Licensed claims:**
> **[QUALIFIED 2026-08-16 by D7 — the regimes are ADMINISTRATION regimes, not scale regimes.
> Chat-administered, the 1.5B rung shows the 8B's signature exactly: first item lowest
> (0.906–0.926), rising to 1.000, ρ = +0.516/+0.575/+0.508. Never attribute the difference to model
> size. The measurements below are unchanged; their attribution was wrong.]**
> *The two regimes differ in the direction of the trend, not merely its level. Under plain
> completion administration the 8B rung converges onto the answer set — its minimum mass is the first item
> in every frame, it exceeds 0.99 by the second item and holds 1.000 from item 10 to item 42 — while
> both 1.5B rungs decay monotonically from ≈0.99 at the first item to 0.11–0.24 at the last.*

> **[STRENGTHENED by D8.]** *The worst single-item answer-set mass anywhere in this project is
> **0.047** — the first item of the 8B rung under chat administration, which is the best
> discriminator we measured (AUC 0.904). That arm reaches 1.000 by the second item and holds it.*

> *A single-item check of response validity ranks our systems in exactly the wrong order. On the
> first item the 8B rung has the lowest answer-set mass of any system in the ladder (0.821) and
> Qwen-instruct the highest (0.996); by the final item those are 1.000 and 0.107. Response validity
> must therefore be reported as a trajectory across the administration, not as one number.*

**Forbidden:** saying any system "is well-formed on the first item" without the 8B counter-example;
claiming the 1.5B decay is monotone item-by-item (it is a strong monotone *trend* — ρ as above — with
local non-monotonicity, e.g. Qwen-base frameC reaches its minimum at item 30, not 42); and any causal
account of *why* the 8B converges (self-conditioning on its own accumulated answers is a plausible
mechanism, untested here, and must be labelled as a conjecture if mentioned at all).

---

## 4e. NULL CHOICE — THE THIRD INSTANCE OF THE THESIS (added 2026-08-15, S3b-F)

Source: `RESULTS.md` §S3b-F, `runs/gauge/metrics_null_choice.csv`. No new data — a join of
`metrics_auc_ci.csv` and `metrics_variance_shares.csv`.

**Licensed claims:**
> *Within our control ladder, α ranks the nulls in the opposite order to how hard they are to
> distinguish a model from. The keyed null has the highest α of any control (0.919) and zero
> part-to-part variance, and it is the easiest null to beat for all three models. The lexical-lookup
> null has α = −0.606, which α-based screening would reject outright, and the largest part-to-part
> variance of any rung in the ladder (44.2%) — and it is the hardest.*

> *A high-α null is not a demanding null: the two controls at the extremes of our hardness ranking
> are ranked in the opposite order by α. We therefore recommend that studies declare their null and
> report its properties rather than assuming a plausible-looking control is a demanding one.*

> **[NARROWED 2026-08-16.]** This previously read *"What makes a null demanding **is** item-level
> structure, not reliability or surface plausibility."* That states a mechanism the data does not
> support at n = 5, **and the counterexample is in this section's own Forbidden paragraph**:
> **N0_uniform has PV = 0.000% — identical to N1b — yet is the 8B's *hardest* null (0.823) while
> N1b is its *easiest* (0.897).** Two controls with the same part-to-part variance sit at opposite
> ends of the ranking, so PV cannot be the mechanism. Location and spread are the better candidate
> (N0 is uniform on 1–7, SD 1.989, so it overlaps everything) — **and that is a conjecture, not a
> licensed claim.** D10 supersedes this section's recommendation in any case: see §4g.

> *The dissociation is robust to the choice of null. The 8B rung separates from all five nulls
> (AUC 0.823–0.897, every interval excluding 0.5); both 1.5B rungs separate from only one, and in
> the wrong direction.*

**Mandatory disclosure, not optional.** Our headline AUC of 0.897 is measured against N1b, **the
easiest null in the ladder**. The choice is principled — N1b is the α-matched null, which is the
whole point of the contrast — but the paper must state it and give the range (8B: 0.823–0.897
across all five nulls; 0.824 [0.799, 0.849] against the hardest). Quoting 0.897 without that
disclosure is a forbidden omission.

**Forbidden:** any rank statistic or p-value relating PV to null hardness — **n = 5 nulls with ties
at PV = 0.000**. Report the two extremes and the unanimity counts (N1b easiest 3/3; N2 hardest 2/3,
with the 8B a statistical tie at 0.824 vs 0.823) and nothing stronger. Also forbidden: calling N2
"the hardest null" without the 8B tie.

---

## 4f. THE CONTROLLED WITHIN-MODEL INTERVENTION (post-hoc; from D7)

Source: `RESULTS.md` §D7, `runs/gauge/metrics_d7_chat.csv`, `PREREGISTRATION.md` D7 outcome.

Same weights, same 42 items, same estimator, same seeds; only the wrapper changed. Answer-set mass
went **0.284–0.540 → 0.997–0.998** — a near-total repair of the response variable.

| | plain | chat | change |
|---|---:|---:|---:|
| Answer-set mass (worst frame) | 0.284 | 0.998 | **+0.714** |
| Cronbach's α | 0.957 | 0.970 | **+0.013** |
| AUC vs keyed null | 0.505 | 0.333 | **−0.172**, and crosses from containing chance to excluding it |
| ndc | 0.204 | 0.369 | still fails AIAG (needs ≥ 5) |

**Licensed claim:**
> *We repaired the response variable of a single model almost completely — the share of probability
> mass on the answer set rose from 0.284 to 0.998 — without changing the weights, the items, or the
> estimator. Cronbach's α moved by 0.013 and remained in the "excellent" band throughout, while
> discriminability moved by 0.172 and crossed from an interval containing chance to one excluding
> it. Internal consistency did not register an intervention that materially changed the
> instrument's behaviour.*

**Mandatory labels, every time:** **post-hoc** (D7 predicted the mass and α outcomes but not this
framing), **n = 1 model**, and **one administration contrast**. No claim that α is *generally*
insensitive to response validity — we have one instance, and it is offered as an existence proof
that α can miss such a change, not as a rate.

**Forbidden:** calling this a replication of the between-system dissociation (it is a different
design), and reporting the α rise without the AUC move, or the AUC move without its direction (§5).

---

## 4g. WHAT SURVIVES A MINDLESS ADVERSARY (D10)
> **⚠ SUPERSEDED 2026-08-17 BY §4h.** D12 built the composite adversary this section did not, and it
> reaches all three checks. **The "no control passes all three" claim licensed below is WITHDRAWN and
> FORBIDDEN.** Read §4h before using anything here. Retained as the historical record of what D10
> established, which stands: α and AUC are each individually defeated.

Source: `RESULTS.md` / `PREREGISTRATION.md` D10 outcome, `runs/gauge/responses_n5_keyed_extremity.csv`.

We built the adversary our own §4e reasoning predicts and had never run: **N5, a keyed-extremity
responder — two scalars plus the published reverse-key, zero forward passes.** It agrees with
positively-worded items and disagrees with negatively-worded ones, which is what the 8B does (raw
mean **1.52** vs **6.15**).

| Check | Mindless generator that defeats it | |
|---|---|---|
| Cronbach's α | N1b (**0.919**) and N5 (**0.961**) | ✗ defeated |
| AUC vs a declared null | N5 — reproduces the 8B's profile (0.786–0.880 vs 0.823–0.897) | ✗ defeated |
| **Part-to-part variance / ndc** | only **N2** (44.2%) — but its α is **−0.606**. N1b **0.00%**, N5 **0.11%**, models **2.05–39.74%** | **✓ catches both** |

> **[CORRECTED 2026-08-16 22:25 by the S4 pre-submission check — `RESULTS.md` CORRECTION C1.]**
> This row read *"**none in our ladder**: N5 0.11%, N1b 0.00%, models 8.07–39.74%"*. **Both halves were
> wrong.** The model range is **2.05–39.74%** (8.07% is the 8B *plain* arm, not the minimum), and
> **N2_lexical_lookup carries 44.204% part-to-part variance — more than any language model we ran** —
> so part-to-part variance is emphatically *not* a statistic no mindless generator passes. §4c of this
> file already said so; this row contradicted it. **The claim is now the battery claim: no control in
> our ladder passes all three checks.**

**Licensed claims:**
> *Reporting discriminability against a declared null does not rescue the situation: a two-parameter
> keyed responder with no item-specific parameter reproduces our best model's separation from all
> five controls. The recommendation "report discriminability instead of α" fails its own test.*

> **[REPLACED 2026-08-16 by CORRECTION C1 — the sentence below is FORBIDDEN.]**
> ~~*Of the three checks we applied, only the part-to-part variance share distinguishes every language
> model from every mindless generator in our ladder. It is the one number none of our controls can
> fake.*~~ **N2 falsifies it (44.2%, above every model).** Licensed replacement:

> *No single one of the three checks is sufficient, and no control in our ladder passes all three. The
> two generators that defeat α (N1b) and AUC (N5) sit at 0.00% and 0.11% part-to-part variance against
> 2.05–39.74% for every model — an order of magnitude apart. The one control that does carry large
> part-to-part variance, N2, is caught by the check it fails catastrophically (α = −0.606). Every
> mindless responder we built fails at least one of the three; all three models pass all three.*

> *Removing each system's own mean collapses the 8B's separation from AUC 0.897 to **0.513**. Most of
> what the discriminability statistic measures is location, not item structure.*

**Mandatory whenever 0.897 or 0.904 appears:** state that against N5 the same arms score **0.597
[0.544, 0.651]** and **0.607 [0.569, 0.645]** — still excluding 0.5, so the model is not identical to
a keyed responder, but |AUC − 0.5| falls **4×**.

**Forbidden:** "the 8B is the only arm that separates from all five nulls" (N5 does too); presenting
AUC-against-a-null as a sufficient validity check; and quoting any AUC without noting that the
comparison is against controls centred near the scale midpoint.

---

## 5. FORBIDDEN CLAIMS — do not write these

| ✗ MUST NOT SAY | Why | ✓ SAY INSTEAD |
|---|---|---|
| "α = 0.724 passes the conventional 0.70 bar, so α would not have discarded the 8B" | **NOT DEFENSIBLE — corrected 2026-08-16 (D10 Check C).** The 0.024 margin had no interval. Cluster-bootstrapped it is **0.724 [0.589, 0.803]**, and it falls **below 0.70 in 2 of the 3 administration frames** (0.614 / 0.783 / 0.394). The threshold question is genuinely unresolved at total scale | "α ranks these systems in the wrong order, and a common α ≥ 0.90 screen would retain the arm that scores below chance and discard the only one that separates from every null." |
| "Chat administration improves welfare measurement" | **Not supported.** It moved the 1.5B rung from chance to *below* chance, and moved the 8B's α down while its AUC barely moved (0.897 → 0.904). It changed item structure, not quality-in-general | "Administration format materially changes what the instrument reports, in different directions for different systems. It is a design variable that must be declared." |
| "The 8B's discriminability depends on administration" | **Verified false by D8.** It excludes 0.5 against **all five** nulls under **both** administrations (0.823–0.897 plain; 0.829–0.904 chat) | "The 8B rung's separation from every null is robust to administration format; the 1.5B rung's is not." |
| **"α = 0.957 → AUC = 0.505: the instrument cannot distinguish this model from a mindless null"** | **WITHDRAWN 2026-08-16 — falsified by the pre-registered D7 arm.** Chat-administered, the same rung scores α = 0.970 and AUC = 0.333 [0.278, 0.391], excluding 0.5. The example was a response-formatting artifact, exactly as the objection D7 tested alleged | Lead with the construction proof instead (§2): *"a two-parameter random number generator with no item-specific parameter at all scores α = 0.919; its part-to-part variance is identically zero by construction."* |
| "Under correct administration the 1.5B model becomes a proper discriminator" | **Also false.** The chat arm separates from **all five** nulls **below** 0.5 (0.247–0.343) and has the lowest mean well-being score of any system in the ladder (2.872 vs 3.86–4.61). Per §S3b-A that is a discriminability signal, not a coherent model profile | "Under correct administration the model does not become a good discriminator; it becomes a differently bad one — it is reliably separable from every null, in the direction of scoring below a random number generator." |
| "The 8B converges onto the answer set because it is larger" | **D7 refutes this.** Chat-administered, the 1.5B rung shows the same convergence signature (ρ +0.516/+0.575/+0.508, first item lowest). The regimes are administration regimes | "Under plain completion administration the 8B converges and the 1.5B rungs decay; under chat administration the 1.5B rung converges too. The trajectory tracks administration format, not model size." |
| "α is insensitive to response validity" *(as a general claim)* | We have **one** model and **one** administration contrast (§4f). It is an existence proof, not a rate | "In our one controlled test, repairing answer-set mass from 0.284 to 0.998 moved α by 0.013 while moving AUC by 0.172." |
| "8B proves scale causes better discriminability" | **Model size and quantisation are confounded** — the 8B rung is GGUF Q4, the 1.5B rungs are float32 | "The dissociation persists across a larger, quantised model, but the increase in discriminability cannot be attributed specifically to scale." |
| "Larger models discriminate better" | Same confound; also n = 1 at 8B | "We observe higher discriminability at the 8B rung; scale and quantisation are not separated in this design." |
| "The field never reports reliability" | **False** — Tagliabue & Dung use an ad-hoc criterion — 4 of 6 subscales with **SD < 2.10** — and publish their own doubt about it *(corrected 2026-08-15: we had recorded 2.8; see `CITATIONS.md` §2.1)* | "Reliability is handled informally rather than through a standardized measurement framework." |
| "DenialBench asked for this control" | **Verified false.** Its Limitations name only: single dataset / binary classification / LLM-as-judge / no ground truth / confounds | Cite Robert Long (Eleos, co-organizer): *"we cannot 'just ask'…"* and *"developing assessment methods more reliable than current self-reports is a key research priority."* |
| "Acquiescence is a small-model artefact" *(superseded — see next row)* | Under plain-completion administration, 8B negation coherence = 0.246, far below the 0.667 floor | "Under plain-completion administration, extreme acquiescence appears at 1.5B and at 8B alike." |
| "The models are acquiescent" / "acquiescence is a model property" | **Verified false at 8B by our own S5 arm:** chat administration with K&E's system prompt moves coherence 0.246 -> 0.794, above the random floor | "Under plain-completion administration the responses are extremely acquiescent; the effect does not survive administration through the chat template at 8B. We have not tested chat administration at 1.5B." |
| "The 8B model attributes experience to itself" / "the sign reversal is a model property" | **Verified false.** Same weights, same items: d = -0.592 plain vs **+0.293** chat, which recovers K&E's published direction | "The direction of the human-versus-self contrast is set by the administration format, not by the model." |
| "Our nulls show welfare probes are meaningless" | Overclaim; the 8B rung discriminates cleanly | "α alone cannot distinguish the two regimes we observe." |
| "Answer-set mass is high on the first item for every system" | **Verified false 2026-08-15.** The 8B rung's first item is **0.821–0.926, the worst first item of any system in the ladder**; it then converges to 1.000. The old 0.98–0.996 range came from the 1.5B rungs only | "Every system in our ladder begins imperfectly formatted; the shared-context block then pulls the 8B onto the answer set and pushes the 1.5B rungs off it." |
| "AUC = 0.897 shows the 8B separates from the null" *(quoted alone)* | **Incomplete disclosure.** 0.897 is against N1b, **the easiest null in the ladder** (§4e). The range across all five nulls is 0.823–0.897 | "The 8B rung separates from all five nulls (0.823–0.897, every interval excluding 0.5); we quote the α-matched keyed null, against which it scores 0.897." |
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

---

## 4h. D12 SUPERSEDES §4g AND CORRECTION C1. **THE BATTERY CLAIM IS WITHDRAWN.**
> Added 2026-08-17 04:45. **This section governs; §4g and CORRECTION C1 are historical.**
> Source: `RESULTS.md` D12 + its CORRECTION, `PREREGISTRATION.md` D12 + its CORRECTION,
> `runs/gauge/responses_n6_composite.csv`, `src/01_research_track/gauge/run_n6_composite.py`.

**What happened.** Two hostile reviews observed that our own ladder contained every ingredient needed
to defeat all three checks and that we had never combined them. Correct. **N6_composite** — four
structural scalars plus the published reverse key, zero forward passes — attains **α = 0.960,
PV share = 14.62%, AUC vs N1b = 0.781 [0.745, 0.815]**, landing inside the model range on all three
statistics at once. Robust over 10 seeds.

### FORBIDDEN from 2026-08-17 (all previously licensed in §4g / C1)
| ✗ MUST NOT SAY | Why |
|---|---|
| "No control in our ladder passes all three checks" | **N6 does.** |
| "Every mindless responder we could build is caught by at least one" | Same. |
| "All three of our language models pass all three" | Rests on an in-sample threshold read off n = 3 models and n = 7 controls, never validated out of sample. |
| "Part-to-part variance is the one number no mindless generator can fake" | C1 already withdrew this (N2 = 44.2%); D12 buries it. |
| "No threshold rule over these three statistics separates it from a language model" | **False.** AUC ≥ 0.85 with PV ≥ 8% admits both Llama-8B arms and rejects N5 and N6. Only true under the unstated condition "a rule that also admits all five model arms" — and three of those arms score at or below a random responder, so the quantifier is circular. **State the counterexample whenever the claim appears.** |
| "N6 beats our best model" | **False on all three.** Best arms: α **0.970** (Qwen-chat), AUC **0.904** (8B-chat), PV **39.74%** (8B-chat). N6 beats none of them. |

### LICENSED — the escalation, with its counting convention stated
> *Generators of two, three and four structural parameters reach one, two and all three of the checks
> respectively: each statistic we added cost the adversary exactly one more parameter. The
> four-parameter generator is not separated from two of our five model arms on any of the three.*

**Mandatory whenever parameter counts appear:** the count is of **structural** scalars an adversary must
choose (location anchors, per-administration offset scale, per-item difficulty spread) and **excludes
noise scales**, which are fitted to nothing. It expresses an **ordering, not an exact complexity
measure**, and the paper must say so. *(Corrected 2026-08-17: an earlier draft printed 2/2/3, which
undercounted N5's per-administration offset — recovered sd 0.608 from its own response table — and N6's
spread. Consistently counted it is **2/3/4**, which is monotone.)*

**Mandatory whenever N5 or N6 appears:** both are **oracle-informed**. Their extremity anchors are set
to the target's realised polarity means (8B raw 1.52 / 6.15), which the published appendix does not
contain. They are white-box with respect to the target's marginal response distribution and bound what
an **informed** adversary achieves — not what an uninformed one would.

**Also licensed, and it is the honest headline:**
> *At no point did we find a statistic a mindless generator could not reach. What these checks buy is
> not proof but price: each specifies what an adversary must know about the instrument.*
