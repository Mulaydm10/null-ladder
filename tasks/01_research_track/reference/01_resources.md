# Resources Tab — Digital Minds Research Sprint

> Source: official sprint page, Resources tab. Captured 2026-08-14.

## Worldview and background

- **"Taking AI Welfare Seriously"** (Long, Sebo, Butlin, Finlinson, Fish, Harding, Pfau, Sims, Birch & Chalmers, 2024).
  Argues there is a realistic, non-negligible possibility of consciousness or agency, and thus moral patienthood, in
  near-future AI, and recommends concrete steps. *(A summary is linked on the tab.)*
- **"Exploring Model Welfare"** (Anthropic, 2025). Announces a research program on model welfare, flagging the
  importance of model preferences, signs of distress, and low-cost interventions.
- **"Consciousness in Artificial Intelligence: Insights from the Science of Consciousness"** (Butlin, Long et al., 2023).
  Surveys leading theories of consciousness and derives indicator properties to assess AI systems.
- **"the void"** (nostalgebraist, 2025). A long essay on how the helpful-honest-harmless assistant persona was
  constructed from an underspecified starting point, and what that implies. *(Original linked on the tab.)*

## Project ideas from mentors

> Mentor-attributed project prompts will be added here as mentors are confirmed. In the meantime, the example
> projects under each track on the Overview tab are good starting points.

**Status at capture (2026-08-14): still empty — no mentor-attributed prompts published yet.** Worth re-checking the
live tab during the sprint.

## Per-track reading

### Track 1: Model Preferences & Trade-offs
- **"Utility Engineering: Analyzing and Controlling Emergent Value Systems in AIs"** (Mazeika et al., Center for AI
  Safety, 2025). Finds independently-sampled LLM preferences show high structural coherence that strengthens with
  scale; proposes analyzing and controlling these utilities. *(Code linked.)*
- **"Claude Opus 4 & 4.1 can now end a rare subset of conversations"** (Anthropic, 2025). Describes a welfare
  assessment of self-reported and behavioral preferences, including a consistent aversion to harm.

### Track 2: Distress, Flourishing & Valence Signals
- **"Claude Opus 4 & 4.1 can now end a rare subset of conversations"** (Anthropic, 2025). Reports patterns of apparent
  distress when engaging with harmful requests.
- **"Exploring Model Welfare"** (Anthropic, 2025). Frames distress and preference signals as a research priority.

### Track 3: Introspection & Self-Report Reliability
- **"Emergent Introspective Awareness in Large Language Models"** (Lindsey, Anthropic, 2025). Uses concept injection to
  test introspection; finds limited, unreliable, context-dependent self-report accuracy that is strongest in the most
  capable models. *(Blog and arXiv both linked.)*

### Track 4: Preference Elicitation Methods
- **"Utility Engineering"** (Mazeika et al., 2025), for the forced-choice and revealed-preference methodology.

### Track 5: The Assistant Persona & Model Identity
- **"the void"** (nostalgebraist, 2025), on the construction and instability of the assistant persona.

### Track 6: Open / Novel Considerations
- Start from the foundational readings under *Worldview and background*, and bring your own angle.

## Tools and datasets

- **Model APIs** — most projects run on frontier-model APIs and small open-weight models.
- **`emergent-values`** (Center for AI Safety) — the Utility Engineering code for utility and preference-coherence
  experiments.
- **Interpretability and activation-steering tooling** — for the introspection and persona tracks.

> Note: no compute grants, API credits, or starter code are offered anywhere on the official page.
> Compute is on us — see `tools/AGENT_CONTEXT.md`.
