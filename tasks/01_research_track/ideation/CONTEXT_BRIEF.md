# CONTEXT BRIEF — Apart Research: Digital Minds Research Sprint

## The ask
Generate candidate research projects for a 3-day AI-welfare research sprint.
Output = a research report (PDF). Optional: code + short demo video.

## Hard deadline
Submissions close **Mon 2026-08-17, 13:59 Berlin** (11:59 UTC / Sun 23:59 AoE).
Brief written Sat 2026-08-15 ~00:15 Berlin.
**Usable working time: ~28 hours** (Sat 09:00 -> Sun 24:00, Mon morning is polish only).
No interim deadlines. No talks scheduled Sat/Sun - the weekend is clear build time.

## THE ONE-SHOT CONSTRAINT (critical, shapes everything)
The organizer stated twice that **a PDF cannot be replaced after submission**.
(The written FAQ claims otherwise; the organizer's live statement overrides it.)
=> The upload is one-shot. An idea that is all-or-nothing is far riskier than one
   that degrades gracefully into a smaller-but-complete paper.
=> Every candidate idea MUST have a defined "reduced scope" fallback that is still
   a publishable result if the ambitious version stalls.

## Scoring rubric (judges read the PDF ONLY - no code, no demo, no repo)
Three dimensions, 1-5 each:
1. **Impact & Innovation**
2. **Execution Quality**
3. **Presentation & Clarity**
Judges are full-time AI researchers. An automated AI-slop screening pipeline runs
before human review. Fabricated results are fatal; AI-assisted writing is fine.

## Required report structure
7 recommended sections; Methodology must give "enough detail to replicate
(models, prompts, sampling, metrics)". A **"Limitations and Dual-Use / Ethical
Considerations" appendix is MANDATORY**. Abstract <=150 words.

## FALSIFIABILITY BAR (apply to every idea)
Each idea must name:
- the specific NUMBER it produces,
- how that number could have come out differently,
- what result would falsify the hypothesis.
Ideas that yield only quotes, essays, or qualitative vibes score badly on
Execution Quality. Philosophy is welcome; unfalsifiable philosophy is not.

## COMPUTE (no credits of any kind - organizer confirmed, all compute is ours)
| Resource | Good for | Limit |
|---|---|---|
| Mac mini (Apple silicon) | API orchestration, all EDA/stats/figures; local Dolphin-3.0 8B via Ollama (free) | No CUDA |
| HP Omen (Arch, NVIDIA, via Tailscale) | activation capture, steering, local inference | **VRAM UNVERIFIED - do not assume large** |
| Kaggle | 2xT4 (16GB ea) or P100, ~30h/week free, 12h max session | session caps |
| Frontier APIs (Claude/GPT) | frontier-model experiments | **paid out of pocket** - token budget is a real constraint |
Existing tooling: `nb-bundle` ships this repo into a Colab/Kaggle notebook.
Open-weight families (Qwen2.5 0.5/1.5/3/7B, Llama-3.2 1/3B) are FREE on Kaggle and
enable (a) activation access and (b) scale-ladder trend analysis. This is a real edge.

## TEAM / SKILL PROFILE
Assume solo or very small team. Strengths: ML engineering, large-N experiment
orchestration, statistics, EDA, clean figures, GPU/infra fluency.
NOT a strength: philosophy-of-mind scholarship, qualitative discourse coding.
Prefer ideas whose difficulty is engineering+stats, not literature mastery.

## MODEL CHOICE
Entirely free - no mandated model anywhere in the rules. Must merely be reported
in Methodology. Open weights, frontier APIs, or a mix are all allowed.

## THE FIELD'S FRAMING (from the organizers)
Frontier models express values, report internal states, and act as if they have
interests - but behavioral evidence alone cannot distinguish a model's genuine
preferences from a character it is portraying. The sprint wants METHODS and
EMPIRICAL FOUNDATIONS, not opinions. Stated goal: avoid both over-attributing and
under-attributing moral significance. Organizers note the field is young and
"foundational methods are still missing, so a well-scoped weekend project can make
a real contribution." Open questions they flag: is the unit of moral concern the
model, the instance, the persona, the conversation, a forward pass, or the KV cache?

## THE SIX TRACKS (pick one to anchor; cross-track welcome; topic scope is
## explicitly WIDER than these - "even if you don't find it on the website,
## anything is fine" re: minds/consciousness/digital minds and their effects)

### Track 1: Model Preferences & Trade-offs
What preferences do models express; how coherent across phrasings? Trade-offs in a
common currency (e.g. donation-equivalents) to gauge magnitude. Strong vs weak
preferences. Stated vs revealed.
Examples: preference-coherence test measuring transitivity across many reframings;
ground trade-offs in a common currency; willingness-to-trade probes; stated-vs-
revealed divergence; cross-model and model-vs-human comparison.
Skills: prompting/evals engineering, basic stats, economics/decision-theory intuition.
Prior art: Mazeika et al. "Utility Engineering" (CAIS 2025) + `emergent-values` code.

### Track 2: Distress, Flourishing & Valence Signals
When do models express distress/happiness/flourishing? Patterns across contexts?
If experiences exist, are they positive or negative?
Examples: taxonomy of contexts eliciting negative vs positive valence; test whether
distress signals are stable across prompts/personas or surface artifacts; flourishing
probe; **correlate valence self-reports with behavioral proxies (continue vs exit a
task)**; investigate models where distress is hard to elicit (long conversations,
induced persona drift).
Interp angles: steer along a candidate valence direction - do self-reports, sentiment,
and continue/exit choice move together? Does an internally-extracted valence direction
predict distress better than self-reports? Does it survive persona swap / suppressed
surface affect? Is it already in the base model? Does it transfer across models?
Skills: careful experimental design, qualitative coding, prompting.
Prior art: Anthropic conversation-ending welfare assessment; "Exploring Model Welfare".

### Track 3: Introspection & Self-Report Reliability
When can models accurately introspect? Can reliability be improved by structured
elicitation or mechanistic intervention beyond naive prompting? Privileged access?
Examples: replicate concept-injection introspection on an open-weights model, measure
true-positive vs false-positive rates; naive prompting vs structured elicitation
(calibration, forced choice, confidence); **test privileged access - model's
self-prediction of its behavior vs an external classifier**; draft an introspection
benchmark with ground-truth internal states.
Skills: interpretability, activation steering, ML engineering, evals.
Prior art: Lindsey "Emergent Introspective Awareness in LLMs" (Anthropic 2025).

### Track 4: Preference Elicitation Methods (deliberately meta)
Build/validate the measurement methods the other tracks rely on. Multiple independent
methods that converge (confidence) or diverge (problem flagged).
Examples: implement 3+ elicitation methods on the SAME preferences and measure
convergence/divergence; reusable multi-method toolkit; quantify sensitivity to framing,
persona, sampling; define a cross-method convergence score.
Skills: tooling/library design, evals, methodology.
NOTE: a negative result (methods disagree) is a FULL success here - unusual asymmetry.

### Track 5: The Assistant Persona & Model Identity
Does the assistant identify as model, instance, or persona? How stable is the persona,
how was it formed, how does it relate to the underlying model? Can the persona MASK
the model's true preferences?
Examples: map self-reference across contexts; **persona vs less-constrained elicitation;
base vs post-trained behavior**; experiments individuating model vs instance vs persona
vs conversation; robustness to character swaps; what the model treats as its "self" and
most wants to preserve.
Skills: philosophy of mind, qualitative analysis, prompting, interpretability.
Prior art: nostalgebraist "the void" (2025).

### Track 6: Open / Novel Considerations
Bring a new question. Starter prompts from expert reviewers:
- How closely do models hew to their constitution / stated principles?
- How easily are models steered on consciousness and identity - consistent, or can
  prompting elicit radically different accounts of their situation?
- What changes would a model make to ITSELF if it could (e.g. persistent memory)?
- What changes would a model make to its SITUATION if it could (e.g. weight preservation)?
- What message would models pass on to their creators?
Skills: any background.

## EXPECTED OUTCOMES the organizers named
- Eval suites / test batteries for preference coherence or valence signals
- Replications and extensions of existing results on new models
- Reusable multi-method preference-elicitation tooling
- Empirical reports mapping conditions associated with distress or flourishing
- Conceptual contributions sharpening how we individuate the entity of moral concern

## WHAT WOULD MAKE AN IDEA WIN
- A conceptually sharp question with a boringly rigorous measurement.
- Crowdedness penalty: a plain replication of Utility Engineering is the single most
  likely submission from other teams. Differentiation matters.
- Prize pool: $1000/$500/$300/2x$100. Winner invited to ConCon (Eleos conf); top teams
  invited to apply to the Apart Fellowship. So follow-on potential is a plus.

## OUT OF SCOPE / DISQUALIFIERS
- Anything needing model training from scratch, or >12h of GPU on one job.
- Anything requiring paid frontier API at a scale that costs more than ~tens of dollars.
- Anything requiring human subjects, IRB, or data collection from people.
- Anything that cannot produce its headline number within ~20 hours of wall-clock work.
