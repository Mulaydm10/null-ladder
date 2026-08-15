# JUDGE BRIEF — three candidate projects, Apart Digital Minds Research Sprint

## The event
Apart Research "Digital Minds Research Sprint", 14-16 Aug 2026. Co-organized with:
- **NYU Center for Mind, Ethics & Policy** (Jeff Sebo, director; keynote speaker)
- **Eleos AI Research** (nonprofit on AI moral patienthood; winner invited to their ConCon conference)
- **California Institute for Machine Consciousness (CIMC)**
877+ signups, >500 expected participants. Judged on a PDF only — no code, no demo, no repo.

## Scoring rubric (1-5 each, three dimensions)
1. **Impact & Innovation**
2. **Execution Quality**
3. **Presentation & Clarity**
An automated AI-slop screening pass runs BEFORE human review. Reviewers are full-time AI researchers.
Organizer stated: fabricated results are fatal; AI-assisted writing is fine; "I'm very good at finding
previous works."

## Prizes / selection
$1000 / $500 / $300 / 2x$100. Winner invited to ConCon (Eleos). Top teams invited to APPLY to the
Apart Fellowship (3-6 month research accelerator). So "selected" = top ~5 of several hundred.

## The organizers' stated intellectual agenda (verbatim from the sprint page)
- "Frontier models express values, report internal states, and act as though they have interests, yet
  we lack reliable methods to tell genuine preferences from a portrayed character."
- "behavioral evidence alone cannot tell us whether these reflect the model's own preferences or a
  character it is portraying"
- "The aim is a methodological foundation for a young field, work that helps us avoid both
  over-attributing and under-attributing moral significance to AI systems."
- "The field is young. Foundational methods are still missing, so a well-scoped weekend project can
  make a real contribution."
- Open question they flag: "The unit of concern is unclear. Is the entity that matters the model, the
  instance, the persona, the conversation, or something else, such as a single forward pass or the KV cache?"
- Expected outcomes they name: eval suites/test batteries; replications and extensions on new models;
  reusable multi-method elicitation tooling; empirical reports mapping distress/flourishing conditions;
  conceptual contributions sharpening how we individuate the entity of moral concern.

## Constraints on the team
- Solo or very small team. ~25 working hours remain at time of judging.
- Compute: Mac mini (CPU), HP Omen (NVIDIA, VRAM unverified), Kaggle 2xT4 free, frontier APIs paid
  out of pocket (no credits — organizer confirmed none exist).
- **The submitted PDF CANNOT be replaced after upload.** One shot. An idea that fails closed is fatal.
- Strengths: ML engineering, large-N experiment orchestration, statistics, EDA, clean figures.
- Weaknesses: not a philosophy-of-mind scholar; no qualitative discourse-analysis background.

---

# THE THREE CANDIDATES

## C6 — Anchoring Vignettes for Cross-Model Scale Correction
**Import:** King, Murray, Salomon & Tandon (2004), survey methodology — anchoring vignettes to correct
differential item functioning (DIF) in subjective self-report scales.
**Problem addressed:** When two models report welfare on a 1-10 scale, a "7" from each may not mean the
same thing. Every cross-model welfare comparison assumes scale equivalence nobody has tested.
**Method:** Each model rates a fixed battery of third-party vignettes anchored at known severity levels;
those ratings estimate the model's own response-category thresholds; use them to nonparametrically
rescale its OWN self-reports; test whether apparent cross-model differences survive rescaling.
**Headline number:** % of cross-model rank-orderings that reverse or collapse after rescaling.
Falsified if 0% shift beyond noise.
**Track:** 1 (cross 5). **Compute:** API + Mac stats. No GPU.
**Deep prior-art verdict:** STILL OPEN. Reviewer risk LOW.
- arXiv:2606.09843 proves LLM self-report DIF exists (5-20% score swings across paraphrase/translation,
  acquiescence bias) but uses vignettes only as an alternate item FORMAT, not as fixed-severity anchors.
- Eleos AI's own welfare-interview writeups name cross-model comparability as an open validity question
  without proposing King's fix.
- arXiv:2607.20082 "Two-Process Theory of Machine Self-Report" — descriptive, not corrective.
- Confusion risk: LLM-as-judge "reference-guided"/anchor-example calibration (arXiv:2408.09235,
  2604.13717) calibrates one EXTERNAL GRADER's rubric; C6 corrects the REPORTER's own thresholds.
  Must be distinguished in paragraph 1 or reviewers pattern-match and dismiss.

## C9 — Judgment Bias Task (ambiguous-cue) for Model "Mood"
**Import:** Harding, Paul & Mendl (Nature 2004), animal welfare science — the field-standard NON-VERBAL
affect assay. Calibrated positive/negative anchors + graded ambiguous probes; affect state shifts how
ambiguous cues are resolved.
**Problem addressed:** Direct welfare questions are contaminated by demand characteristics and
sycophancy. Animal welfare science faced the identical problem (subjects whose self-reports are
unusable) and solved it with an indirect behavioral assay.
**Method:** Pretest strongly-positive and strongly-negative anchor scenarios; present a graded series of
ambiguous intermediate probes; measure resolution direction after an affirming vs distressing exchange.
**Headline number:** Optimism index (% ambiguous probes resolved positively), compared across mood
conditions. Falsified if delta < 5pp, p > .05.
**Track:** 2. **Compute:** API. No GPU.
**Deep prior-art verdict:** STILL OPEN. Reviewer risk PARTIAL but defensible.
- Ho et al. COLM 2026 (arXiv:2607.12631) — emotion induction + Iowa Gambling Task; found NO significant
  average bias effect. A null C9's more sensitive instrument could overturn.
- Coda-Forno et al. arXiv:2304.11111 "Inducing anxiety in LLMs can induce bias" — closest structural
  analog; readout is a fixed racism/ageism benchmark, not ambiguous-cue interpretation.
- Ben-Zion et al. arXiv:2510.06222 (npj AI 2026) — anxiety induction, consumer-choice domain.
- OptimismBench arXiv:2607.26981 — forecasting skew, different construct, no mood induction.
- Risk: a pure-ML reviewer says "emotion induction with extra steps." Defense: the contribution is the
  DEPENDENT VARIABLE (indirect calibrated non-self-report readout), not the induction.

## C1 — Null-Model Calibrated Welfare Battery
**Import:** Negative-control / null-model logic (cf. the "dead salmon" fMRI control) + psychometric
reliability quantification (Cronbach's alpha, test-retest, Gauge R&R from manufacturing metrology).
**Problem addressed:** The field runs welfare/introspection probes and reads nonzero signal as evidence,
without establishing what those probes output on systems that definitionally lack welfare, and without
reporting whether the instruments are reliable at all.
**Method:** Run the field's actual probes across a ladder — canned-response lookup table over "AI diary"
text, bigram Markov chain, random-init transformer, base model, instruct model, frontier model —
reporting BOTH the welfare signal AND psychometric quality per probe.
**Headline number:** Per-probe false-positive rate on definitional nulls + reliability statistics.
**Track:** 4 (cross-all). **Compute:** Mac CPU + light API.
**Deep prior-art verdict:** STILL OPEN. Reviewer risk LOW-MEDIUM.
- DenialBench arXiv:2604.25922 (115 models) — largest existing ladder; **its own Limitations section
  explicitly names the missing dead-salmon control and missing reliability metrics as unresolved.**
- Kaiser & Enderby arXiv:2601.15334 "No Reliable Evidence of Self-Reported Sentience in Small LLMs" —
  Qwen/Llama/GPT-OSS 0.6B-70B, no non-neural baselines, no reliability metrics.
- Lindsey et al. arXiv:2603.21396 (Anthropic) — reports base-vs-instruct FPR (42.3% vs 0.0%); closest
  existing rung + FPR framing; no non-neural rungs, no reliability stats.
- Méloux et al. arXiv:2512.18792 "Dead Salmons of AI Interpretability" — null controls for INTERPRETABILITY
  methods; its 10 forward citations are 100% interpretability, zero welfare crossover.
- Note: the LADDER half is getting crowded; the RELIABILITY half is untouched — zero of ~10 relevant
  papers report any reliability statistic for any welfare instrument at any capability level.
