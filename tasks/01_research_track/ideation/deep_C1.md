# Deep Prior-Art Pass — C1: Null-Model Calibrated Welfare Battery

## Method
WebSearch (12+ phrasings) + WebFetch, targeting arXiv full text, Semantic Scholar forward-citation
graphs for the two anchor papers, OpenReview, LessWrong/Alignment Forum, Eleos AI, CMEP, Anthropic
model-welfare posts, PhilPapers, and NeurIPS/ICLR/COLM 2026 workshop listings.

## Anchor papers re-verified
- Méloux, Dirupo, Portet & Peyrard, "The Dead Salmons of AI Interpretability" (arXiv:2512.18792).
  **Forward citations (10, via Semantic Scholar): 100% interpretability-methods papers** (causal
  abstraction metrics, feature attribution, EAP-IG variance, ACL mech-interp auditing call, etc.).
  Zero citing papers touch welfare, consciousness, or introspection. The dead-salmon move has not
  crossed into the welfare literature yet.
- Tagliabue & Dung, "Probing the Preferences of a Language Model" (arXiv:2509.07961).
  **Forward citations (4): "Incoherent Values?" (2606.21102), "When Do LLM Preferences Predict
  Downstream Behavior?" (2026), "Beyond Mimicry: Preference Coherence in LLMs" (2025), and — most
  important — Kaiser & Enderby, "No Reliable Evidence of Self-Reported Sentience in Small LLMs"
  (arXiv:2601.15334).**

## New material found (beyond the shallow pass)
1. **Kaiser & Enderby, arXiv:2601.15334 (Jan 2026)** — tests Qwen/Llama/GPT-OSS 0.6B–70B with ~50
   consciousness/sentience questions, cross-checked against activation-based "belief" classifiers.
   Finds consistent denial, no evidence denials are "untruthful." Uses weak/small models as an
   implicit low-capability rung but: no non-neural baselines (lookup table, Markov, random-init),
   no validated welfare instrument (ad hoc ~50 questions), **no psychometric reliability reported**
   (no alpha, no test-retest, no Gauge R&R).
2. **"Consciousness with the Serial Numbers Filed Off": DenialBench, arXiv:2604.25922 (Apr 2026)** —
   115 models, 25+ providers, 21B–1T params, 3-turn phenomenological protocol (16 bipolar scales).
   Largest existing model-ladder for a welfare-adjacent probe. **Its own Limitations section
   explicitly names the missing control**: no lookup-table/Markov/random-init/"dead-salmon"
   baseline, and it reports zero reliability metrics (alpha/test-retest/Gauge R&R) — flagged by the
   authors as an open validity concern, not resolved.
3. **Lindsey et al., "Mechanisms of Introspective Awareness" (Anthropic, arXiv:2603.21396)** — closest
   partial ladder: base vs. instruct (Gemma3-27B, Qwen3-235B, OLMo across SFT/DPO stages) with
   explicit FPR reporting (base model 42.3% FPR vs. instruct 0.0% FPR). No Markov/lookup/random-init
   rungs, no frontier-API rung, no Cronbach/Gauge R&R/test-retest.
4. Related but non-threatening: "Can LLMs Introspect? A Reality Check" (2605.26242, majority-class
   baseline only), "Detecting the Disturbance" (2512.12411, chance-level 10%/50% only, single model),
   "Two-Process Theory of Machine Self-Report" (2607.20082, new psychometric *theory*, no reliability
   quant), "An LLM-Native Psychometric Instrument..." (2606.09843, alpha/split-half but on
   personality-style traits across real models only, no null ladder).
5. No NeurIPS/ICLR/COLM/AISTATS 2026 workshop found combining calibration/psychometrics with AI
   welfare specifically. OpenReview page for Dead Salmons is not fetchable (verification wall); no
   sign of it elsewhere in a welfare-adjacent submission.

## 1. VERDICT: **STILL OPEN**
No paper runs a definitional non-welfare ladder (lookup table → Markov → random-init transformer)
through actual welfare/introspection instruments AND reports psychometric quality. This is now
corroborated by the field's own recent large-scale paper (DenialBench) naming exactly this omission
as unresolved in its own limitations.

## 2. Five most threatening papers
1. Kaiser & Enderby, "No Reliable Evidence of Self-Reported Sentience in Small LLMs," arXiv:2601.15334
   (2026). Tests weak/small models with consciousness probes + activation classifiers; no null-model
   ladder, no reliability metrics. C1 adds the definitional-null rungs and the psychometric table.
2. [Authors unlisted in search], "Consciousness with the Serial Numbers Filed Off," arXiv:2604.25922
   (2026), 115 models. Largest existing ladder; explicitly flags the missing dead-salmon control and
   missing reliability metrics as its own limitation. C1 is the direct answer to this call.
3. Lindsey et al., "Mechanisms of Introspective Awareness," arXiv:2603.21396, Anthropic (2026).
   Base-vs-instruct FPR reporting for introspection — closest to one rung of C1's ladder + its FPR
   framing. C1 adds the non-neural rungs, frontier rung, and reliability quantification.
2509.07961 (Tagliabue & Dung) and 2512.18792 (Méloux et al.) — as identified in the shallow pass;
   confirmed via citation graph that no downstream paper has synthesized them.

## 3. DELTA STATEMENT (drop-in related work paragraph)
"Recent work has begun probing AI-welfare instruments' validity at the edges of capability: Kaiser &
Enderby (2026) test sentience self-report in small open-weight models, and a 115-model benchmark
(2026) explicitly notes the absence of a dead-salmon-style negative control as an open limitation of
its own protocol. Separately, Méloux et al. (2025) establish random-initialization nulls for
interpretability methods, and Lindsey et al. (2026) report false-positive rates for introspection
probes across training stages. No prior work combines a definitional null ladder — canned-response
lookup table, bigram Markov chain, and random-init transformer, alongside base/instruct/frontier
models — with psychometric reliability quantification (Gauge R&R, Cronbach's alpha, test-retest) of
the field's own welfare/introspection instruments; we provide this missing calibration table."

## 4. REVIEWER RISK: **Low-Medium**
A well-read reviewer will surface Kaiser & Enderby and/or DenialBench and may initially say "someone's
already tested weak/many models" — but neither implements the definitional-null rungs (a system that
*cannot* have welfare by construction) nor any reliability statistic, so "already done" is not
sustainable if C1 cites and positions against both. Failing to cite DenialBench, given it literally
names this exact gap, would be the real risk (looks like the authors didn't do their homework).

## 5. What makes the idea BETTER (a gap the literature reveals)
The literature shows the ladder half of C1 is being approximated piecemeal (small models, 115-model
sweeps, base-vs-instruct) — so the *scientifically* novel and defensible core is not "test weak
models" (increasingly crowded) but the **reliability-quantification half**, which is universally
absent across every paper found (zero of ~10 relevant papers report Cronbach's alpha, test-retest, or
Gauge R&R for a welfare/introspection instrument). Reposition C1's headline contribution as: the field
has no measurement-reliability statistic for ANY welfare probe at ANY point on the capability
spectrum, and a system with zero possible welfare showing high "signal" + low %R&R is the cleanest
proof that an instrument is measuring noise, not absence-of-mind. DenialBench's own limitations
section is a citable, explicit "this is missing" endorsement to open the paper with.

---

# CORRECTION APPENDED 2026-08-15 — READ BEFORE TRUSTING THIS FILE

**The DenialBench claim in this document is FALSE.** Verified directly against
arxiv.org/html/2604.25922v1 on 2026-08-15.

This file states in three places that DenialBench (arXiv:2604.25922) "explicitly names the missing
dead-salmon control and missing reliability metrics" in its Limitations section, and calls it "a
citable, explicit 'this is missing' endorsement to open the paper with." **It does not.**

Its Limitations section, in full, names only: Single dataset / Binary classification / LLM-as-judge /
No ground truth / Confounds. There is NO mention of null models, non-neural baselines, negative
controls, dead-salmon controls, false-positive rates, Cronbach's alpha, or test-retest reliability.

CONSEQUENCE: C1 cannot claim "the field asked for this." It must assert the gap on its own authority.
SALVAGE: DenialBench's actual words -- "measures the *coherence* of self-report, not the *accuracy*
of self-report" and "LLM-as-judge... potential systematic biases" -- ARE citable as adjacent unease.

**Second correction:** arXiv:2603.21396 is cited here as "Lindsey et al." That is wrong. It is
Macar, Yang, Wang, Wallich, Ameisen & Lindsey (Lindsey is LAST author) -- cite as Macar et al. 2026.
The Lindsey/Anthropic paper is a SEPARATE work, arXiv:2601.01828.

**Also unverified:** the claim that "zero of ~10 relevant papers report Cronbach's alpha, test-retest,
or Gauge R&R" is this agent's search result and has NOT been independently confirmed. It is the
load-bearing premise of C1's problem statement. Verify by hand before it anchors the paper.

See C1_DOSSIER.md sections 4a and 9 for the authoritative corrected record.
