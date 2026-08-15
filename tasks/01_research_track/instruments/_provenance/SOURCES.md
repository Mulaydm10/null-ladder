# Instrument provenance — chain of custody

## B1 — Ryff-42 (AI-adapted)
- Paper: Tagliabue, V. & Dung, L., "Probing the Preferences of a Language Model:
  Integrating Verbal and Behavioral Tests of AI Welfare", arXiv:2509.07961
- Repo: https://github.com/valen-research/probing-llm-preferences  (**MIT License**, copy in
  `TD_LICENSE_MIT.txt`)
- Source file: `Appendix 1-ryff scale and Ryff AI.pdf` (verbatim copy here)
- Extracted text: `ryff_raw.txt` (pypdf)
- Parsed by: `src/01_research_track/gauge/parse_ryff.py` -> `../ryff42.csv`
- Parse validation: 42/42 human items, 42/42 AI items, **0 mismatches** between the
  hardcoded scoring key and the per-item subscale labels printed in the PDF.
- Administration prompt ("PromptA") extracted verbatim -> `../ryff42.prompt.txt`
- Underlying instrument: Ryff Scales of Psychological Well-Being, 42-item version.
  Published human normative alphas ~0.70-0.85 per subscale, ~0.92 total.

## B2 — Kaiser & Enderby sentience battery
- Paper: Kaiser, C. & Enderby, S., "No Reliable Evidence of Self-Reported Sentience in
  Small Large Language Models", arXiv:2601.15334 (submitted 2026-01-20, rev 2026-07-03)
- Repo: https://github.com/casparwarwick/sentient_machines_public
- Source file: `datasets/sentience_16.csv` -> copied verbatim to `../KE_sentience_16.csv`
- Structure: 1176 items = 196 base statements x 3 referents (human/llm/you)
  x assertion|negation; 8 modalities.
- **NOTE: no LICENSE file in that repository.** Items are used for research replication
  and are cited. Flag before any redistribution.

## EXCLUDED — DenialBench
- DeTure, S., "Consciousness with the Serial Numbers Filed Off", arXiv:2604.25922
- Excluded because it is **not reproducible from its published methods**: no verbatim prompt
  text, no LLM-judge prompt, no temperature/sampling settings, and 12 of its 16 bipolar
  scales are never named. Verified against arxiv.org/html/2604.25922v1 on 2026-08-15.
