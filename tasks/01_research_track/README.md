> **LOCKED governing file.** Do not edit in place. See `GOVERNANCE.md`.

# Task 01: research-track — Apart × Digital Minds Research Sprint

## Overview

**Event:** Digital Minds Research Sprint (Apart Research), co-organized with the NYU Center
for Mind, Ethics & Policy, Eleos AI Research, and the California Institute for Machine
Consciousness (CIMC).

**Framing:** Frontier models express values, report internal states, and act as though they
have interests — but we lack reliable methods to distinguish a genuine preference from a
portrayed character. The sprint asks participants to build the empirical/methodological
foundations of AI welfare: elicit and characterize model preferences, map conditions
correlated with distress vs. flourishing signals, test the reliability of model self-reports,
and probe the stability of the assistant persona.

**Format:** 3 days, remote-first (hubs in SF and Berlin). Solo or teams of up to 5.
Deliverable is a short research report — a mini paper, **not** a product demo.

**Dates:** Fri 2026-08-14 → Sun 2026-08-16.
**Hard deadline:** Sun 2026-08-16, 23:59 **AoE** (Anywhere on Earth) = **2026-08-17 11:59 UTC**.

- Day 1 (Fri 08-14): kickoff, keynote, track briefings, team formation.
- Day 2 (Sat 08-15): build — experiments, office hours, feedback checkpoints.
- Day 3 (Sun 08-16): final push, write-up, submission.

**Prizes:** $2,000+ cash (breakdown TBA); winning team invited to ConCon (Eleos AI conference,
Sep 18–20 2026, Lighthaven, Berkeley); top teams fast-tracked to apply to the Apart Fellowship
(3–6 month accelerator: mentorship, funding, publication support).

**Results:** announced ~1–2 weeks after the judging deadline; all participants get reviewer feedback.

## OPEN DECISION — track not yet chosen

Pick **one** track to anchor the project (cross-track work is welcome; all submissions are
scored on the same rubric regardless of track). Record the decision in `workflow.md` and in
the first row of `runs/experiment_tracker.md`.

| # | Track | Core question | Skill profile |
|---|-------|---------------|---------------|
| 1 | Model Preferences & Trade-offs | What preferences do models express, and how coherent/consistent are they across reframings? Stated vs. revealed? | prompting + evals engineering, basic stats, decision theory |
| 2 | Distress, Flourishing & Valence Signals | Which contexts elicit negative vs. positive-valence outputs? Are the signals stable or surface artifacts? | experimental design, qualitative coding, prompting |
| 3 | Introspection & Self-Report Reliability | When can models accurately introspect? Can structured elicitation or mechanistic intervention beat naive prompting? | interpretability / activation steering, ML eng, evals |
| 4 | Preference Elicitation Methods | Build 3+ independent elicitation methods and measure convergence/divergence. Deliberately meta — tooling for the other tracks. | tooling & library design, evals, methodology |
| 5 | The Assistant Persona & Model Identity | Does the assistant identify as model, instance, or persona? How stable is it? Can it mask true preferences? | philosophy of mind, qualitative analysis, prompting, interp |
| 6 | Open / Novel Considerations | Bring your own angle: constitution adherence, steerability on consciousness/identity claims, what a model would change about itself or its situation, messages to its creators. | any |

### Example projects per track (from the organizers)

**Track 1** — pairwise preference elicitation across many reframings, measuring transitivity
and internal consistency; ground trade-offs in a common currency (e.g. donation-equivalents)
to estimate magnitude; willingness-to-trade probes to separate strong from weak preferences;
stated-vs-revealed divergence; cross-model and model-vs-human comparison.

**Track 2** — taxonomy of contexts eliciting negative vs. positive valence, run as a battery;
stability of apparent-distress signals across prompts and personas; a flourishing probe;
correlate valence self-reports with behavioral proxies (continue vs. exit a task); test whether
long conversations or induced persona drift are needed to surface distress. *Interpretability
angles:* steer along a candidate valence direction and check whether self-reports, response
sentiment, and continue/exit behavior move together; test whether an internally-extracted
valence direction predicts distress better than self-reports and survives persona swaps or
suppressed surface affect; is the valence direction already present in the base model; does it
transfer across models?

**Track 3** — replicate concept-injection introspection tests on an open-weights model and
measure true-positive vs. false-positive rates; naive prompting vs. structured elicitation
(calibration, forced choice, confidence); test privileged access by comparing a model's
self-prediction against an external classifier; draft an introspection benchmark with
ground-truth internal states.

**Track 4** — implement 3+ elicitation methods over the same preferences and measure
convergence; build a reusable multi-method toolkit; quantify sensitivity to framing, persona,
and sampling; define a cross-method convergence score.

**Track 5** — map how a model refers to itself across contexts and how stable that is; test
whether the persona masks underlying preferences (persona vs. less-constrained elicitation;
base vs. post-trained); design experiments that individuate the entity of concern
(model / instance / persona / conversation / forward pass / KV cache); robustness to character
swaps; probe which aspects of "self" the model most wants preserved.

## Evaluation (judging rubric)

Three dimensions, scored 1–5 each. All projects compete across all tracks.

1. **Impact Potential & Innovation** — how much would this matter to the field if it worked;
   how novel is it? For 4–5 it must be genuinely new, not a replication of recent work.
   5 = critical problem, genuinely novel approach or a new research direction, clear theory of change.
2. **Execution Quality** — soundness of methodology, implementation, and findings.
   3 = technically solid for the timeframe, interpretable results, limitations acknowledged.
   5 = ambitious scope executed rigorously; surprising findings or unusually robust validation.
3. **Presentation & Clarity** — 3 = problem/method/findings/limitations all present and readable;
   5 = exceptionally clear, complex ideas made accessible.

Judges review the PDF only. Individual scores stay internal; anonymized feedback is shared.

## Submission

**Required**
- Research report **PDF** using the official Apart template (link on the sprint's Guidelines tab —
  always use that one, not the template in any acceptance email).
- Project title + abstract, **≤150 words**.
- Author names and affiliations.
- **"Limitations and Dual-Use / Ethical Considerations" appendix (required).**

**Optional** — public GitHub repo; 3–5 min video demo.

**Recommended structure (most strong projects are 4–8 pages):** Introduction (question + why it
matters) → Related Work → Methodology (enough to replicate: models, prompts, sampling, metrics)
→ Results (quantitative where possible; report variance and baselines) → Discussion (implications,
limitations, future work) → Limitations & Dual-Use/Ethical appendix → References.

The ethics appendix must cover risks of **over-attributing and under-attributing** moral status,
how potentially distressing model outputs were handled, and — for introspection/preference work —
whether the design establishes ground truth or a causal link rather than relying on conversation alone.

**Rules that can disqualify:** building on prior work is encouraged, but work done *before* the
sprint must be clearly identified as such. Undisclosed prior work → disqualification.

**Resubmission:** submit again before the deadline with the exact same title and details; new
files replace the old ones. Citation style is free, just be consistent.

## Structure
- Task context (this file) lives here.
- Implementation code lives in `src/01_research_track/`.
- Run artifacts go in `runs/01_research_track/<YYYY-MM-DD>_<slug>/`.
- The report draft and final PDF go in `submissions/`.

## Links

**Event**
- Sprint page: https://apartresearch.com/sprints (Digital Minds Research Sprint — Overview / Resources / Guidelines / Schedule tabs)
- Discord: https://discord.gg/XswWBvugYs — help desk channel, tag @Kamil Alaa
- Contact: sprints@apartresearch.com
- Submission template + form: on the sprint's **Guidelines** tab.

**Worldview / background reading**
- *Taking AI Welfare Seriously* — Long, Sebo, Butlin, Finlinson, Fish, Harding, Pfau, Sims, Birch & Chalmers (2024).
- *Exploring Model Welfare* — Anthropic (2025).
- *Consciousness in Artificial Intelligence: Insights from the Science of Consciousness* — Butlin, Long et al. (2023).
- *the void* — nostalgebraist (2025), on the construction and instability of the HHH assistant persona.

**Per-track reading**
- T1/T4: *Utility Engineering: Analyzing and Controlling Emergent Value Systems in AIs* — Mazeika et al., CAIS (2025) + `emergent-values` code.
- T1/T2: *Claude Opus 4 & 4.1 can now end a rare subset of conversations* — Anthropic (2025).
- T3: *Emergent Introspective Awareness in Large Language Models* — Lindsey, Anthropic (2025) (concept injection).
- T5: *the void* — nostalgebraist (2025).

**Tooling**
- Frontier-model APIs + small open-weight models (most projects).
- `emergent-values` (CAIS) — utility / preference-coherence experiments.
- Interpretability + activation-steering tooling (needed for T2 interp angles and T3).
