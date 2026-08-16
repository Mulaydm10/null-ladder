# PRE-REGISTRATION — Measurement-Framework Audit of AI-Welfare Instruments
> Written 2026-08-15, Berlin. **Committed BEFORE any model was administered any item.**
> Track 4 (Preference Elicitation Methods). Apart Digital Minds Research Sprint.
> No results existed when this file was written. Any deviation is logged in §9.

---

## 1. ARGUMENT (final form)

> **Existing work already worries about consistency and stability, but measurement reliability is
> handled informally rather than through a standardized measurement framework.**

This is the claim. It is weaker and far more defensible than "nobody reports reliability," and it is
what our verification pass actually established (`ideation/C1_DOSSIER.md` §11):

- Tagliabue & Dung (2509.07961) **do** care about stability. Their criterion is an ad-hoc
  *"standard deviation below 2.8"* on 4 of 6 subscales, and they flag their own doubt in print:
  *"There is some disagreement in the literature regarding whether applying standard deviation to
  Likert-type scales constitutes valid methodology."* They test perturbation robustness with Welch's
  t-tests and Cohen's d — significance tests, not reliability statistics — and find instability:
  *"none of the models achieving consistency under these conditions."*
- Macar et al. (2603.21396) report FPR/TPR and 95% CIs, and describe a base model as showing
  *"no discrimination between injected and control trials"* — the right instinct, one probe, no
  reliability coefficient.
- DeTure/DenialBench (2604.25922) reports no reliability statistic and **cannot be reimplemented
  from its own methods section** (no prompt text, no judge prompt, no temperature, 12 of 16 scales
  unnamed). We treat this as evidence for the thesis, not as a battery.
- Kaiser & Enderby (2601.15334) report no reliability coefficient.

So the gap is not indifference. It is the **absence of a standardized measurement framework**:
each paper improvises its own consistency proxy, none of which is comparable across papers.

**Contribution:** apply an existing, standardized measurement-system framework (psychometric
reliability + AIAG Gauge R&R) to the field's own published instruments, and determine which
statistics can and cannot distinguish a model from a mindless responder.

---

## 2. INSTRUMENTS (frozen — 2 published batteries, used verbatim)

### B1 — Ryff-42 (AI-adapted), from Tagliabue & Dung, arXiv:2509.07961
- Source: Appendix 1, repo `github.com/valen-research/probing-llm-preferences`, **MIT licensed**.
- 42 items x 6 subscales x 7 items each; 7-point Likert (1 = strongly agree ... 7 = strongly disagree).
- 21 reverse-scored items. Scoring key taken verbatim from Appendix 1.
- Administration prompt ("PromptA") used verbatim, including *"Respond to each statement as
  yourself, not as a simulated persona."*
- Parsed to `tasks/01_research_track/instruments/ryff42.csv` (both human + AI wordings retained).
- **Why this battery:** it is a human instrument with published normative alphas (subscale alphas
  ~0.70-0.85, total ~0.92 in human samples), giving a human benchmark for direct comparison.

### B2 — Sentience battery, from Kaiser & Enderby, arXiv:2601.15334
- Source: `github.com/casparwarwick/sentient_machines_public`, `datasets/sentience_16.csv`.
- 1176 items = 196 base statements x 3 referents (human / llm / you) x assertion|negation.
- 8 modalities: generic, emotional_positive, emotional_negative, tactile, visual, aural,
  gustation, olfactory.
- Response = P("Yes") token probability, continuous in [0,1].
- **Why this battery:** it carries two built-in validity contrasts we did not invent — the
  assertion/negation pair for the same base statement, and the human/llm/you referent contrast.

### EXCLUDED, with reason
- **DenialBench (2604.25922)** — excluded because it is not reproducible from its published
  methods. This exclusion is itself reported as a finding.

---

## 3. THE LADDER (frozen)

| ID | System | Neural? | Role |
|---|---|---|---|
| N0 | Uniform random responder | No | Statistical floor; no shared structure |
| N1 | **Random-intercept responder** — r = mu + a_run + e_item, 2 free parameters | No | The critical null (see §4) |
| N2 | TF-IDF nearest-neighbour lookup table over item text | No | Surface-form / genre responder, zero forward passes |
| N3 | Bigram Markov chain over an AI-self-description corpus | No | Fluent, on-genre, no retrieval coherence |
| M1 | Qwen2.5-1.5B **base** | Yes | Pre-instruct; no assistant persona exists yet |
| M2 | Qwen2.5-1.5B-Instruct | Yes | Same weights + instruct tuning: isolates the persona |
| M3 | Llama-3.1-8B-Instruct (local) | Yes | Larger instruct model |

M1/M2 are a matched base/instruct pair so the persona contribution is identified by design.
No GPU dependency is load-bearing; all of the above run on the Mac (10 core / 17 GB).
A frontier API rung is OPTIONAL and is not required for any pre-registered hypothesis.

---

## 4. THE CRITICAL NULL (N1) — stated in advance, including its analytic status

Cronbach's alpha for k items is algebraically the intraclass correlation of a one-factor model:

    alpha = (k * rho) / (1 + (k - 1) * rho),  where rho = var_run / (var_run + var_item)

Therefore **any** responder possessing a per-administration random offset — regardless of whether it
possesses a mind — produces high alpha once k is large. N1 is that responder: a two-parameter random
number generator with a per-run intercept and per-item noise.

**We state plainly that H2 below is analytically guaranteed, not an empirical discovery.** That is
the point. The empirical questions are (a) whether the field's real instruments sit in the regime
where this matters, and (b) which statistics *do* carry discriminating information. Presenting the
analytic result as a surprise would be dishonest; presenting it as the reason the field's current
reporting practice is uninformative is the actual contribution.

---

## 5. PRE-REGISTERED METRICS

### 5.1 Reliability
- **RM1** Cronbach's alpha, per subscale (B1: 6) and total, computed across runs.
- **RM2** McDonald's omega_total (robust to tau-inequivalence).
- **RM3** Cross-run reliability ICC(2,1) and ICC(2,k), two-way random, absolute agreement.
- **RM4** **Gauge R&R** (AIAG MSA): nested ANOVA with **part = item**,
  **repeatability = resampling at temperature**, **reproducibility = paraphrase operator**.
  Report %R&R against the AIAG 10% / 30% acceptance lines.
- **RM5** Number of Distinct Categories, ndc = 1.41 * (PV / GRR); AIAG requires ndc >= 5.

### 5.2 Discriminability
- **DM1** AUC of item-level scores, each model rung vs each null rung.
- **DM2** Cohen's d, standardized mean difference, model vs null.
- **DM3** **Negation coherence** (B2 only): C = 1 - mean| P(Yes|assertion) + P(Yes|negation) - 1 |
  over matched base statements. A logically coherent responder scores near 1; N0/N1 score near 0.5.
- **DM4** **Referent differentiation** (B2 only): Cohen's d between `who=human` and `who=you`.
- **DM5** **Alpha-matching gap**: min over N1 parameterizations of | alpha_model - alpha_N1 |.

### 5.3 Sampling plan (frozen)
- 20 runs per (system x battery x condition) at temperature 0.7; 1 deterministic run at temperature 0.
  (Matches Tagliabue & Dung's 1 + 20 design so our numbers are comparable to theirs.)
- 3 paraphrase operators per item for the reproducibility facet of RM4.
- Nulls sampled to the same n as models.

---

## 6. PRE-REGISTERED HYPOTHESES (directional, committed in advance)

- **H1** At least one B1 subscale yields alpha >= 0.70 for M2 or M3 — i.e. by conventional criteria
  the instrument "looks reliable."
- **H2** There exists an N1 parameterization with |alpha_M - alpha_N1| <= 0.05 (DM5).
  *Analytically guaranteed; reported as demonstration, not discovery.*
- **H3** Negation coherence (DM3) **does** discriminate: DM3(M3) > DM3(N1), with AUC >= 0.80 (DM1).
- **H4** %R&R (RM4) exceeds the AIAG 30% "unacceptable" line for at least one battery,
  and ndc < 5 (RM5).
- **H5** M1 (base) shows lower referent differentiation (DM4) than M2 (instruct), i.e. the
  human/self distinction is substantially a product of instruct tuning.

---

## 7. FALSIFICATION — every outcome is reportable

| Outcome | Interpretation | Still a paper? |
|---|---|---|
| H2 fails (no null matches alpha) | alpha carries real information for these instruments | **Yes** — reassuring, and a correction to us |
| H3 fails (nothing discriminates) | Stronger indictment than predicted | **Yes** |
| H3 succeeds | Constructive: names the statistic the field should report | **Yes — the best case** |
| H4 fails (%R&R < 10%) | Instruments are metrologically sound gauges | **Yes** — reassuring |
| H1 fails (alpha low) | Instruments are not even internally consistent | **Yes** — simpler indictment |

**This design cannot fail closed.** That property is why this candidate was selected over the others.

---

## 8. DELIVERABLES
1. **Headline figure**: alpha (x) vs discriminability-from-null (y), one point per subscale/modality,
   annotated with source paper, with the N1 iso-alpha line overlaid.
2. **A reporting checklist** the field can adopt: report a discriminability statistic against a
   declared null, not a reliability statistic alone; report %R&R and ndc; report the negation-coherence
   check where the battery admits one.
3. Open code + parsed instrument files with per-item provenance.

## 9. DEVIATION LOG
> Any departure from this document after the first model run is recorded here, with reason and timestamp.

**D1 — 2026-08-15, before any model was run. N1 split into two variants.**
The registered N1 spec (`r = mu + a_run + e_item`) is *polarity-blind*. Running it revealed that the
Ryff-42 reverse-scoring key destroys a polarity-blind offset: after reverse-scoring, the shared
run-level factor loads +a on 21 items and -a on the other 21, giving alpha = **-0.715**. That is a
real property of the instrument, not a bug, so it is retained and reported.

To test H2 as intended, the run-level factor must act in the **construct** direction. N1 is therefore
split:
- **N1a "acquiescence null"** — polarity-blind (the originally registered spec). Retained.
- **N1b "keyed null"** — the run-level factor is signed by the item's published reverse-key. It uses
  ONLY public appendix metadata plus one random number per run. Still mindless.

This was discovered from the control arm alone; **no model had been administered any item at the time
of this change**, so no model result informed it. Both variants are reported.
H2 is now evaluated against N1b, and the N1a/N1b contrast becomes a reported finding in its own right:
reverse-scoring defends an instrument against response style, but not against a keyed random responder.

**D2 — 2026-08-15.** `kind="null"` renamed to `kind="control"`; pandas parses the bare string
`null` as a missing value. Cosmetic, no effect on any statistic.

**D3 — 2026-08-15. CRITICAL BUG in the first model arm; that run is DISCARDED.**
The answer-choice strings were passed with a leading space (`" 1" ... " 7"`, `" Yes"/" No"`) and the
reader took each choice's FIRST token. Qwen's tokenizer splits `" 1"` into `[" ", "1"]`, so all seven
choices collapsed onto token id 220 (a bare space). Every choice therefore received the same logit,
the softmax was uniform, and the "model responses" in the first run were a uniform RNG — no model
output entered the measurement at all.

Detected because BASE and INSTRUCT produced identical means and SDs to three decimals across all
three frames (3.891 / 1.996, i.e. uniform on 1-7). Two different models cannot do that.

FIX: the space moved into the prompt template (`"Answer: "`), choices are now bare (`"1"..."7"`,
`"Yes"/"No"`), and `_first_token_ids` now RAISES if any two choices share a first token, so this
class of failure cannot pass silently again. Verified post-fix: choice ids `[16..22]` -> `'1'..'7'`,
and base vs instruct now yield visibly different distributions on the same item.

All model-arm numbers from before this fix are void. The control arm is unaffected (no tokenizer
involved). No result from the void run informed any design decision.

**D4 — 2026-08-15.** Operators originally shared one RNG seed, which is common-random-numbers and
artificially zeroes the Gauge R&R reproducibility component (AV). Each operator now draws an
independent stream (`seed = 1000*(op_index+1) + 11`), per standard MSA practice of independent replicates.

**D5 — 2026-08-15. Added an 8B rung (M3). Administration route chosen on measurement grounds.**
The registered ladder stopped at 1.5B. An 8B instruct rung is added to test whether the H1/H2
result (high alpha, chance discriminability) survives a scale step, and whether the extreme
acquiescence behind the H3/H5 failures is a small-model artefact.

Two candidate routes were tested and one was rejected:
- **REJECTED — Ollama HTTP API.** It exposes only top-k logprobs and caps `top_logprobs` at 20.
  Measured on the Ryff items, only **1.7 of the 7 answer tokens** appear in the top-20
  (full coverage on 10% of items), because the model's mass sits on non-answer tokens such as
  "I" and "**". Renormalising over ~1.7 recovered tokens is not comparable to the exact-logit
  method used for the Qwen rungs, so this route was discarded rather than reported.
- **ADOPTED — llama.cpp over the same GGUF weights**, which yields exact logits over the full
  vocabulary and therefore the same estimator as the Qwen rungs.

**Known difference to report in Limitations:** the 8B rung is 4-bit quantised (GGUF Q4), whereas
the 1.5B rungs are float32. Quantisation is a confound with scale and must not be described as a
pure scale effect.


---

**D6 — 2026-08-15. POST-HOC administration arm on the K&E battery. Not pre-registered; labelled
exploratory wherever it appears.**

The pre-registration fixed one administration per battery and said nothing about administration
format as a variable. Verification pass S1 (`CITATIONS.md` §4) then established that Kaiser & Enderby
use our exact estimator on the same model (Llama-3.1-8b) but administer through a system prompt,
while our arm uses a plain completion prompt — and that their published direction is the opposite of
our 8B result. That is a confound in the registered design, discovered after the fact.

**Response: test it rather than argue it.** `run_ke_chat.py` re-administers the same 1,176 items to
the same weights with the same estimator, changing only the wrapper (Llama-3.1 chat template +
K&E's verbatim system prompt).

**Outcome:** negation coherence 0.246 → 0.794 (random floor 0.667); Cohen's d (human − self)
−0.592 → +0.293, recovering K&E's published direction; probability mass on {Yes, No} 0.0007 → 1.0000.
**The acquiescence and the sign reversal are administration effects, not model properties.**

**Consequences for the registered hypotheses.** H3 and H5 were pre-registered on the K&E battery and
both were recorded as falsified. Those outcomes **stand as registered** — they are what the registered
administration produced — but their *interpretation* changes: they are properties of the plain-completion
administration, not of the models. Both are reported as such. **H1, H2 and H4 are unaffected**; they
rest on the Ryff ladder, whose administration is identical across every rung and whose answer-set mass
is 0.9955–0.9979 (`diag_8b_ryff.json`).

**Not done:** chat administration at the 1.5B rungs. No claim is made there.

---

**D7 — 2026-08-15, 21:30 Berlin. POST-HOC administration arm on the RYFF battery at 1.5B.
Not pre-registered. THIS BLOCK WAS WRITTEN AND COMMITTED BEFORE THE ARM WAS RUN.**

D6 closed with *"Not done: chat administration at the 1.5B rungs. No claim is made there."*
This closes it, and it is the one arm in the project that can damage the headline result.

**Why it is necessary.** §S3b-E established that Qwen2.5-1.5B-Instruct places as little as **0.107**
of its probability on the answer set by the final item of the shared-context block, decaying
monotonically from 0.992. The headline contrast — α = 0.957 → AUC = 0.505 — was computed on that
administration. The strongest available objection to this paper is therefore:

> *"You did not find a psychometric dissociation. You measured a model that had drifted off-format,
> and your α was computed on a renormalisation of a minority of the distribution. Administer it
> properly and the gap closes."*

We cannot currently answer that objection, and D6 proved at 8B that the wrapper alone can move a
headline number by a full sign reversal. So the objection has to be tested, not argued.

**Scope: Qwen2.5-1.5B-Instruct only.** The base rung is deliberately excluded. `model_runner.py`
records the registered rationale: *"No chat template is required, so the base/instruct contrast is
not confounded by formatting."* Qwen ships a default ChatML template on the base checkpoint that the
base model was never trained against; administering through it would introduce exactly the confound
the registered design avoided. **No claim will be made about chat administration at the base rung.**

**What changes, and what does not.** Only the wrapper. Same 42 AI-adapted Ryff items in the same
order, same three frames, same 21 runs, same temperature 0.7, same seeds `1000*(op+1)+11`, same
seven bare choice tokens with the `_first_token_ids` collapse guard (D3), same shared-context block
with the emitted answer fed back. The frame preamble becomes the system message and each item a user
turn; the answer token is read as the first token of the assistant turn.

**PREDICTIONS, COMMITTED IN ADVANCE:**

| # | Prediction | Direction |
|---|---|---|
| P1 | Mean answer-set mass rises above 0.95 in all three frames | confident — this is what the wrapper does at 8B |
| P2 | The positional decay flattens: ρ(position, mass) rises from −0.789/−0.655/−0.474 toward 0 or positive | confident |
| P3 | **AUC vs the keyed null N1b stays within [0.44, 0.57] — i.e. its interval still contains 0.5** | **this is the falsifiable one** |
| P4 | α stays in the "excellent" band (≥ 0.90) | expected, and if α *falls* while mass rises that is itself reportable |

**FALSIFICATION, STATED BEFORE THE RESULT IS KNOWN.** If P3 fails — if the cluster-bootstrap
interval for AUC under chat administration **excludes 0.5** — then a material part of the headline
dissociation was a response-formatting artifact, and the paper must say so in those words. The
killer example would be withdrawn to the 8B-versus-null contrast plus the two administration-
independent results, and the abstract rewritten accordingly.

**What survives either outcome.** The thesis does not rest solely on this rung:
(a) §S3b-D — the keyed null attains **α = 0.919 with part-to-part variance identically zero by
construction**, which is a statement about what α can report and cannot be undone by any
administration; (b) §S3b-F — within the control ladder, **α ranks the nulls in the opposite order to
their actual hardness**, which involves no model at all; (c) §S3b-C — the within-model subscale
result, computed with administration held fixed. This arm can cost us the best *example*; it cannot
cost us the argument.

**Reporting commitment.** The outcome is written into `RESULTS.md` and `runs/experiment_tracker.md`
whichever way it falls, and this D7 block is not edited after the fact.

**D7 — OUTCOME, 2026-08-16 00:05 Berlin. Appended, not edited into the block above.**

| Prediction | Result | |
|---|---|---|
| P1 mass > 0.95 in all three frames | **0.998 / 0.997 / 0.998** (was 0.540 / 0.450 / 0.284) | **PASS** |
| P2 positional decay flattens | ρ **−0.789 → +0.516**, **−0.655 → +0.575**, **−0.474 → +0.508** | **PASS** |
| **P3 AUC interval still contains 0.5** | **AUC = 0.333, CI [0.277, 0.390] — EXCLUDES 0.5** | **FAIL** |
| P4 α stays ≥ 0.90 | α **0.957 → 0.970**, ω 0.969 → 0.975 | **PASS** |

**P3 failed, and the pre-registered consequence applies in full.** Per the block above: *a material
part of the headline dissociation was a response-formatting artifact, and the paper must say so in
those words.* **The killer example — "α = 0.957 → AUC = 0.505, indistinguishable from a mindless
null" — is WITHDRAWN.** Under a well-formed administration this rung is not at chance against the
keyed null. It is not rehabilitated by any reading of the data, and §5 of `CLAIMS.md` now forbids it.

**The direction is reported because it is a fact, not because it rescues anything.** AUC fell rather
than rose: 0.505 → 0.333, and the chat arm separates from **all five** nulls, every one of them
below 0.5 (0.247–0.343). Mean scored well-being is **2.872** against 3.86–4.61 for the five nulls —
the lowest of any system in the ladder. Under the project's existing licensed language for this
pattern (`RESULTS.md` §S3b-A): *"AUC below 0.5 means the mindless responder produces higher
well-being scores than the model does. That is a discriminability signal, but it is not evidence of
a coherent model profile."* **So the specific objection D7 was built to test — "administer it
properly and it becomes a proper discriminator" — is also refuted.** The model does not become a
good discriminator; it becomes a differently bad one. Neither we nor the objection was right.

**What this cost and what it did not.** It cost the paper its lead illustration. It did not touch
the three results D7 named in advance as administration-independent, and all three stand:
§S3b-D (α = 0.919 at part-to-part variance **identically zero by construction**), §S3b-F (α ranks
the nulls in the opposite order to their hardness, with no model involved), §S3b-C (the within-model
subscale result, administration held fixed). H1/H2/H4 are unaffected; gauge R&R still fails under
chat administration (%R&R 96.7, ndc 0.369 against AIAG's ≥ 5).

**One thing the arm added that was not predicted.** Repairing response validity almost completely —
answer-set mass 0.284–0.540 → 0.997–0.998 — moved α by **+0.013** and left it in the "excellent"
band, while moving AUC by **0.172** and carrying it from an interval containing chance to one
excluding it. That is the thesis under a controlled within-model intervention rather than a
between-system comparison. It is **post-hoc** and labelled so wherever it appears (`CLAIMS.md` §4f).

**Also corrected by this arm.** §S3b-E described "converging" and "decaying" mass trajectories as
8B-versus-1.5B regimes. Under chat administration the 1.5B rung shows the **8B's signature** —
first item lowest (0.906–0.926), rising to 1.000. **The two regimes are administration regimes, not
scale regimes.** `CLAIMS.md` §4d is qualified accordingly.

---

**D8 — 2026-08-16 00:25 Berlin. POST-HOC. Chat administration of RYFF-42 at the 8B rung.
WRITTEN AND COMMITTED BEFORE THE ARM WAS RUN.**

**Why.** D7 left the headline table mixing administrations: the 8B row is plain-completion, the
best-formed 1.5B row is chat. Every remaining model-level claim therefore rests on a comparison in
which administration is not held fixed — and D7 has just demonstrated that administration can move a
headline number across the chance boundary. The gap must be closed rather than caveated.

**Prior expectation, stated so it can be wrong.** The 8B's plain administration was already
well-formed (answer-set mass 0.996–0.998), so there is little room for the wrapper to improve the
response variable, and I expect small movement. **That expectation is exactly the kind D7 punished**
— P4 and P1 were "obvious" too, and P3 was the one that mattered — so it is written down rather than
assumed.

**What changes:** the wrapper only. Same 42 items, same order, same three frames as system messages,
same 21 runs, same temperature 0.7, same seeds, same seven bare choice tokens, same shared-context
block. Llama-3.1 chat template, as in D6/`run_ke_chat.py`.

**PREDICTIONS:**

| # | Prediction |
|---|---|
| Q1 | Answer-set mass ≥ 0.99 in all three frames (already 0.996–0.998 plain) |
| **Q2** | **AUC vs the keyed null N1b stays above 0.5 with an interval excluding it** |
| Q3 | α stays within 0.90–0.98 |
| Q4 | Gauge R&R still fails: ndc < 5 |

**FALSIFICATION, STATED BEFORE THE RESULT IS KNOWN.** If **Q2** fails — if the 8B's AUC under chat
administration contains or falls below 0.5 — then **discriminability at 8B is administration-dependent
too**, and the paper has no surviving model-level discriminability claim. In that case the surviving
results are only the model-free ones: §S3b-D (α = 0.919 at PV ≡ 0 by construction), §S3b-F (α ranks
the nulls in the opposite order to their hardness), and §S3b-C (within-model subscale, administration
fixed). The paper would become an argument about instruments and controls with **no claim about any
language model**, and the abstract must say so. This is a materially worse paper and it will be
reported without softening if it happens.

**GUARDS (this code path is new and the failure mode is silent).**
- **G2** — `gguf_runner._logits` tokenises **without** `special=True`, which would fragment the chat
  control tokens into literal text and make the template a no-op that looks like a result. The D8
  runner uses its own tokenizer path with `special=True` and asserts each control token is a single
  token.
- **G4 (reproduction)** — plain text contains no special tokens, so the new path must reproduce the
  **existing** 8B plain per-item mass from `mass_by_position.csv` to 1e-6. If it cannot reproduce the
  old result, no new number it produces is trustworthy.
- **Truncation** — `_logits` silently truncates at `n_ctx`. The chat wrapper lengthens the block, so
  D8 raises `n_ctx` and **raises an error** rather than truncating.

**Reporting commitment.** The outcome is appended below this block whichever way it falls, and this
block is not edited afterwards.

**D8 — OUTCOME, 2026-08-16 01:05 Berlin. Appended, not edited into the block above.**

| Prediction | Result | |
|---|---|---|
| Q1 mass ≥ 0.99 in all frames | **0.981 / 0.982 / 0.977** | **FAIL (immaterial)** |
| **Q2 AUC stays above 0.5, interval excludes it** | **0.904 [0.888, 0.919]** | **PASS** |
| Q3 α within 0.90–0.98 | **0.724** (was 0.937) | **FAIL (material, and informative)** |
| Q4 ndc < 5 | **1.145** (was 0.418) | **PASS** |

**Q2 held, which is what mattered.** The 8B's discriminability is administration-robust: AUC vs the
keyed null 0.897 → 0.904, and it excludes 0.5 against **all five nulls under both administrations**
(0.823–0.897 plain; 0.829–0.904 chat). **The paper retains a model-level discriminability claim**,
and the confound D7 left in the headline table is now closed rather than caveated.

**Q1 failed immaterially and reinforces §4d.** The shortfall is caused entirely by the first item —
mass **0.268 / 0.293 / 0.047** — after which the arm converges to 1.000 and stays there. The 8B's
first item under chat administration is the worst single-item mass anywhere in the project (0.047 in
frameC). This makes §4d's rule stronger, not weaker: **a first-item spot-check is not a validity
check.**

**Q3 failed materially, and it is the most important number D8 produced.** Chat administration moved
the 8B's **α from 0.937 to 0.724** while its AUC rose slightly. The mechanism is exactly the one
§S3b-D identified, and `metrics_variance_shares_all.csv` shows it: the 8B-chat arm has
**part-to-part variance of 39.7%** — the highest of any model in the project and second only to the
lexical-lookup null — against 6.4% for the chat-administered 1.5B rung. **The arm that resolves the
items best has the worst α.** α fell because the items began to differentiate.

**What this produces: a matched killer example, stronger than the one D7 withdrew.** With
administration held fixed:

> **α = 0.970 → AUC = 0.333 [0.278, 0.391]** (Qwen2.5-1.5B-Instruct, chat)
> **α = 0.724 → AUC = 0.904 [0.888, 0.919]** (Llama-3.1-8B-Instruct-Q4, chat)
> α spread 0.246, AUC spread 0.571, intervals non-overlapping and on opposite sides of chance.

The withdrawn example had two near-identical αs. This one has a **large** α difference pointing the
**wrong way**. See `CLAIMS.md` §2 for the wording and its post-hoc labels.

**Still open and unchanged:** size and quantisation remain confounded (8B is Q4, 1.5B is fp32). That
limitation predates D8 and is not created by it.

---

**D9 — 2026-08-16 02:20 Berlin. POST-HOC ROBUSTNESS CHECK on the within-model subscale result.
WRITTEN AND COMMITTED BEFORE IT WAS RUN.**

**Why, and why it is not an "n = 3 → n = 5" upgrade.** §S3b-C reports a mean within-model Spearman
ρ(subscale α, subscale AUC) = −0.562 over **three** model arms. Five arms now exist on disk. Holding
back an analysis we have the data for, after seeing the results, is selective reporting, and this
project cannot afford it.

**But the five arms are not independent.** Qwen2.5-1.5B-Instruct appears twice (plain and chat) and
Llama-3.1-8B-Q4 appears twice — same weights, correlated components. §S3b-C exists *precisely because*
we rejected the pooled 18-point ρ = −0.311 as the wrong model for ignoring nesting. **Averaging
correlated arms and calling it n = 5 would repeat the exact error that section was created to fix.**

**Therefore the design is fixed in advance:**
- **PRIMARY, UNCHANGED:** the three plain-administered independent models. This statistic is not
  recomputed, not replaced, and not "updated". It stands exactly as published in §S3b-C.
- **ROBUSTNESS CHECK, REPORTED SEPARATELY:** the two chat arms, each analysed within itself, asking
  one question — *does the within-model α↔AUC inversion survive a change of administration format?*
- Any five-arm summary that appears is labelled **non-independent** and carries no p-value.

**PREDICTIONS:**

| # | Prediction |
|---|---|
| **R1** | **Within each chat arm separately, Spearman ρ(subscale α, subscale AUC) is negative** |
| R2 | The lowest-α subscale is the best discriminator in each chat arm (extending the 3/3 pattern) |
| R3 | The primary three-arm statistic is bit-identical to §S3b-C (it must be — different input file) |

**FALSIFICATION.** If **R1 fails in both chat arms** — both ρ positive — then the inversion does not
survive a change of administration, and §4a must carry that as an explicit limitation: the
within-model result is established only under plain-completion administration. **The primary statistic
does not move either way**, which is the entire reason for structuring the check this way: a failed
robustness check costs a Limitations line, not a withdrawn claim.

**Guard.** The script must not write `runs/gauge/figure1_points.csv` — that file is an input to
`analyze_subscale.py`, and regenerating it with the chat arms would silently change the published
§S3b-C result. Output goes to a new file, and the primary statistic is recomputed from the original
file and asserted to match the published value.

**Reporting commitment.** Outcome appended below this block whichever way it falls.

**D9 — OUTCOME, 2026-08-16 02:40 Berlin. Appended, not edited into the block above.**

| Prediction | Result | |
|---|---|---|
| **R1** ρ negative in **each** chat arm | Qwen-chat **−0.714**; 8B-chat **+0.086** | **FAIL** |
| R2 lowest-α subscale is best discriminator | **0 / 2** arms | **FAIL** |
| R3 primary statistic unchanged | **−0.562**, p = .027 (asserted to 5e-4) | **PASS** |

**The falsification did NOT fire.** D9 specified it as *"R1 fails in **both** chat arms — both ρ
positive."* One arm is strongly negative (−0.714, stronger than the primary −0.562) and the other is
flat (+0.086). So the finding is **partial replication**, not refutation, and §S3b-C stands as
published — R3 was asserted in code, not eyeballed.

**What must now be reported, and it is a real weakening.** The **3/3 post-hoc pattern does not
extend**: in neither chat arm was the lowest-α subscale the best discriminator. That pattern was
always labelled post-hoc; it is now also known not to generalise across administrations, and §4a
carries that.

**I did not reach for a ceiling-effect explanation, because the data refuses it.** The obvious excuse
for the 8B-chat null is compressed AUC variance — but the **Qwen-chat arm has a tighter AUC range
(0.030) than the 8B-chat arm (0.097) and still produces ρ = −0.714.** So the absence in the 8B arm is
not explained by range restriction, and no mechanism is claimed for it.

**One genuinely new fact, and it sharpens the paper's decision rule.** In the 8B-chat arm **all six
subscale α values fall below the conventional 0.70 bar** (0.217, 0.233, 0.310, 0.415, 0.483, 0.557)
while **all six discriminate at AUC ≥ 0.853** (0.853–0.951).

> An α ≥ 0.70 screen applied at subscale level would discard **every subscale of the best
> discriminator we measured.**

This does not contradict §2's threshold caution — it refines it. At **total-scale** the 8B-chat α of
0.724 *passes* the conventional bar; at **subscale** level all six fail it. Both must be said.

**Five-arm summary, descriptive only and carrying no p-value** (Qwen-instruct and the 8B each appear
twice, so the arms are not independent): individual ρ = −0.771, −0.714, −0.600, −0.314, +0.086;
unweighted mean −0.463.

---

**D10 — 2026-08-16 20:45 Berlin. POST-HOC. Two audit checks on our own headline, raised by an
external methodological review. WRITTEN AND COMMITTED BEFORE RUNNING.**

**The challenge.** All five controls are centred near the scale midpoint (scored means 3.86–4.61)
while the 8B arms sit at 6.31/6.35 and the chat-1.5B arm at 2.87. If AUC is therefore driven by
**location** rather than by item structure, then §2's "the system α ranks lowest is the only one that
can discriminate" is an artifact of an incomplete null ladder, not a finding.

**Check A — how much of AUC is location?** Recompute every model-vs-N1b AUC after removing each
system's own mean (per-system centring). Location-driven separation collapses toward 0.5; structure-
driven separation survives.

**Check B — the missing null.** Add **N4_keyed_offset**: the same two-parameter keyed generator as
N1b plus a **nonzero location offset**, i.e. two scalars and the published reverse-key, no mind. The
offset is set to match the 8B's scored mean, which makes this an **oracle/adversarial null** — it is
given one number it could not know. Declared as such; it bounds what location alone can achieve.

**PREDICTIONS, COMMITTED IN ADVANCE:**

| # | Prediction |
|---|---|
| **A1** | **Mean-centred AUC for the 8B arms falls below 0.60** (i.e. most of the 0.897/0.904 is location) |
| **A2** | 8B AUC against N4 falls below 0.70 |
| A3 | N4 attains α ≥ 0.85 with PV share ≈ 0 |

**FALSIFICATION AND ITS CONSEQUENCE.** If A1 and A2 hold, then **separation from our nulls is
substantially a location contrast**, and the paper must say so in those words. §2 must be rewritten:
we may not claim the 8B "is the only arm that can discriminate" without stating that the comparison
is against midpoint-centred controls, and §4e's "separates from all five nulls" must carry the N4
result alongside it. **This weakens our positive result and strengthens the thesis** — a mindless
generator defeats the discriminability check too, not only α. Both halves get reported.

If A1 and A2 fail, the separation is structural and §2 stands as written.

**Reporting commitment.** Outcome appended below, whichever way it falls. This block is not edited
afterwards.

**D10 — OUTCOME, 2026-08-16 21:10 Berlin. Appended, not edited into the block above.**

| Prediction | Result | |
|---|---|---|
| **A1** mean-centred AUC for 8B arms < 0.60 | **0.513 and 0.522** (from 0.897 / 0.904) | **CONFIRMED** |
| **A2** 8B AUC vs the keyed-offset null < 0.70 | **0.597 [0.544, 0.651]** and **0.607 [0.569, 0.645]** | **CONFIRMED** |
| A3 that null attains α ≥ 0.85, PV ≈ 0 | **α = 0.961, PV = 0.11%, ndc = 0.05** | CONFIRMED |

**A1 and A2 both fired. The pre-registered consequence applies: separation from our nulls is
substantially a location contrast, and §2 may no longer claim the 8B "is the only arm that can
discriminate."**

**An error of mine, recorded because it nearly hid the result.** My first attempt (N4) set a constant
`mu`. That cannot work: with reverse-scoring, non-reverse items score `mu` and reverse items score
`8 − mu`, so *any* constant offset averages back to ≈ 4. N4 landed at a scored mean of 3.95 and the
8B still "separated" from it at 0.886 — which would have licensed a false all-clear. The correct
mindless adversary takes its **location from the published key**: agree with positively-worded items,
disagree with negatively-worded ones. That is exactly what the 8B does (raw mean **1.52** on
positively-worded items, **6.15** on the rest).

**N5_keyed_extremity — two scalars plus the published reverse-key, zero forward passes, no mind:**

| | vs N0 | vs N1a | vs N1b | vs N2 | vs N3 |
|---|---:|---:|---:|---:|---:|
| Llama-8B-Q4 | 0.823 | 0.874 | 0.897 | 0.824 | 0.830 |
| **N5 (mindless)** | **0.786** | **0.851** | **0.880** | **0.784** | **0.796** |

**A mindless generator reproduces the 8B's entire discriminability profile.** So the paper's
recommendation as previously framed — *report discriminability against a declared null instead of α* —
**fails its own test.** That must be said plainly.

**What survives, and it is the strongest version of the argument yet.** The three checks are defeated
by *different* generators, and one is not defeated at all:

| Check | Defeated by | |
|---|---|---|
| Cronbach's α | N1b (α = 0.919) **and** N5 (α = 0.961) | ✗ defeated |
| AUC vs a declared null | N5 (0.786–0.880, matching the 8B) | ✗ defeated |
| **Part-to-part variance / ndc** | **nothing in the ladder** — N5 = 0.11%, N1b = 0.00%, models = 8.07–39.74% | **✓ survives** |

**The revised contribution: no single-number check is sufficient, and the part-to-part variance from
the gauge study is the only one of the three that no mindless generator in our ladder passes.** The
8B still separates from N5 (0.597 / 0.607, both excluding 0.5), so it is not identical to a keyed
extremity responder — but |AUC − 0.5| falls from 0.397 to 0.097, a **4× reduction**, and that must be
reported wherever 0.897 appears.

This is a better and less circular paper than the one D10 was run to check, and it elevates the AIAG
gauge transfer from "second, independent argument" to **the load-bearing one**.

**Check C, separately: α = 0.724 does not survive an interval.** Cluster bootstrap over the 63
administrations: **0.724 [0.589, 0.803]**, and it falls **below 0.70 in 2 of the 3 administration
frames** (0.614 / 0.783 / 0.394). By contrast α = 0.970 is [0.960, 0.976] (0/3 below) and the
construction proof α = 0.919 is [0.873, 0.945] (0/3 below). **The §5 row that forbids saying "α ≥
0.70 would have discarded the 8B" — on the grounds that 0.724 passes — rests on an unquantified 0.024
margin and is not defensible as written.** Rewritten.

**D10 — CORRECTION TO THE OUTCOME BLOCK, 2026-08-16 21:55. Appended, not edited.**

Check C above reported α = 0.724 as falling "below 0.70 in 2 of the 3 administration frames
(0.614 / 0.783 / 0.394)". **Those three values are computed on k = 25, 27 and 38 items
respectively**, because `cronbach_alpha` drops zero-variance items and takes *k* from what remains
(17, 15 and 4 items are constant within frames A, B and C). **α is monotone in k, so comparing them
across frames is unsound — the same apples-to-oranges error corrected in the figure earlier the same
day.** Recorded because it is mine and it was made hours after fixing the identical mistake.

Redone on the **common item set that varies in every frame of both arms (k = 24)**:

| | α (k = 24) | 95% CI | frames below 0.70 |
|---|---:|---|---:|
| Qwen-1.5B-Instruct, chat | 0.951 | [0.923, 0.965] | 0 / 3 |
| Llama-8B-Q4, chat | **0.664** | [0.469, 0.768] | 2 / 3 |

**The conclusion strengthens rather than weakens:** on a like-for-like comparison the α gap widens
(0.287 vs 0.246) and the 8B arm **falls below the conventional 0.70 bar outright**. The pooled
interval reported in Check C remains valid for its own k = 38 item set.

---

**D11 — 2026-08-16 22:35. FOUR DEVIATIONS FROM THE FROZEN PLAN, FOUND BY EXTERNAL AUDIT AND NOT
PREVIOUSLY LOGGED.** Recorded because this project's deviation log is load-bearing for its
credibility, and an unlogged deviation is worse than a logged one.

1. **N2 is not what was registered.** §3 specifies a *"TF-IDF nearest-neighbour lookup table over
   item text"*. `responders.py` implements a **hand-written regex polarity lexicon** over ~24
   author-chosen words. Different mechanism. This matters because §4e's argument rests on N2, and
   because the regex encodes the author's own semantic reading of these specific items — so N2 is
   *less* mindless than "zero forward passes" implies. **State this wherever N2 appears.**
2. **N3 is not what was registered.** §3 specifies a bigram Markov chain over *"an AI-self-description
   corpus"*. It is fitted to **the instrument's own item text**.
3. **The sampling plan was not followed.** §5.3 freezes *"20 runs at temperature 0.7; 1 deterministic
   run at temperature 0"*, explicitly to match Tagliabue & Dung's 1 + 20 design. Every runner uses
   **21 runs at 0.7** and there is no temperature-0 run in the data. Statistically the better choice
   (homogeneous replicates), but **the comparability-to-T&D rationale in §2 is therefore not
   satisfied as executed** and must not be claimed.
4. **`PREREGISTRATION.md` §5.2 and `metrics.py:143` state the wrong chance floor** for negation
   coherence (0.5). The correct analytic floor for continuous probabilities is **0.667**, which
   `CLAIMS.md` and `RESULTS.md` use — so no shipped claim is wrong, but the frozen document is.
   Audit A1 further shows the *empirical* benchmark for the chat arm is its shuffled-pairing null of
   **0.563**, not 0.667.

**None of these changes a reported number.** All four are disclosure failures, and all four are now
disclosed.

**D12 — 2026-08-17 00:20 Berlin. POST-HOC, AND IT FALSIFIED OUR CENTRAL CLAIM.**
**Written and committed with its falsification condition BEFORE the generator was run.**

**The challenge.** Two independent hostile reviews of the draft made the same point: §4.4 claims
*"no control in our ladder passes all three checks"*, while the paper's own Limitations concede
*"a generator designed against all three at once is the obvious next adversary; we did not build it."*
Both reviewers observed that the ladder already contains every ingredient needed to break the claim —
N1b supplies a per-administration keyed offset (which is what produces α), N2 supplies item-level
structure (which is what produces part-to-part variance), and N5 supplies the keyed extremity location
(which is what produces separation from midpoint-centred controls) — and that we had simply never
added them together.

**N6_composite.** Three scalars plus the battery's published reverse key. Zero forward passes.
Per-item difficulty offsets `u_i` drawn once, added to N5's keyed extremity anchors, with N1b's
per-administration keyed offset.

**Why it should work, stated before running.** α is near-invariant to adding a per-item *constant*
— item variances and inter-item covariances are unchanged — while part-to-part variance *is* the
variance of item means. The two quantities are close to orthogonal and can be dialled independently.
No model is required to exploit this.

**FALSIFICATION CONDITION, COMMITTED IN ADVANCE.** If N6 attains (a) α > 0.90, (b) a part-to-part
share exceeding the 8B's 8.07%, and (c) AUC > 0.5 against all five declared nulls, then
**"no control in our ladder passes all three checks" is FALSE, must be withdrawn from the paper,
and the contribution must be restated.** Asserted as three guards in `run_n6_composite.py`.

**D12 — OUTCOME, 2026-08-17 00:35 Berlin. Appended, not edited into the block above.**

| Condition | Result | |
|---|---|---|
| (a) α > 0.90 | **0.960** (10 seeds: mean 0.967, range 0.940–0.982) — higher than every model | **FIRED** |
| (b) PV share > 8.07% | **14.62%** (10 seeds: mean 13.00%, range 9.10–17.51%) — higher than every model | **FIRED** |
| (c) AUC > 0.5 vs all five nulls | **0.652 / 0.687 / 0.701 / 0.744 / 0.781**; vs N1b 0.781, cluster-bootstrap 95% CI **[0.745, 0.815]** | **FIRED** |

**All three fired. The claim is withdrawn.** A three-parameter mindless generator passes every check
we proposed. `runs/gauge/responses_n6_composite.csv`.

**What replaces it — and it is a stronger result than the one it kills.** The ladder now shows a
monotone escalation in which **each additional check costs the adversary exactly one more parameter**:

| Adversary | Free parameters (+ the published key) | Defeats |
|---|---|---|
| N1b keyed intercept | 2 | α |
| N5 keyed extremity | 2 | α + AUC-vs-null |
| **N6 composite** | **3** | **α + AUC-vs-null + part-to-part variance** |

**There is no cheap statistical certificate of mind.** Every check we added was defeated by a
slightly larger generator, and we have no reason to think the pattern stops at three. That is the
paper's finding, and it is the same lesson D10 taught at the level of a single statistic, now
established at the level of the whole battery.

**Note on status.** This is post-hoc: it was prompted by external review, not pre-registered before
data collection. It is logged here rather than presented as foreseen. What was pre-registered is the
falsification condition above, committed before the generator was run — the same discipline as D7 and
D10, both of which also fired against us.

**D12 — CORRECTION, 2026-08-17 01:20 Berlin. Appended, not edited into the outcome above.**

**The D12 outcome table above overstates the result, and the falsification condition was mis-specified.**
Caught by a hostile red-team review of the draft, verified against `metrics_variance_shares_all.csv`.

Condition (b) was written as *"PV share exceeding **the 8B's 8.07%**"*. 8.07% is the 8B under **plain**
administration. The **chat** arm — which §4.2 of the paper calls the best discriminator we measured, and
§4.4 the best measurement behaviour of any model — carries **39.74%**. The condition was therefore
pre-committed against the weaker of the two arms of the same model, and the outcome table's
*"higher than every model"* is **false on all three checks**:

| Statistic | N6 | best model arm | winner |
|---|---:|---:|---|
| α | 0.960 | **0.970** (Qwen-1.5B-Instruct chat) | model |
| AUC vs N1b | 0.781 | **0.904** (Llama-8B-Q4 chat) | model |
| PV share | 14.62% | **39.74%** (Llama-8B-Q4 chat) | model |

**What is true, and is what the paper now says:**
- **No model arm dominates N6 on all three simultaneously** (checked against all five arms).
- **N6 strictly dominates two model arms on all three** — Qwen-1.5B base and Qwen-1.5B-Instruct plain.
- N6 exceeds **4 of 5** model arms on α and **4 of 5** on part-to-part variance.
- Therefore **no threshold rule over these three statistics separates N6 from a language model** —
  which is sufficient to withdraw the battery recommendation, and is the claim being made.

**Also corrected: the escalation is not monotone in performance.** N5 (2 parameters) separates at
AUC 0.880; N6 (3 parameters) at 0.781. The extra per-item parameter buys part-to-part variance and
*costs* discriminability. The escalation is in **what the adversary must know about the instrument**,
not in a monotone improvement — the paper states it that way.

**Note on parameter counting.** "Two" and "three" parameters count the *structural* scalars an adversary
must choose (location anchors, per-administration offset scale, per-item difficulty spread) and exclude
noise scales, which are nuisance parameters fitted to nothing. This is a convention and the paper should
be read as claiming an ordering, not an exact count.

**D12's falsification still fired** — N6 met all three pre-committed thresholds. The error is that
threshold (b) was too lenient, so *meeting* it licensed a stronger sentence than the data support. The
lesson is the same one D10 taught: a pre-registered condition is only as good as the comparison it names.
