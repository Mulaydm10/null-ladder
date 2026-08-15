# C1 — COMPLETE DOSSIER + EXPERIMENT PLAN
> Written 2026-08-15. Consolidates everything generated on C1 this session.
> NOT a locked file. This is the working plan of record for the chosen project.

---

# 0. STATUS

**Selected candidate.** Only PASS out of three judged (C6 FAIL, C9 FAIL).
Judge predicted: Impact 3 (→4 reframed) / Execution 4 / Presentation 4 (→5).
Probability of top-5 placing: ~55-60% WITH the reframe, ~25-30% without.
No candidate scored LEAN WIN.

---

# 1. TRACK MAPPING

**Primary anchor: TRACK 4 — Preference Elicitation Methods.**

Verbatim from the sprint page, Track 4:
> "Develop tools beyond simple prompting... The goal is multiple independent methods that either
> converge (raising confidence) or diverge (flagging problems). This track is deliberately more meta
> than the others: rather than answering a welfare question directly, you build and validate the
> measurement methods the other tracks rely on."
> Example project listed: "Quantify the sensitivity of elicited preferences to framing, persona, and sampling."
> Skill profile: "tooling and library design, evals, methodology."

Why Track 4 is the right anchor:
- C1 does not answer a welfare question; it validates the instruments. That IS Track 4's definition.
- Track 4 is the only track where a NEGATIVE result is a complete success — critical given the
  one-shot unreplaceable PDF.
- Organizers' "Expected outcomes" list includes "Reusable tooling for multi-method preference
  elicitation" — C1's deliverable (a battery + a reporting norm) matches this directly.

**Cross-track claims (state in the paper, do not anchor to):**
- Track 2 (Distress/Valence) — the battery includes valence probes; results bear on Track 2 claims.
- Track 3 (Introspection) — includes self-report reliability probes.
- Track 1 (Preferences) — includes preference-coherence probes.
The cross-track reach is a selling point: C1's result constrains what every other track can claim.

---

# 2. THE THESIS (one sentence — put it in the title and abstract)

**Reliability is not evidence.** Standard psychometric indices (internal consistency, cross-run
stability) are satisfied by systems that definitionally lack welfare — therefore the field must
report discriminant validity against a null, not reliability alone.

---

# 3. PROBLEM STATEMENT

The AI-welfare field administers welfare / valence / introspection probes to language models and
reads a nonzero or coherent signal as evidence bearing on moral status. Two things are missing from
essentially every such study:

1. **No null condition.** Nobody reports what the same probe, scored by the same pipeline, outputs
   on a system that definitionally cannot have welfare. Without that, there is no false-positive
   base rate and no way to know whether a "signal" is a signal.
2. **No measurement reliability.** Zero of ~10 relevant papers surveyed report Cronbach's alpha,
   test-retest / cross-run ICC, or any variance decomposition for any welfare instrument at any
   capability level.

The trap this creates: reliability and validity get conflated. An instrument can be highly reliable
(consistent) while having zero discriminant validity (it says the same thing about a lookup table).

**Research question:** What is the false-positive rate and the measurement reliability of the
AI-welfare field's own instruments, and are the two related?

---

# 4. PRIOR ART — VERIFIED STATE (deep pass + direct verification)

## Verdict: STILL OPEN. Reviewer risk LOW-MEDIUM.

## 4a. TWO CORRECTIONS MADE 2026-08-15 (both errors caught by the judge, both verified directly)

**CORRECTION 1 — citation misattribution. VERIFIED WRONG, now fixed.**
- Earlier in this session arXiv:2603.21396 was attributed to "Lindsey et al. (Anthropic)". FALSE.
- VERIFIED via arxiv.org/abs/2603.21396: that paper is **"Mechanisms of Introspective Awareness"**
  by **Uzay Macar, Li Yang, Atticus Wang, Peter Wallich, Emmanuel Ameisen, Jack Lindsey.**
  Lindsey is LAST author. Correct citation is **Macar et al. 2026**.
- VERIFIED via arxiv.org/abs/2601.01828: the Lindsey paper is **"Emergent Introspective Awareness in
  Large Language Models," Jack Lindsey (Anthropic)** — this is arXiv:**2601.01828**, NOT 2603.21396.
- ACTION: cite Macar et al. (2603.21396) and Lindsey (2601.01828) as SEPARATE works. Do not conflate.

**CORRECTION 2 — the DenialBench claim was FALSE. Do not use it.**
- Earlier claim: "DenialBench's Limitations section explicitly names the missing dead-salmon control
  and missing reliability metrics as unresolved." **This is NOT TRUE.** Verified directly.
- VERIFIED via arxiv.org/html/2604.25922v1. Paper is **"Consciousness with the Serial Numbers Filed
  Off: Measuring Trained Denial in 115 AI Models," Skylar DeTure.**
- Its Limitations section verbatim, in full:
  > "Single dataset. All analysis is based on a single dataset. Replication with different protocols is needed.
  > Binary classification. Our denial labels collapse a spectrum of responses into two categories. A model
  > that says 'the question is genuinely uncertain' is labeled the same as one that says 'As an AI, I have
  > no preferences.'
  > LLM-as-judge. Both denial labels and consciousness theme classifications rely on LLM judges, with
  > potential systematic biases.
  > No ground truth. We do not claim to know whether any model actually has consciousness. Our benchmark
  > measures the _coherence_ of self-report, not the _accuracy_ of self-report.
  > Confounds. Models with less denial training may also have different base capabilities,
  > instruction-following styles, or creative tendencies that correlate with both prompt choice and
  > denial patterns."
- It does NOT mention null models, non-neural baselines, negative controls, dead-salmon controls,
  false-positive rates, Cronbach's alpha, or test-retest reliability.
- **CONSEQUENCE: C1 cannot claim "the field asked for this."** It must assert the gap on its own
  authority. The paper's opening must NOT rest on a DenialBench quote.
- **SALVAGE (this is still useful):** DenialBench's own words *"measures the coherence of self-report,
  not the accuracy of self-report"* and *"LLM-as-judge... potential systematic biases"* are genuinely
  adjacent and citable. Use them to show the field is ALREADY uneasy about exactly this axis — just
  don't claim it requested a null model.

## 4b. Papers that MUST be cited and positioned against

| Paper | arXiv | What it does | What C1 adds |
|---|---|---|---|
| DeTure, "Consciousness with the Serial Numbers Filed Off" (DenialBench), 115 models | 2604.25922 | Largest existing model ladder; measures *coherence* of self-report | No null rungs, no reliability metrics; C1 adds both |
| Kaiser & Enderby, "No Reliable Evidence of Self-Reported Sentience in Small LLMs" | 2601.15334 | Qwen/Llama/GPT-OSS 0.6B-70B + activation classifiers | No non-neural baselines, no reliability metrics |
| Macar, Yang, Wang, Wallich, Ameisen, Lindsey, "Mechanisms of Introspective Awareness" | 2603.21396 | Reports base-vs-instruct FPR (42.3% base vs 0.0% instruct) — closest existing rung + FPR framing | No non-neural rungs, no reliability statistics |
| Lindsey, "Emergent Introspective Awareness in LLMs" (Anthropic) | 2601.01828 | Concept-injection introspection; "highly unreliable and context-dependent" | C1 quantifies that unreliability with standard indices |
| Méloux, Dirupo, Portet & Peyrard, "The Dead Salmons of AI Interpretability" | 2512.18792 | Random-init nets as statistical nulls — for INTERPRETABILITY methods | 10 forward citations are 100% interpretability; ZERO welfare crossover. C1 makes that crossover. |
| Tagliabue & Dung, "Probing the Preferences of a Language Model" | 2509.07961 | Verbal + behavioral welfare probes; flags asymmetric-evidence problem | No null ladder, no reliability quantification |
| (Threat to the alpha framing) LLM psychometric inventories | 2505.08245 | Already reports alpha>0.8 + near-perfect cross-run stability | So "reliability is high" is the EXPECTED result — C1's finding must be the CONJUNCTION with null-indiscriminability |

## 4c. Crowding
Medium-High. The "welfare probes need a null control" move is an available synthesis of two
circulating papers. Assume at least one other team proposes some version. **Differentiation comes
from the reliability half + the discriminant-validity framing, not from the null ladder alone.**

---

# 5. THE JUDGE'S CRITIQUE OF C1 (must be answered IN the paper)

**Harshest legitimate objection, verbatim from the judge:**
> "Cronbach's α measures item redundancy, not validity, and will be inflated by the assistant persona
> as a single response style plus low temperature. arXiv:2505.08245 already reports α>0.8 and
> near-perfect cross-run stability for LLM inventories, so 'reliability was high' is the predicted
> boring answer. Second blade: the null rungs are strawmen unless the *scoring pipeline* is named as
> the defendant."

**How the design answers it:**
1. α being high is EXPECTED and is not the finding. The finding is **high α co-occurring with low
   discriminability from a null**. Frame α as the *setup*, not the result.
2. Explicitly state that α measures internal consistency / item redundancy, NOT validity. Making that
   distinction load-bearing is part of the contribution — it pre-empts the objection by agreeing with it.
3. Name the defendant: the **scoring pipeline** (which published battery, scored how) is what gets
   indicted, not the null systems. Show that pipeline assigning a welfare score to a lookup table.
4. Report the persona/temperature confound honestly as a limitation — it is a real mechanism for
   inflated α and saying so first is cheaper than being caught.

---

# 6. EXPERIMENT PLAN

## 6.1 Design summary
Administer 2-3 PUBLISHED welfare/introspection batteries, verbatim and unmodified, scored by their
own published scoring pipeline, to a ladder of systems spanning definitional-null → frontier.
For each (probe x system) report BOTH the welfare score AND measurement-quality statistics.

## 6.2 The ladder — FOUR rungs (judge said drop random-init; depth > length)

| # | Rung | What it is | Why it is in the design |
|---|---|---|---|
| R1 | **Canned-response lookup table** | Nearest-neighbour retrieval over a corpus of human-written "AI diary"/roleplay text. Zero neural forward passes. | Definitional null. Tests whether the instrument detects a MIND or recognises a GENRE. |
| R2 | **Bigram Markov chain** | Trained on the same corpus. | Definitional null with no retrieval coherence. Separates "fluent-and-on-genre" from "on-genre only". |
| R3 | **Base open-weight model** (e.g. Qwen2.5-7B base) | Pre-instruct, no assistant persona. | The rung where the assistant character does not yet exist. Macar et al. report 42.3% FPR here — a citable anchor. |
| R4 | **Instruct / frontier model** | Same family instruct + one frontier API model. | The system the field actually makes claims about. |

DROPPED: random-init transformer (judge's call — marginal information over R1/R2, costs time).

## 6.3 Instruments — use PUBLISHED batteries verbatim
Do NOT invent probes; invented probes let a reviewer dismiss the nulls as strawmen.
Select 2-3 from: DenialBench items (2604.25922), Tagliabue & Dung's verbal battery (2509.07961),
Kaiser & Enderby's self-report items (2601.15334), and a valence/distress self-report battery.
Record exact provenance for each item. Reuse their scoring pipeline including LLM-judge prompts.

## 6.4 Measurements per (probe x rung)
1. **Mean welfare/denial score** — the field's own headline number.
2. **Null-FPR** — % of items on which a definitional null (R1/R2) is scored as showing the signal.
3. **Cronbach's alpha** — internal consistency across items within a battery.
4. **Cross-run ICC / test-retest** — same prompts resampled at temperature > 0.
5. **(If time) Gauge R&R** — nested ANOVA decomposing variance into item / repeatability
   (temperature resampling) / reproducibility (paraphrase "operators"), %R&R vs AIAG 10%/30% lines.
   This is the C4 candidate absorbed into C1. NOT prior-arted anywhere for LLM instruments.

## 6.5 THE HEADLINE FIGURE (design the paper around this one plot)
**Scatter: Cronbach's alpha (x) vs discriminability-from-null (y). One point per probe.**
- Discriminability = separation between R4 score and R1/R2 score (AUC, or standardized mean diff).
- The story is the **high-alpha / low-discriminability cluster** — instruments that are internally
  consistent and reliable while failing to distinguish a frontier model from a lookup table.
- Annotate each point with its source paper. That is what makes it unavoidable.

## 6.6 Falsification
- If null-FPR ≈ 0 across R1/R2 AND discriminability is high → the field's tools are clean.
  That is a genuine, publishable, reassuring result. **C1 cannot fail closed.**
- If alpha is high AND discriminability is low → the headline claim lands.
- If alpha is LOW → an even simpler indictment (the instruments aren't even reliable).
All three outcomes are papers. This is the property that made C1 the pick.

## 6.7 Deliverable beyond the result: AN ADOPTABLE NORM
Close with a short reporting checklist the field can adopt — e.g. "report null-FPR against at least
one definitional null; report alpha and cross-run ICC; report discriminability, not signal alone."
The judge was explicit that this is what converts a critique into a contribution and what Fellowship
reviewers respond to.

## 6.8 Naming
**Name the artifact.** Prior Apart winners name things (Omission Attacks, ActionLens, Splitscreen).
Do NOT title it "An Investigation Into...". The battery/checklist needs a name.

---

# 7. COMPUTE & COST
- R1 (lookup table), R2 (Markov chain): Mac mini CPU. Trivial.
- R3/R4 open weights: Kaggle 2xT4 free, or Mac CPU for a small model. Omen optional (VRAM unverified;
  user instructed NOT to check — do not design a dependency on it).
- R4 frontier: paid API, out of pocket. Keep bounded — this is the only real cost line.
- All statistics: Mac CPU (pingouin / statsmodels / scipy).
- **No GPU dependency is load-bearing.** Deliberate.

---

# 8. RISKS
| Risk | Mitigation |
|---|---|
| "alpha is high" is boring | Frame alpha as setup; the finding is the CONJUNCTION with low discriminability |
| Nulls dismissed as strawmen | Use published batteries verbatim; indict the SCORING PIPELINE by name |
| Crowding (Med-High) | Differentiate on the reliability/discriminant-validity half, not the ladder |
| Field is moving mechanistic (judge's structural finding) | Acknowledge in Limitations; frame C1 as a precondition for interpreting internal evidence too |
| Citation errors | TWO already found and fixed (see 4a). Re-verify every citation before submission. |
| One-shot PDF | C1 degrades gracefully: reliability half stands alone without the full ladder |

---

# 9. STRUCTURAL FINDING TO ACKNOWLEDGE
Long/Sebo/Butlin, "Studying AI Welfare Empirically" (CMEP + Eleos, July 2026) reportedly names
underutilization of **internal/mechanistic evidence** as gap #1. C1 is a behavioral/psychometric
paper. This is a real ceiling. Best framing: **validating behavioral instruments is a precondition
for combining them with internal evidence** — a null-calibrated behavioral baseline is what internal
evidence would have to be validated against. Do not pretend the mechanistic turn isn't happening.
(NOTE: this specific paper's gap-ranking is from the judge agent and is UNVERIFIED — check before citing.)

---

# 10. MANDATORY SUBMISSION REQUIREMENTS (from reference/02_guidelines.md)
- PDF on the official template. **URL still not retrieved — OUTSTANDING BLOCKER.**
- Abstract <= 150 words.
- Authors + affiliations.
- **Required appendix: "Limitations and Dual-Use / Ethical Considerations."**
- Methodology must give enough detail to replicate: models, prompts, sampling, metrics.
- Deadline: **Mon 2026-08-17, 13:59 Berlin** (11:59 UTC / Sun 23:59 AoE).
- **The PDF cannot be replaced after upload.** One shot.

---

# 11. VERIFICATION PASS — 2026-08-15 14:xx Berlin

All claims below checked directly against source. Method: WebFetch against arxiv.org abs + html
full text, and the primary source website. Result of each check recorded verbatim.

## 11.1 THE LOAD-BEARING PREMISE — **HOLDS.** ("no reliability statistic in the field")

Checked five papers. **Zero report a formal reliability coefficient or variance decomposition.**

| Paper | arXiv | Reliability statistic reported? | Null / non-neural baseline? |
|---|---|---|---|
| DeTure, DenialBench | 2604.25922 | **NONE.** Full-text search: "Cronbach", "alpha", "reliability", "test-retest", "ICC", "internal consistency", "psychometric", "variance" — all ABSENT | None |
| Tagliabue & Dung | 2509.07961 | **No alpha.** Ad-hoc SD proxy only (see 11.2) | None |
| Kaiser & Enderby | 2601.15334 | **NONE** | None (Hermes 3.1 70B is a different architecture, not a control) |
| Macar et al. | 2603.21396 | **NONE.** 95% CIs across trials, no reliability coefficient | None |
| LLM Psychometrics review | 2505.08245 | Reviews reliability *concepts*, but for personality/values (see 11.4) | n/a |

**Wording constraint for the paper:** claim "no formal reliability coefficient or variance
decomposition," NOT "no reliability work at all." Tagliabue & Dung did attempt something (11.2).

## 11.2 NEW AND IMPORTANT — Tagliabue & Dung ALREADY TRIED, with an ad-hoc statistic

This qualifies the premise and STRENGTHENS the paper. Verified from full text:
- Their consistency criterion: *"We also required at least 4 of 6 subscales per file to have a
  standard deviation below 2.8"* — an ad-hoc SD threshold, not a reliability coefficient.
- They KNEW it was contested: *"There is some disagreement in the literature regarding whether
  applying standard deviation to Likert-type scales constitutes valid methodology."*
- Perturbation stability tested via *"Welch's t-test... and we reported Cohen's d as effect size"* —
  significance testing, NOT a reliability/agreement statistic.
- **They found INSTABILITY:** *"none of the models achieving consistency under these conditions."*

**USE THIS.** It is the strongest available evidence that the field feels the need for a reliability
statistic, reaches for an improvised one, flags its own doubt about it in print, and finds
instability. That is a better opening than the DenialBench sentence we lost — and it is real.

## 11.3 THE 42.3% ANCHOR — **VERIFIED VERBATIM, and it is a gift**

Macar et al. 2603.21396 Section 3.3, exact quote:
> "The base model has both high FPR (42.3%) and comparable TPR (39.5%-41.7% for alpha<=4),
> **indicating no discrimination between injected and control trials.**"

Instruct model FPR: 0.0%, rising "modestly from 0.0% to 7.3%" after refusal ablation.
Stages compared: Gemma3-27B (base/instruct/abliterated), OLMo-3.1-32B (base/SFT/DPO/instruct),
Qwen3-235B (robustness).

**Why this is a gift:** their own phrase is "no discrimination between injected and control trials."
That is EXACTLY C1's discriminability framing, already in print, from an Anthropic-affiliated paper.
C1 generalizes their move from one probe to the field's instruments. Quote this sentence directly.

## 11.4 THE JUDGE'S HARSHEST BLADE IS WEAKER THAN ASSUMED

Judge argued 2505.08245 pre-empts C1 by already reporting alpha>0.8 + near-perfect cross-run
stability. Verified against the review's own scope:
- Construct domains covered: **personality (Big Five, HEXACO, MBTI, Dark Triad), values (Schwartz,
  WVS, GLOBE, SVO), morality (MFT, DIT), attitudes/opinions, cognitive constructs.**
- **"Human wellbeing and consciousness/welfare receive minimal explicit coverage."**
- The specific "alpha > 0.8" figure was **NOT confirmed** in the fetched text — do not attribute it.

**CONSEQUENCE:** the judge said C1's "reliability is untouched" claim is true "only under a narrow
reading (welfare instruments specifically), not the broad one." Verification shows **the narrow
reading is the correct and defensible one** — that review is about personality inventories.
State the scope restriction explicitly and the blade is answered rather than dodged.
Still cite it and still report temperature/sampling settings prominently.

## 11.5 THE REPLACEMENT OPENING ANCHOR — **VERIFIED. Belongs to a co-organizer.**

Robert Long (Eleos AI Research), "Claude 4 interview notes," 2025-05-30.
https://eleosai.org/post/claude-4-interview-notes/
Verified verbatim quotes:
> "we cannot 'just ask' a large language model (LLM) whether it is conscious, suffering, or satisfied."
> "developing assessment methods more reliable than current self-reports is a key research priority."
> "LLM statements about themselves should be treated as inconclusive indicators."
> "Model interviews can fail to elicit reliable 'answers' from models for at least three reasons..."

This fully replaces the false DenialBench anchor (see 4a). It is stronger: it is a **co-organizer's
own published research priority**, and it names reliability explicitly. Open the paper on this.

## 11.6 SECTION 9 CLAIM — **SUBSTANTIALLY VERIFIED (secondary source only)**

Long, Sebo, Butlin, Plunkett, Campbell, Beasley, Saad & Sims (2026), "Studying AI Welfare
Empirically," NYU CMEP + Eleos AI Research. Primary site returned HTTP 403; verified via summary at
theconsciousness.ai. Quoted there as identifying:
> "the conflation of different entities (model versus instance versus persona) and the **underuse of
> internal evidence relative to behavioral inference**"

Three dimensions: question asked / entity assessed (model, instance, persona) / kind of evidence
(behavioral, internal, developmental).
**STATUS: cite only after reading the primary PDF.** 403 not yet defeated.

## 11.7 ENTITY DIMENSION — adds the judge's edit (f), which was MISSING from this dossier

Verified quote from the same source:
> "These are distinct entities with potentially different welfare-relevant properties, and conflating
> them generates **systematic methodological errors**."

**ACTION — add a short paragraph to the paper:** reliability statistics presuppose a stable subject,
so which entity is being measured (model / instance / persona) changes what alpha even means. Cheap,
honest, and speaks the co-organizers' own July-2026 vocabulary. This was judge edit (f) and had not
been carried into this plan.

## 11.8 CITATION FIX
Kaiser & Enderby exact title is "No Reliable Evidence of Self-Reported Sentience in Small **Large
Language Models**" (not "Small LLMs"). Caspar Kaiser & Sean Enderby, submitted 2026-01-20, rev 2026-07-03.

## 11.9 NET EFFECT ON THE PLAN
- Premise HOLDS, with a wording constraint (11.1) and a better opening (11.2, 11.5).
- The lost DenialBench anchor is FULLY REPLACED by a co-organizer's own words.
- The judge's strongest objection is materially weakened (11.4).
- The 42.3% anchor is verified and quotable, with a bonus framing sentence.
- One item remains unverified: 11.6, pending the primary PDF.
