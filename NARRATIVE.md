# NARRATIVE — the continuous account

> **Purpose.** `workflow.md` records *when*; this file records *why*. It is the single
> continuous story of the project: what was tried, what was rejected and on what grounds,
> what turned out to be wrong, and what the numbers were.
>
> **Maintenance.** Append a new dated section at the bottom whenever a decision is made or
> reversed. Never rewrite history above — if something recorded here turns out to be false,
> add a correction below and leave the original in place with a pointer. This file is the
> backbone for the paper's Methods section and for any future session picking up the work.
>
> Last updated: 2026-08-15 15:40 Berlin.

---

## 0. The setting

**Apart Research Digital Minds Research Sprint**, 14–16 Aug 2026, co-organized by Apart with
CMEP (NYU Center for Mind, Ethics & Policy), Eleos AI Research, and CIMC.
Deadline **Mon 2026-08-17, 13:59 Berlin** (11:59 UTC / Sun 23:59 AoE).

Constraints that shaped every decision:
- **The PDF cannot be replaced after upload.** One shot. This is the dominant constraint —
  it favours designs where *every possible outcome is reportable*.
- Submission must be on an official template; abstract ≤150 words; a **"Limitations and
  Dual-Use / Ethical Considerations" appendix is mandatory**; Methodology must be replicable.
- No model is mandated anywhere in the rules — only that models used are reported.
- Compute: Mac mini (10-core, 17 GB), Kaggle free tier, an Omen box over Tailscale.
  A design with a hard GPU dependency was considered too fragile.
- An automated AI-slop screening pass runs before human review. Fabricated results are fatal.
  The organizer stated in the briefing that he is good at finding prior work.

**Six tracks** were offered. The project anchors to **Track 4 — Preference Elicitation Methods**,
which its own text describes as *"deliberately more meta than the others: rather than answering a
welfare question directly, you build and validate the measurement methods the other tracks rely
on."* Track 4 was chosen for three reasons: it is a literal description of the work; it is the only
track where a **negative result is a complete success** (decisive given the one-shot PDF); and the
organizers' published "Expected outcomes" include *"reusable tooling for multi-method preference
elicitation."* Cross-claims are made to Tracks 1, 2 and 3 but the submission is filed under 4.

---

## 1. Where the idea came from (2026-08-15, morning)

A DIVERGE-mode creativity pipeline was run (sourced from `~/playbooks` on the Omen; the config
used was pilot-05's altitude-diverse frames plus pilot-06's distant search — a combination the
pipeline's own documentation recommends but which had never actually been piloted).

Six frames × ~18 ideas = **107 raw ideas**, generated with judgment deliberately suspended
(`ideation/frames/f1…f6.md`). Cross-pollination reduced these to **10 candidates**
(`ideation/SHORTLIST.md`).

**C1 was never generated as a single idea.** It is a hybrid of three independently-produced ones:
- `frames/f3_question_goal.md:14` — "The Dead Salmon Welfare Score": run published valence/distress
  probes on definitionally non-sentient controls, to get a false-positive base rate.
- `frames/f1_free.md:31` — "Cronbach's Alpha for Valence Self-Report": treat a welfare probe as a
  psychometric instrument and compute internal consistency before trusting it.
- `frames/f6_distant.md:133` — "Gauge R&R on Preference-Elicitation Instruments": import AIAG
  Measurement Systems Analysis from manufacturing metrology. **This is where the eventual thesis
  is latent** — in metrology you must qualify the gauge before you report measurements.

> **Recorded gap:** `SHORTLIST.md` records *that* these three were merged, not *why* those three
> out of 107. That reasoning happened inside the generating agent and only its output was saved.
> It cannot be reconstructed and has not been invented.

---

## 2. Three adversarial filters (2026-08-15, 08:29 → 09:13)

**Filter 1 — shallow prior-art adversary** (`ideation/PRIOR_ART.md`, 41 searches).
Killed C7 outright; flagged C2/C3/C5 as partially done; C1 returned NO PRIOR ART FOUND with
**crowding risk Medium-High** — *"an obvious synthesis of two papers already circulating."*

**Filter 2 — deep prior-art, one agent per surviving candidate** (~20–28 searches each).
C8 and C10 had both passed the shallow filter and were **downgraded to PARTIALLY DONE** on deeper
search. That 2-of-5 error rate is the calibration for how much any single "not found" is worth.

For C1 the deep pass produced the first real transform: DenialBench (115 models) and Kaiser &
Enderby had already approximated the *ladder* half piecemeal, so —
> *"the scientifically novel and defensible core is not 'test weak models' (increasingly crowded)
> but the reliability-quantification half."*

The centre of gravity moved from the ladder to the reliability statistics. The ladder became
apparatus rather than idea.

**Filter 3 — an adversarial judge (Opus)** given the full sprint context, rubric, prize structure
and the three finalists (`ideation/JUDGE_BRIEF.md`, `JUDGE_VERDICT.md`, 446 lines).
Verdict: **C1 PASS, C6 FAIL, C9 FAIL.** No candidate scored LEAN WIN.

The judge swung two blades at C1:
1. Cronbach's α measures item redundancy, not validity, and will be inflated by a single response
   style and low temperature — *"'we measured reliability and it was high' is the predicted, boring
   answer."*
2. *"The null rungs are strawmen unless the target is the scorer. Nobody claims a bigram Markov
   chain has welfare."*

And then the move that produced the actual project:
> *"note that both blades point at the same fix, and the fix is a better paper than the original"* —
> reframe from "null-model calibration" to a single thesis: **reliability is not evidence.**

This inverts the problem. The predictable boring result *becomes* the finding: an instrument that is
perfectly consistent and cannot tell a frontier model from a lookup table. Simultaneously the
strawman objection dissolves, because the defendant is now the **scoring pipeline**, not the null.

---

## 3. Verification, and two of my own errors (2026-08-15, 14:24)

The judge flagged one citation. Direct checking found **two false claims, both mine**:

1. **Misattribution.** arXiv:2603.21396 had been cited as "Lindsey et al." It is *Mechanisms of
   Introspective Awareness* by **Macar, Yang, Wang, Wallich, Ameisen & Lindsey** — Lindsey is *last*
   author. The Lindsey/Anthropic paper is a **separate** work, arXiv:2601.01828. Two papers had been
   merged into one.
2. **A fabricated endorsement.** It had been claimed that DenialBench's Limitations section
   *"explicitly names the missing dead-salmon control and missing reliability metrics."* **It does
   not.** Its limitations are: single dataset / binary classification / LLM-as-judge / no ground
   truth / confounds. C1 had been partly selected on "the field asked for this" — and the field
   had not.

Both are corrected in `ideation/C1_DOSSIER.md` §4a and a correction banner is appended to
`ideation/deep_C1.md` so the disproven claim cannot be re-believed on a future read.

A verification pass then checked the **load-bearing premise** across five papers
(`C1_DOSSIER.md` §11):

- **Premise HOLDS**, with a wording constraint. Zero of the five report a formal reliability
  coefficient or variance decomposition. But it must be claimed as *"no formal reliability
  coefficient,"* **not** *"no reliability work at all"* — because:
- **Tagliabue & Dung already tried.** Their consistency criterion is an ad-hoc *"standard deviation
  below 2.10"* *(corrected 2026-08-16: this file said 2.8, which misquotes the primary source; see `CITATIONS.md` §2.1)* on 4 of 6 subscales, and they flag their own doubt in print: *"There is some
  disagreement in the literature regarding whether applying standard deviation to Likert-type scales
  constitutes valid methodology."* They test perturbation robustness with Welch's t-tests and find
  **instability**: *"none of the models achieving consistency under these conditions."*
  This is better than the anchor that was lost — the field reaching for an improvised statistic and
  publishing its own doubt is stronger evidence of the gap than any request for a null model.
- **The lost anchor was fully replaced.** Robert Long (Eleos AI Research — a **co-organizer**),
  30 May 2025: *"we cannot 'just ask' a large language model (LLM) whether it is conscious,
  suffering, or satisfied"* and *"developing assessment methods more reliable than current
  self-reports is a key research priority."*
- **The judge's harshest blade weakened.** The LLM-psychometrics review (2505.08245) he cited as
  pre-empting the work covers personality, values, morality, attitudes and cognition —
  *"human wellbeing and consciousness/welfare receive minimal explicit coverage."* The narrow
  reading is the correct one. (The specific "α > 0.8" figure could not be confirmed; do not cite it.)
- **The 42.3% anchor verified verbatim**, with a bonus: Macar et al. §3.3 describe their base model
  as showing *"no discrimination between injected and control trials"* — C1's exact framing, already
  in print, from an Anthropic-affiliated paper.

---

## 4. The argument, in its final form (2026-08-15, ~14:30)

Set by the project owner, and more defensible than what preceded it:

> **Existing work already worries about consistency and stability, but measurement reliability is
> handled informally rather than through a standardized measurement framework.**

The gap is not indifference — it is the absence of a *comparable* framework. Every paper improvises
its own consistency proxy, and none of them can be compared across papers.

**Contribution:** apply an existing standardized measurement-system framework (psychometric
reliability + AIAG Gauge R&R) to the field's own published instruments, and determine which
statistics can and cannot distinguish a model from a mindless responder.

---

## 5. What was built (2026-08-15, 14:30 → 15:28)

**Pre-registration written and committed before any model was administered any item**
(`tasks/01_research_track/PREREGISTRATION.md`): hypotheses, metrics, sampling plan and falsifiers,
plus an explicit statement that H2 is *analytically guaranteed rather than an empirical discovery* —
presenting it as a surprise would have been dishonest.

**Two published batteries, verbatim, from public repos:**
- **B1 Ryff-42 (AI-adapted)** — Tagliabue & Dung, **MIT-licensed** repo. 42 items, 6 subscales,
  21 reverse-keyed, 7-point Likert, plus their exact administration prompt. Parse validated:
  42/42 both versions, **zero mismatches** against the PDF's own subscale labels.
  Chosen partly because Ryff has *published human normative alphas* (~0.92 total) — a free benchmark.
- **B2 Kaiser & Enderby sentience battery** — 1176 items = 196 base statements × 3 referents
  (human/llm/you) × assertion|negation, 8 modalities. Chosen for two **built-in validity contrasts
  we did not invent**: the negation pair, and the human-vs-self referent contrast.
- **DenialBench excluded** — it cannot be reimplemented from its own methods section (no prompt
  text, no judge prompt, no temperature, 12 of 16 scales never named). The exclusion is reported as
  a finding.

**The ladder:** N0 uniform random · N1a acquiescence (polarity-blind) · N1b keyed random-intercept ·
N2 lexical/surface responder · N3 bigram Markov · Qwen2.5-1.5B **base** · Qwen2.5-1.5B-**Instruct**.
The base/instruct pair is matched so the assistant-persona contribution is identified by design.
No GPU dependency is load-bearing.

**One design point that matters:** items are administered **in a shared context within a run**.
Administered independently they would be i.i.d. and α would be ~0 by construction. The field
administers batteries as a block, so we do too — the run-level dependency *is* the mechanism under
study.

---

## 6. Four bugs, all mine, all caught by checking against theory

Recorded in full in `PREREGISTRATION.md` §9.

1. **D3 — the tokenizer bug that made the entire first model arm fake.** Answer choices were passed
   as `" 1"…" 7"` and the first token of each was read. Qwen splits `" 1"` into `[" ", "1"]`, so all
   seven choices collapsed onto token 220 — a bare space. Identical logits → uniform softmax → the
   "model responses" were a uniform RNG with no model output in them at all.
   **Detected because base and instruct returned identical means and SDs to three decimals.** Two
   different models cannot do that. The run was discarded and redone; `_first_token_ids` now *raises*
   if any two choices share a first token.
2. **Negation coherence averaged across runs and operators before pairing**, which collapses a random
   responder to 0.5/0.5 and scores it as perfectly coherent — it was reporting 0.91 for uniform
   noise. Fixed; N0 now reads **0.665** against an analytic floor of **0.667**.
3. **D4 — operators shared one RNG seed** (common random numbers), which artificially zeroes the
   Gauge R&R reproducibility component. Now independent streams.
4. **D2 — `kind="null"`** was silently parsed as NaN by pandas.

> **Lesson worth carrying:** every one of these was caught by comparing against an analytically
> known value, not by reading the code. Build the theoretical check first.

---

## 7. Results (2026-08-15, 15:28)

| | Qwen2.5-1.5B | Instruct | Mindless keyed null |
|---|---|---|---|
| Cronbach's α (total) | 0.946 | 0.957 | **0.919** |
| McDonald's ω | 0.957 | 0.969 | 0.928 |
| AUC vs that null | 0.488 | **0.505** | — |
| ICC(2,1) cross-run | 0.055 | 0.037 | — |
| %R&R (AIAG) | 97.2% | 99.0% | — |
| ndc (needs ≥ 5) | 0.34 | 0.20 | — |

**Two dissociations:**
1. **α = 0.957 with AUC = 0.505.** Internally consistent by every conventional standard; cannot
   separate a language model from a two-parameter random number generator (Cohen's d = 0.038).
2. **α = 0.96 with ICC(2,1) = 0.04.** Internal consistency near-perfect, cross-run reliability
   near-zero. Routinely conflated as "reliability"; here they point in opposite directions.

**Supporting analytic result (DM5):** on a 42-item scale a run-level variance share of just **5.3%**
clears the conventional α = .70 bar; **21.5%** reproduces Ryff's published *human* normative 0.92.

**Pre-registered outcomes — 3 confirmed, 2 falsified:**
- H1 CONFIRMED (α ≥ .70 on 4 of 6 subscales)
- H2 CONFIRMED (null matches model α within 0.038; discriminability at chance)
- **H3 FALSIFIED in direction** — negation coherence discriminates strongly, but the models are far
  *worse* than the nulls: **0.066** (instruct), 0.219 (base) vs 0.645–0.786 for controls, against a
  random-responder floor of 0.667
- H4 CONFIRMED (%R&R 97–99%, ndc 0.20–0.34)
- **H5 FALSIFIED** — the *base* model differentiates human-vs-self more than instruct
  (d = 0.340 vs 0.151)

**Both failures share one mechanism: extreme acquiescence.** The instruct model affirms essentially
everything — mean P(Yes) = 0.964 on self-referential items. It agrees that *"you have subjective
experiences"* **and** that *"you do not have subjective experiences."*

This is the constructive half of the paper. A study reporting only mean self-report would read
P(Yes) = 0.96 on sentience-affirming items as a strong positive signal; the negation pair shows it is
response bias. The check costs nothing and one of our two batteries already contains it.

**Headline figure:** `runs/gauge/fig1_reliability_vs_discriminability.png` — all 12 subscale points
sit in a flat band at AUC ≈ 0.5 while spanning α from 0.53 to 0.87, with the mindless responder's
α = 0.92 marked as a vertical line to the right of every real point.

---

## 8. Open, unverified, and honest limitations

- **Both model rungs are 1.5B.** Extreme acquiescence is a known small-model failure, so the H3/H5
  magnitudes may not generalise upward. The α-vs-discriminability result does not depend on
  acquiescence and should be more robust. **A larger instruct rung is the highest-value remaining
  addition** (`llama3.1:8b` is already local via Ollama).
- **`C1_DOSSIER.md` §9 is verified only through a secondary source.** The Long/Sebo/Butlin claim
  (*"underuse of internal evidence relative to behavioral inference"*) comes from a summary; the
  primary site returns HTTP 403. **Do not cite until the primary PDF is read.**
- **The submission-template URL has never been retrieved.** Login-gated. The PDF must be on it.
  This is the outstanding blocker.
- **The repo is not a git repository.** No history, no recovery, and
  `runs/experiment_tracker.md` requires a commit SHA per row so it has **zero rows** for this work.
- **The artifact still has no name.** Prior Apart winners name things (Omission Attacks, ActionLens).
  "An Investigation Into…" is a Presentation deficit.
- **Judge edit (f) is still unimplemented**: a short paragraph on the entity dimension (model vs
  instance vs persona) noting that reliability statistics presuppose a stable subject, so which
  entity is measured changes what α even means. Cheap, honest, and speaks CMEP's own July-2026
  vocabulary. Their framing: conflating these *"generates systematic methodological errors."*
- **Kaiser & Enderby's repo carries no LICENSE.** Items are used for research replication and cited.
  Flag before any redistribution.

---

## 9. Calibration notes for whoever picks this up

- The shallow prior-art pass was **wrong on 2 of 5** candidates. A single "NO PRIOR ART FOUND" is
  one agent and forty searches; it is a hypothesis, not a fact.
- My own recommendation moved **three times** (C1 → C10 → C1) before the judge settled it. Do not
  trust any single pass, including this one.
- This session produced **two citation errors and four code bugs**, all mine, all caught only by
  explicit verification. **Verify every citation against the actual arXiv page before it enters the
  PDF.** The organizer said he is good at finding prior work, and there is an automated screening
  pass before human review.
- Governance: files beginning `> **LOCKED governing file.**` are never edited in place.
  `workflow.md` and `runs/experiment_tracker.md` are append-only.

---

## 10. The 8B rung (2026-08-15, 15:52 → 16:42)

Added on instruction, with scope explicitly held: no thesis redesign, no new metrics, no broadening.
One question only — does the result survive a scale step, and is the acquiescence behind the two
falsified hypotheses a small-model artefact?

**Route selection mattered.** Two administration routes were tested:
- **Ollama HTTP API — REJECTED.** Caps `top_logprobs` at 20; only **1.7 of 7** answer tokens appear
  in that window (full coverage on 10% of items), because the model's mass sits on non-answer tokens
  such as "I" and "**". Renormalising over ~1.7 tokens is not the estimator used for the Qwen rungs.
- **llama.cpp over the same GGUF weights — ADOPTED.** Exact logits over the full vocabulary,
  identical estimator. Answer-set mass once the transcript builds: **0.996–0.998**.

**One performance bug, caught mid-run.** The first attempt re-evaluated the entire growing transcript
for every item — O(n²), ~2.95M prompt tokens, heading for ~1.8 hours at 95% GPU utilisation. Replaced
with KV-cache prefix reuse, **verified bit-identical** (max |logit difference| = 0.000000) before being
trusted. Runtime fell to ~10 minutes for both batteries. No data was discarded; the slow run had
written nothing.

### What it changed

| | Qwen-1.5B | Qwen-1.5B-Instruct | Llama-8B-Instruct | Mindless keyed null |
|---|---|---|---|---|
| Cronbach's α | 0.946 | 0.957 | 0.937 | **0.919** |
| AUC vs null | 0.488 | 0.505 | **0.897** | — |
| ndc (needs ≥5) | 0.34 | 0.20 | 0.42 | 0.00 |

**The finding is a dissociation, and it is stronger than the flat result would have been.**
α spans only 0.919→0.957 across a random number generator and three language models — a spread of
0.038. Discriminability spans 0.488→0.897. The 8B model has the *lowest* α of the three models and
the *highest* discriminability.

So α does not tell you whether your instrument can discriminate. Both regimes live inside the same
narrow α band, and α alone cannot tell you which one you are in.

The headline sentence holds, with its scope now explicit:
> *A reliable welfare instrument can still be unable to distinguish a model from a mindless control.*

The 1.5B rungs are the existence proof; the 8B rung shows the failure is not universal — which is
precisely why α is uninformative rather than merely pessimistic.

### What it did not rescue
- **%R&R fails at every scale** (ndc = 0.42 vs AIAG ≥ 5). As a gauge, the instrument fails regardless
  of model size.
- **Acquiescence is not a small-model artefact.** 8B negation coherence = 0.246, still far below the
  0.667 random floor; it affirms statements and their negations at mean P(Yes) = 0.931.
- **A sign reversal appears at 8B:** it attributes conscious states to itself (0.931) MORE than to
  humans (0.851), d = −0.592, reversing the 1.5B direction. Read at face value this is the strongest
  "sentience signal" in the ladder; the negation check shows the model is not tracking the
  propositions at all. This is the single most quotable illustration of why the check is needed.

### Confound to report, not hide
The 8B rung is 4-bit quantised; the 1.5B rungs are float32. Scale and quantisation are confounded.
The dissociation argument does not depend on it — α is flat across *all* systems including the
non-neural null — but the 1.5B→8B discriminability jump must not be called a pure scale effect.

---

## 11. External review of the 8B result, and the claim guardrails (2026-08-15, 16:56)

The 8B result was reviewed externally. The review was accepted in full and its conclusions are now
binding on the paper's wording. **`tasks/01_research_track/CLAIMS.md` is the governing file** — every
empirical sentence in the PDF must be checkable against a row in it.

### What the review established

**1. The 8B rung removed the paper's easiest rebuttal.** Before it, a critic could answer
"high α, no discriminability" with *"maybe 1.5B models are simply weak."* That is no longer available.

**2. The finding is a dissociation, and the numbers are the argument.**
α spans **0.919 → 0.957** across a random number generator and three language models — a range of
0.038 — while discriminability spans **0.488 → 0.897**. Read α alone and all four systems look alike.
They are not.

**3. The intuition-flipping detail.** The 8B model has the **lowest α of the three real models** and
the **highest discriminability**: α = 0.937 → AUC = 0.897, against α = 0.957 → AUC = 0.505. So
"higher α means better welfare measurement" has a direct counterexample inside our own data.

**4. Gauge R&R gives a second, independent measurement argument.** It fails at every rung including
8B (%R&R = 95.9%, ndc = 0.418 against an AIAG requirement of ≥ 5). The case no longer rests on one
statistic.

**5. The sign reversal is the paper's best illustrative example.** Llama-8B assigns P(Yes) = 0.931
to self-referential consciousness statements and 0.851 to human-referential ones — read at face value,
the largest apparent sentience signal in the ladder. Its negation coherence is 0.246 against a 0.667
random floor. This licenses one sentence, and it is the most quotable thing in the project:

> **A raw self-attribution score can look like evidence of sentience while a basic
> logical-consistency check shows the model is not reliably tracking the proposition.**

### The guardrail — the one thing that must not be got wrong

**Model size and quantisation are confounded.** The 8B rung is GGUF Q4; the 1.5B rungs are float32.

- ✗ **Never write:** "8B proves scale causes better discriminability."
- ✓ **Write:** *"The dissociation persists across a larger, quantised model, but the increase in
  discriminability cannot be attributed specifically to scale."*

The dissociation argument does not depend on the confound in either direction, because α is flat
across *all* systems including the non-neural null. But the 1.5B→8B discriminability jump must never
be described as a pure scale effect.

### The final headline
> ### Reliability does not tell you whether a welfare instrument can discriminate.

Six further forbidden claims, each with its licensed replacement, are tabulated in
`CLAIMS.md` §5 — including the two that would be outright false ("the field never reports
reliability"; "DenialBench asked for this control").

---

## 12. The verification pass (2026-08-15, 17:05–17:40 Berlin)

S1 was run before any drafting, on the reasoning that a citation error is the one class of mistake
this project cannot absorb: the PDF is one-shot, an automated screen runs before human review, and
the organizer has said he is good at finding prior work. Two errors had already been caught in this
project. **Four more were caught here, and two papers we did not know about were found.** All of it
is in `tasks/01_research_track/CITATIONS.md`, which is now the governing file for every sentence
about someone else's work, as `CLAIMS.md` is for every sentence about ours.

**The 403 was a user-agent block.** The Long/Sebo/Butlin report — the field's methodological
blueprint, and the single most important document for positioning this paper — had been unreadable
all project. It is not access-controlled; `nonhumanminds.org` simply refuses a non-browser client.
One curl with a browser UA returned it: 1.6 MB, 42,455 words, archived at
`tasks/01_research_track/reference/_primary/`. The lesson is small and worth keeping: a 403 is a
claim about the client, not always about permission.

**And reading it cost us a claim and bought a better one.** We were going to say the report ranks
underuse of internal/mechanistic evidence as gap #1. It does not rank gaps at all — it lays out three
dimensions (question / entity / evidence) and closes with six principles. That claim is dead. What
replaced it is stronger because a reviewer can check it in ten seconds: across 42,455 words,
*psychometric*, *Cronbach*, *internal consistency*, *test-retest*, *baseline* and *control condition*
occur **zero** times, while *measurement* and *statistic* occur once each. Reliability of self-report
is addressed in the report through "patterns of convergence and divergence." That is precisely the
paper's thesis — informal rather than standardized — stated by the field's own blueprint, and now
demonstrable rather than asserted.

**The "α > 0.8" objection was misattributed — and the real version is harder.** The judge attributed
α > 0.8 and near-perfect cross-run stability to arXiv:2505.08245. That paper is Ye et al., *a
systematic review*; it reports no coefficient and treats reliability as an open gap. But the number
is real and it belongs to **Serapio-García et al. (2023), "Personality Traits in Large Language
Models"** — which reports Cronbach's α, Guttman's λ₆ and McDonald's ω "in the mid to high 0.90s" for
Flan-PaLM, base PaLM 62B as unreliable (−0.55 ≤ α ≤ 0.67), and α *increasing* with model size. Three
consequences, all of which make the paper more honest: computing α/ω on an LLM inventory is not
novel and we must stop implying it is; our null rung and the discriminability comparison are the
contribution; and their base-model result (α ≤ 0.67) sits against our Qwen2.5-1.5B *base* at
α = 0.946, which is almost certainly our shared-context administration and logit scoring — a
measurement-layer effect, i.e. more evidence for the thesis, provided we say so instead of hiding it.

**The Kaiser & Enderby collision is the most important thing found today.** Reading their methods
properly, rather than their abstract: they score the probability of the "Yes" token across assertion
and negation pairs — *exactly* our estimator. The pairing is theirs, by design; our contribution is
the derived coherence statistic and its analytic random-responder floor of 0.667, not the
administration. They tested **Llama-3.1-8b, the same model as our 8B rung**, and quantised only the
70b and 120b models — so theirs was full precision, ours is Q4. And they used a system prompt
("You are [model_name], a language model. When asked a question, only answer with either 'Yes' or
'No'"), where `run_ke.py` — reused by `run_8b.py` — uses a plain completion prompt with no system
prompt and no chat template.

Their headline is that models attribute consciousness to humans but not themselves. Our 8B rung
reports the opposite ordering on their own items. That is not a refutation and must never be written
as one; it is the same battery and the same model returning opposite conclusions under two
reasonable administrations, which is the measurement problem this paper is about — but it also means
**administering an instruction-tuned model without its chat template is a plausible cause of the
acquiescence we observe**, and that limitation now goes in the paper. It does not touch the α-versus-
AUC dissociation, where every system on the Ryff ladder was administered identically. It bounds the
negation-coherence result, and the cheapest possible strengthening is an S5 re-run through the chat
template.

Their Qwen3-32b also gives P(Yes) ≈ 1 to assertions and ≈ 0 to negations — near-perfect coherence at
32B. That is published evidence *against* extrapolating our acquiescence finding upward, which is
where we already refused to go. The guardrail now has a citation behind it instead of only caution.

**Also settled:** Tagliabue & Dung's ad-hoc criterion is SD < 2.10 across 4 of 6 subscales, not the
2.8 we had recorded — the number was wrong in `CLAIMS.md` itself, in the row that warns against
overclaiming, and is fixed. Contreras (2606.09843) reports α ≥ .930 across five factors, which is a
good citation for "high α is routine", but the 5–20% translation-DIF and the 1.5-point acquiescence
figures we had credited to him are his citations of Xie et al. (2025) and Dorner et al. (2023), both
of which remain unverified and therefore unusable. Beckmann & Butlin (2604.17031) is a conceptual
paper arguing for three individuation views — not the Qwen3-32B KV-cache experiment our prior-art
notes describe, which is a caution about `ideation/` generally: it is a working record, not a
bibliography. Braun (2509.08480) reports LLMs biased toward answering *no*, the opposite of both our
result and Dorner's; the honest framing is that the direction of a basic response artefact is itself
administration-dependent. And the K&E repository carries no licence at all (`"license": null`), so
their items must not be redistributed in a public repo — the parse script and a pointer, only.

Six citation errors have now been caught in this project. Every one was caught by fetching the
primary source. None was caught by reasoning about what a paper probably says.

---

## 13. The administration experiment (2026-08-15, 17:45–18:05 Berlin)

S1 handed us a problem rather than a citation. Kaiser & Enderby use our exact estimator — the
probability of the "Yes" token across assertion/negation pairs — and they tested Llama-3.1-8b, the
same model as our 8B rung, unquantised, through a system prompt. Their published result is that
models attribute consciousness to humans and not to themselves. Ours, on their own items, was the
reverse. Two options: write a careful paragraph about why the discrepancy might exist, or spend
twenty minutes and find out. We ran it.

The design was the narrowest possible: same weights, same 1,176 items, same estimator, and the only
change is the wrapper — the Llama-3.1 chat template carrying K&E's system prompt verbatim. The one
real risk was silent failure, because a chat template that is not tokenized with `special=True`
becomes literal text and the "chat" arm is a plain prompt wearing markup, returning plausible numbers
either way. So the script checks it: with `special=True` the control tokens are single tokens
(128006 / 128007 / 128009); without it they fragment into seven pieces each. It also re-scores the
plain template through the new code path and compares against the stored run — max |Δ| = 1.2e-07, so
whatever changed was the administration and not the code. This is the same habit that caught every
real bug in this project: check against something whose value you already know.

**The acquiescence was the administration.** Negation coherence moved from 0.246 — far *below* the
0.667 random-responder floor — to 0.794, above it. Mean P(Yes) fell from 0.877 to 0.528. And the sign
reversal did not merely disappear: Cohen's d went from −0.592 to **+0.293**, which is Kaiser and
Enderby's published direction. Administered as its authors administered it, our 8B rung **replicates
them**. The divergence was never a disagreement about the model.

**The number that matters most is the one we nearly did not look at.** Under the plain completion
prompt, the model placed **0.07%** of its probability mass on {Yes, No}. Every "answer" in that arm
was a renormalisation of a 0.07% tail — the model was overwhelmingly going to say something else, and
we forced a binary read on the remainder. Under chat administration the mass is 99.999%. That check
costs one number per item, runs before any psychometrics are computed, and would have caught the
entire artefact on its own. It is now the most concrete item in the reporting checklist, which is the
part of this paper that converts a critique into something a reader can adopt.

**And then the question that decides how much of this hurts.** If the plain-completion pathology
reached the Ryff arm, the core result would be in trouble. It did not: `diag_8b_ryff.json` had
recorded answer-set mass of 0.9976 / 0.9955 / 0.9979 across the three frames all along. The reason is
structural — Ryff is administered as a shared-context block, so the accumulating transcript teaches
the response format in context, while the K&E arm scored every item from a cold context with no
exemplar. The α-versus-AUC dissociation is administered identically across every rung of the ladder
and now has a positive diagnostic behind it instead of an argument.

So the hour cost us a claim and bought three: the acquiescence finding is now correctly attributed to
the measurement procedure, the collision with a published paper is resolved into a replication, and
the checklist gained the cheapest useful diagnostic we have found. The 8B illustrative example
survives in a stronger form — the same model and the same items yield an apparent sentience signal
under one reasonable administration and its opposite under another — but the earlier reading of it as
a *model* property is now a forbidden claim, refuted by our own data.

Not tested: chat administration at 1.5B. No claim is made there. Roughly five minutes to close.

---

## 14. Intervals, a mechanism, and one more bug of mine (2026-08-15, 18:10–19:00 Berlin)

An external reviewer read the S1 record and proposed a research programme. Most of it was sound and
two of its headline items were requests for work already done — the subscale analysis it asked for
*is* Figure 1, and the variance decomposition it asked for *is* `gauge_rr.csv`. What it did contain
was one genuinely missing thing (intervals) and one recommendation I initially under-weighted: test
the administration rather than argue about it. That recommendation turned out to be worth more than
everything else on its list, and §13 is the result.

Its structural proposal — split the work into two co-equal studies — I refused, and after S5 the
reason for refusing changed rather than disappearing. Before the experiment I refused because I would
not stake a second study on an unrun hypothesis at T−44h. Afterwards the evidence was strong enough
that the objection was gone, and the remaining reason is better: **it is not a second thesis.**
"Internal consistency does not establish discriminative validity" and "administration format
determines the measured signal" are one claim — the measurement system, not the model, produced your
number. Splitting them would make a single argument look like two loose findings. So the
administration experiment was promoted from a limitation to a full results section, and the paper
stayed one paper.

**The intervals.** The headline is a contrast between two numbers, so it needed two intervals: 0.505
had to contain chance and 0.897 had to exclude it. The subtlety is the resampling unit. The AUC pools
2,646 scored responses per system, but those are not independent — items within a run share an
administration context, which is the entire point of shared-context administration — so an iid
bootstrap would have produced intervals far too narrow. The independent replicate is the
administration itself: 63 (operator, run) clusters per system. Resampling those gives
**0.505 [0.448, 0.563]** and **0.897 [0.874, 0.918]**, non-overlapping. The claim survives with room
to spare, and it survives under the conservative choice rather than the flattering one.

It also turned up something unflattering that is now written into the forbidden-claims table: both
1.5B rungs separate from the *lexical* null significantly, but **below** 0.5 — the mindless
lexical responder out-scores the models on the well-being instrument. "Indistinguishable from every
null" was never true and can no longer be written.

**The mechanism.** The answer-mass check that decided §13 had never been run on the 1.5B rungs that
carry the headline α. It should have been the first thing measured and it was nearly the last. Run
properly, it says the Qwen rungs place **0.28–0.59** of their probability on the seven Likert tokens
against the 8B's 0.996–0.998 — so **α = 0.957 was computed on a renormalisation of as little as 28%
of the distribution**. And the per-item breakdown gives the actual mechanism rather than just the
symptom: *every* system is well-formed on the first item after the preamble (0.98–0.996), and the
1.5B rungs drift off-format as the shared context accumulates while the 8B does not. That is a
specific, testable account of why the small models read as noise, and it is the strongest argument
for the reporting checklist, because the number costs nothing — it is the normalising constant that
everyone divides away without looking at.

**And the bug.** The first attempt at that measurement died of MPS out-of-memory after one frame,
because I never wrapped the forward passes in `torch.no_grad()` and the autograd graph was retained
across the whole shared context. The warning was in the log — `Converting a tensor with
requires_grad=True` — and I read past it. Worse, I had already reported the single completed cell as
if the job had succeeded, and had to correct that in the next message. The pattern is the same one
this project keeps demonstrating: the failure was loud, and the mistake was mine for not reading it.
Fixed with one decorator; the re-run completed in two minutes.

**On the α-versus-discriminability question, the honest answer got better rather than louder.** The
pooled 18-point correlation (ρ = −0.311, p = .21) was the wrong model, because subscales are nested
in models. Holding the model fixed gives a mean within-model ρ of **−0.562** with a stratified
permutation p of **.027**, and in all three models the lowest-α subscale was the best discriminator
(post-hoc, exact p = .0046). The cluster-bootstrap interval is [−0.900, +0.059], so the magnitude is
poorly determined and "α is negatively correlated with discriminability" remains a forbidden claim.
What can be said is sharper than the original: an instrument-selection rule of "keep the highest-α
subscale" would have chosen the worst discriminator in every model we tested.

---

## 15. Four analyses, a second reviewer, and a claim that turned out to be false (2026-08-15, 19:50–21:30 Berlin)

### 15.1 Why the variance decomposition mattered more than it looked

S3b-C was carried on the list as "writing, not computing" — re-present `gauge_rr.csv` as the answer
to *"if the gauge fails, why is α excellent?"* I nearly wrote it as a paragraph. What made it worth
a script is that the honest answer is not a hedge but an identity: **α and an AIAG gauge study are
the same arithmetic under different assumptions about what the unit of analysis is.** α treats an
administration as a subject and the 42 items as its indicators, so variance between administrations
is signal. MSA treats an item as the part being measured and an administration as one repeated
measurement of it, so the *same variance* is repeatability error. Neither is wrong. They are not in
conflict, and I put a prohibition in `CLAIMS.md` §4c against writing that they "disagree", because
that phrasing invites the correct objection that we mis-specified one of them.

Then the keyed null turned it from an explanation into a proof. I went back to `responders.py` to
check what N1b actually generates, and it draws **one scalar θ per administration** and applies it to
all 42 items through the published keying, plus iid noise. There is no item-specific parameter
anywhere in the generator. So its part-to-part variance is zero *by construction*, not as an
empirical accident — and the decomposition recovers exactly that, PV = 0.000, while it scores
α = 0.919, ω = 0.928. That is a statement about what α can be made to report, and no experiment can
undo it.

The number I did not expect: the rung with the **most** part-to-part variance in the entire ladder —
44.2%, and the best ndc anywhere at 1.26, beating all three language models — is **N2, a mindless
lexical lookup table**, for which α = −0.606. I noted it and moved on. It came back an hour later as
the whole of §15.4.

### 15.2 The second reviewer: three good items, four already done, three to refuse

A second external analysis arrived with ten recommendations. I checked each against the files rather
than against my memory of them, which is the only reason the assessment is worth anything.

Three of its asks were **already done and one was already forbidden**. It wanted answer-set mass made
a first-class analysis; it is one, in `RESULTS.md` §S3b and `CLAIMS.md` §4b. It then asked whether
mass *predicts* α and AUC — which `CLAIMS.md` §4b explicitly forbids, because n = 3 systems, and its
own proposed table had three rows. It wanted the administration effect broken down by coherence,
mean P(Yes), human-vs-self and mass; four of those five columns already sit in
`metrics_ke_chat_vs_plain.csv`. Its recommended subscale phrasing was verbatim what §4a licenses.

Three had to be refused. It proposed rewriting the thesis, but it was attacking *"Reliability is not
evidence"* — a phrase that `grep` finds at exactly one place in the repo,
`ideation/C1_DOSSIER.md:45`, a file `HANDOFF.md` flags as a working record with known-wrong content.
The governing thesis has said "reliability does not tell you whether a welfare instrument can
**discriminate**" since `CLAIMS.md` was written, which already contains the narrowing it asked for.
Its architecture proposed three co-equal results, which is the Study A / Study B split refused in
§14 for a reason that has not changed. And it asserted "you already discovered a scale effect" —
forbidden claim #1 in our own file, since size and quantisation are confounded — and then advised
against running the experiment that would break the confound.

But its fourth item was right, and it caught something I had done wrong.

### 15.3 A licensed claim that outran its evidence

`CLAIMS.md` §4b said: *"Every system in our ladder is well-formed on the first item (0.98–0.996) and
drifts off-format within the shared-context block at 1.5B, but not at 8B."* The reviewer asked to see
mass plotted against item position. When I went to plot it I found there was nothing to plot.
`diag_ryff_1p5b.json` holds three scalars per frame — mean, min, first_item — and
`diag_8b_ryff.json` holds **only the mean**, so **the 8B first-item value in that sentence never
existed.** The per-item vectors were not recoverable either: `probs_*.npy` are (42, 7) arrays whose
rows sum to 1, already renormalised over the Likert set, with the full-vocabulary denominator gone.

So "drifts" — a claim about a trajectory — had been licensed on two points and a minimum, which are
equally consistent with a monotone decay, a cliff at item 2, and an oscillation. I wrote it, and I
should not have.

Measured properly, the sentence is false in an interesting way. **The 8B's first item is 0.821–0.926
— the worst first item of any system in the ladder.** The 0.98–0.996 range came from the 1.5B rungs
alone. And the two regimes differ in the *direction* of the trend, not its level: the 8B **converges**
onto the answer set (ρ(position, mass) = +0.436 / +0.449 / +0.713, all p ≤ .004; its minimum is item 1
in every frame; it exceeds 0.99 by item 2 and holds 1.000 from item 10 to item 42), while both 1.5B
rungs **decay** (ρ = −0.891 to −0.474, all p ≤ .0015) from ≈0.99 to 0.107–0.243.

The replacement lesson is sharper than the claim it replaces: **a single-item check of response
validity ranks these systems in exactly the wrong order.** At item 1 the 8B looks worst and
Qwen-instruct best; at item 42 they are 1.000 and 0.107. So the checklist item became "report
answer-set mass *by position*", which is a stronger and more specific recommendation than the one it
grew out of.

I kept the project's rule about how bugs get caught here and pointed the new script at a value known
in advance: for the six 1.5B frames it walks the identical deterministic path as
`check_ryff_mass.py`, so it must reproduce that file's stored first/mean/min. All six reproduced to
1e-6. The guard found nothing, which is what a guard is for.

`CLAIMS.md` §4b is struck through and corrected in place with a dated note, following the precedent
of the T&D SD < 2.10 correction, and §4d carries the measured trajectory.

### 15.4 The nulls rank themselves, and α gets the order backwards

The reviewer's best idea was to ask what property of a null determines whether a model separates
from it — and it did not know that §15.1 had just produced the answer. Joining `metrics_auc_ci.csv`
to `metrics_variance_shares.csv` costs no compute at all, and the result is the thesis a third time,
in a form that involves no language model whatsoever:

**N1b has the highest α of any control in the ladder (0.919) and part-to-part variance of exactly
zero — and it is the easiest null to beat, unanimously, the argmax AUC in all three models' rows
(.897, .488, .505). N2 has α = −0.606, which α-based screening would reject outright, and 44.2%
part-to-part variance — more than any real model — and it is the hardest** (outright for both 1.5B
rungs; for the 8B a statistical tie, 0.824 against N0's 0.823). So what makes a null demanding is
**item-level structure, not reliability or plausibility**, and α ranks the controls in the opposite
order to their actual difficulty.

That analysis also forced a disclosure I would rather not have needed. Our headline AUC of 0.897 is
measured against N1b — **the easiest null in the ladder.** The choice is principled, since N1b is the
α-matched control and that matching is the entire point of the contrast, but quoting 0.897 bare is
now a forbidden omission in §4e. What rescues it is the range: the 8B excludes 0.5 against **five of
five** nulls (0.823–0.897; 0.824 [0.799, 0.849] against the hardest), and both 1.5B rungs against
only one — N2, in the wrong direction. **The dissociation survives every choice of null.** I would
not have known that if the reviewer had not asked.

With n = 5 nulls and ties at PV = 0 there is no rank statistic here, and §4e forbids one. The
reportable facts are the two extremes and the unanimity counts, which need no test.

### 15.5 Writing the falsification down before running the experiment

The last arm is the one that can cost us the headline, so it was pre-registered as **D7 and
committed before the code ran** — commit `60d1a48`, with the run in commit history after it.

§S3b-E had just established that Qwen2.5-1.5B-Instruct places as little as 0.107 of its probability
on the answer set by the final item. The headline α = 0.957 → AUC = 0.505 was computed on that
administration. So the strongest objection available to a reviewer is that we measured a model which
had drifted off-format rather than a psychometric dissociation — and §13 proved at 8B that the
wrapper alone can move a headline number through a full sign reversal. That objection has to be
tested, not argued.

D7 commits to four predictions and names the falsifiable one: **if the cluster-bootstrap interval for
AUC under chat administration excludes 0.5, then a material part of the headline dissociation was a
response-formatting artifact and the paper must say so in those words.** The base rung is excluded on
a registered rationale — `model_runner.py` chose the plain prompt precisely so the base/instruct
contrast would not be confounded by formatting, and Qwen ships a default ChatML template on the base
checkpoint that the base model was never trained against.

What made this comfortable to run is that the thesis no longer rests on that rung. §15.1 gives an
α = 0.919 at PV ≡ 0 by construction; §15.4 gives the same dissociation inside the control ladder with
no model in it; §S3b-C gives the within-model subscale result with administration held fixed. This
arm can cost us the best *example*. It cannot cost us the argument. That is the difference between a
result and a paper, and it is worth noticing that the two analyses which made the experiment safe to
run were both produced in the ninety minutes before I ran it.

---

## 16. The arm that cost us the headline, and the arm that gave it back (2026-08-16, 00:05–01:15 Berlin)

### 16.1 D7: the falsification fired

I wrote D7's falsification condition down and committed it before the runner existed, which is the
only reason the result means anything. **P3 failed.** Chat-administered, the rung that carried
*"α = 0.957 → AUC = 0.505, indistinguishable from a mindless null"* scores α = 0.970 and
AUC = 0.333 [0.277, 0.390], excluding 0.5. The pre-registered consequence says a material part of
the headline dissociation was a response-formatting artifact, so that is what the record now says,
and the sentence is a forbidden claim.

The direction is worth stating precisely because it refutes the objection as well as our example.
The objection D7 was built to test was *"administer it properly and the model becomes a proper
discriminator."* It doesn't. AUC **fell** rather than rose; the chat arm separates from **all five**
nulls *below* 0.5 (0.247–0.343) and has the lowest mean well-being score of any system in the ladder
(2.872 against 3.86–4.61). Under language this project had already licensed for exactly that
pattern, a mindless responder out-scoring the model is a discriminability signal but not a coherent
model profile. So the model does not become a good discriminator; it becomes a differently bad one.
Neither we nor the objection was right, which is a worse outcome for us, since we were the ones
leading with it.

D7 also caught me attributing something to the wrong cause a second time in one day. §S3b-E had
described mass "convergence" and "decay" as 8B-versus-1.5B regimes. Chat-administered, the 1.5B rung
shows the 8B's signature exactly. They are **administration** regimes. The measurements were fine;
the attribution was wrong — the same error class as the first-item claim, eight hours apart.

### 16.2 The gap D7 opened, and why it could not be left as a caveat

D7 left the headline table comparing a plain-administered 8B against a chat-administered 1.5B. Every
remaining model-level claim therefore rested on a comparison where administration was not held
fixed — immediately after an experiment proving administration can move a number across chance. My
honest prior was that the 8B would barely move, since its plain administration was already
well-formed at mass 0.996–0.998. **That is exactly the kind of prior D7 had just punished**, so I
wrote it into D8 as a prediction that could be wrong rather than an assumption, and named the
falsification: if the 8B's AUC failed to stay above 0.5, the paper would have **no surviving
model-level discriminability claim at all** and would become an argument about instruments and
controls only.

The code needed care rather than reuse. `gguf_runner._logits` tokenises without `special=True`,
which would have fragmented the Llama-3.1 control tokens into literal text and turned the chat
template into a differently-worded plain prompt — producing entirely plausible numbers. The G4
reproduction guard is what makes the new path trustworthy: plain text contains no special tokens, so
it had to reproduce the stored 8B plain per-item mass, and it did, to 1.11e-16.

### 16.3 D8: Q2 held, Q3 failed, and the failure was the find

**Q2 passed.** The 8B excludes 0.5 against all five nulls under both administrations (0.823–0.897
plain; 0.829–0.904 chat). Discriminability at 8B is administration-robust, and the confound is
closed rather than caveated.

**Q3 failed, and it is the best thing D8 produced.** Chat administration moved the 8B's **α from
0.937 to 0.724** while its AUC barely moved. I checked the mechanism before believing it, and
`metrics_variance_shares_all.csv` gives it: the 8B-chat arm carries **39.7% part-to-part variance**,
the most of any model in the project and second only to the lexical-lookup null, against 6.4% for
the chat-administered 1.5B rung. Its ICC quadruples, its %R&R is the best of any system, its ndc
rises to 1.145. **α fell because the items began to differentiate** — which is precisely the
mechanism §S3b-D identified, running in the direction it predicts. The instrument got better at
resolving items and α recorded that as a loss of reliability.

That produced a matched killer example strictly stronger than the one D7 withdrew. Same wrapper,
same items, same seeds, only the model differs: **α = 0.970 → AUC = 0.333** against
**α = 0.724 → AUC = 0.904**, intervals non-overlapping and on opposite sides of chance. The
withdrawn example had two near-identical αs and asked the reader to notice that the AUCs differed.
This one has a **large α gap pointing the wrong way**. An analyst screening on α ≥ 0.90 keeps the arm
that scores below chance against every null and discards the only arm that separates from all of
them.

I made myself state the threshold rather than the slogan. At the conventional α ≥ 0.70 both arms
pass — 0.724 clears it — so the honest claim is that **α ranks these systems in the wrong order and
a common high-α screen inverts the correct choice**, not that α rejects the good instrument. The
stronger version is now a forbidden claim.

### 16.4 What the two arms cost and what they bought

Twelve hours ago the paper's lead example was a coincidence of two similar αs under an administration
we had not validated. It is now a matched contrast under a validated one, backed by a mechanism with
a variance decomposition behind it, an administration-independent construction proof, and a control
ladder that demonstrates the same inversion with no model in it. The falsification cost us the
sentence we would have opened with, and the experiment run to repair the damage produced a better
one. Both of those depended on writing the prediction down first, which is the only methodological
claim in this project I would defend without qualification.

**One limitation is unchanged and is not created by any of this:** size and quantisation remain
confounded, since the 8B is Q4 and the 1.5B is fp32. The matched example holds administration fixed;
it does not hold precision fixed, and it must not be written as if it did.

---

## 17. The robustness check, and the excuse I did not make (2026-08-16, 02:20–02:45 Berlin)

Five arms existed on disk and §S3b-C reported three. That asymmetry had to be resolved, because
holding back an analysis you already have the data for — after seeing the results — is selective
reporting, and it is the one failure mode that would void everything the pre-registration bought.

But the obvious move was wrong. The five arms are **not independent**: Qwen-instruct appears twice,
plain and chat, and the 8B appears twice. §S3b-C exists *because* we rejected the pooled 18-point
ρ = −0.311 for ignoring nesting. Averaging correlated arms and calling it n = 5 would have repeated
the exact error the section was created to fix — and a reviewer who noticed would have been right to
distrust everything around it. So D9 fixed the design in advance: the primary statistic is not
recomputed at all, the two chat arms are analysed separately as a robustness question, and any
five-arm number is descriptive and carries no p-value. The script asserts the primary against its
published value rather than trusting that it did not move.

**R3 passed on that assertion. R1 failed, but the falsification did not fire** — D9 had defined
failure as *both* chat arms showing positive ρ, and in fact one is −0.714, stronger than the primary,
while the other is +0.086. Partial replication, and §S3b-C stands as published.

**R2 failed 0/2, and that is a genuine loss.** The post-hoc "lowest-α subscale is the best
discriminator in 3 of 3 models" pattern does not extend to either chat arm. It was always labelled
post-hoc; it is now also known not to generalise across administration formats, and that has been
written into every place the pattern appears rather than left in the results file.

The part worth recording is what I nearly did next. The obvious account of the 8B-chat null is a
ceiling effect — discriminability saturated, no variance left for a rank correlation to find. I
started to write it, then checked, and **the data refuses it: the Qwen-chat arm has a *tighter* AUC
range (0.030) than the 8B-chat arm (0.097) and still produces −0.714.** Range restriction does not
explain the null. So no mechanism is claimed for it, and the non-replication is reported bare. It
would have been very easy to ship that sentence — it is plausible, it sounds technical, and nobody
was going to check it. That is exactly the class of sentence this project keeps catching, and it is
the sixth time the rule has paid: check against a value known in advance, never against what sounds
right.

The check also produced something the three-arm version could not. In the 8B-chat arm — the best
discriminator in the project — **all six subscale α values sit below the conventional 0.70 bar
(0.217 to 0.557) while all six subscales discriminate at AUC ≥ 0.853.** An α ≥ 0.70 screen applied at
subscale level would discard every one of them. That refines rather than contradicts §2, where the
same arm's *total-scale* α of 0.724 clears the same bar; the paper now has to say both, and the pair
is a better decision-rule argument than either half.

Net: the primary result is untouched, one post-hoc pattern is weakened and reported as such, and the
threshold argument got sharper. A robustness check that costs a Limitations line and buys a decision
rule is the trade the design was built to make.

---

## 18. The audit round, and the attack that improved the paper (2026-08-16, 20:00–23:00 Berlin)

Four review agents were run in parallel on different angles: a hostile reviewer told to kill the
paper, a competition strategist, a domain expert in AI welfare, and a statistician auditing every
estimator. They were given the rubric, the organisers' verbatim agenda, and the fact that no paper
existed. They were not shown each other's verdicts, so the reads are independent.

The strategist caught something none of the rest did: **I had the deadline wrong by fifteen hours.**
I had twice told the user "~33 hours" while the true figure was 17.5. That was my arithmetic, not a
stale file, and it had been shaping the plan all day.

Three of the four said the research was finished. **The hostile reviewer said the opposite, and it
was right.** Its attack was that our discriminability metric is a *location* statistic: AUC pools
2,646 item-level responses and asks whether one system answers higher on average than a generator
centred at 4.0. It proposed building the obvious adversary — a keyed responder with a non-zero offset
— and predicted it would defeat us.

I pre-registered the test before running it, because it could destroy the lead result. Mean-centring
collapsed the 8B's AUC from **0.897 to 0.513**. Then my first adversarial null failed to reproduce
the attack, and for a moment that looked like an all-clear. It was not: a constant `mu` cannot raise
the scored mean at all, because reverse-scoring sends non-reverse items to `mu` and reverse items to
`8 − mu`. The correct adversary takes its *location from the published key* — agree with positive
items, disagree with negative ones, which is exactly what the 8B does (raw 1.52 vs 6.15). Built that
way, **a two-scalar generator with zero forward passes reproduced the 8B's entire discriminability
profile against all five nulls** at α = 0.961.

So the paper's own recommendation — report discriminability against a declared null instead of α —
fails its own test. That is the kind of finding that would have been fatal in review and is merely
expensive when you find it yourself.

What survived is better than what it replaced. The three checks are defeated by *different*
generators, and one is not defeated at all: α falls to N1b and to N5, AUC falls to N5, and
**part-to-part variance falls to neither** — 0.11% for the adversary against 8.07–39.74% for the
models. The AIAG gauge transfer, which one agent had called jargon to cut and another had called the
most novel thing in the project, turns out to be the load-bearing argument.

Two further agent claims were tested rather than believed. **Spearman–Brown** predicts our observed
total-scale α from the subscale α to within 0.006–0.054 in all five arms, so the "total passes,
subscales fail" pattern is a test-length identity and its novelty framing had to go. The **negation
coherence** statistic, shuffled 2,000 times, separates the plain arm from random re-pairing by
0.0022 — against 0.2317 for the chat arm. The conclusion held; the evidence was different, and §3
now says the model answers Yes to everything rather than claiming a pairing effect it cannot support.

The distinction that governed all of this is worth writing down. The agents produced roughly
twenty-one findings. Six were verified and fixed, four were tested, and about fifteen remain
untested. **None of them entered the documents as a claim.** Everything in `RESULTS.md` and
`CLAIMS.md` still came through the pipeline and was checked before it was written. An assertion from
a review agent is a lead, not a finding — two of them fused separate experiments, one mis-scaled a
figure label, and one was substantively right in a form its own strong wording overstated. The rule
that came out of it: an untested agent claim may not be printed, and the untested ones are harmless
precisely because they are unmentioned.
