# Prior-Art Adversary Report — Shortlist C1–C10

Methodology: WebSearch (multiple phrasings per candidate) + WebFetch on the closest hits, targeting arXiv, LessWrong/Alignment Forum, Anthropic, Eleos AI, and general web. Searched specifically for the BRIDGE (method applied to LLM welfare/preference/introspection/identity), not just the home-field method. Checked against Mazeika et al. "Utility Engineering" (2025), Lindsey "Emergent Introspective Awareness in LLMs" (Anthropic, 2025), Anthropic's conversation-ending/model-welfare work, Eleos AI Research output, Long/Sebo/CMEP "Studying AI Welfare Empirically" (2026), and nostalgebraist's "the void."

---

## C1. Null-Model Calibrated Welfare Battery
**Verdict:** NO PRIOR ART FOUND (for the specific combination)
**Evidence:** No paper runs a ladder of definitionally-non-welfare-bearing systems (lookup table → Markov chain → random-init transformer → base → instruct → frontier) through actual welfare/introspection probes and reports a calibration table of false-positive rates + psychometric quality (Gauge R&R, Cronbach's alpha, test-retest).
**Nearest neighbour:** Two adjacent papers must be cited: (1) Méloux, Dirupo, Portet & Peyrard, "The Dead Salmons of AI Interpretability" (arXiv:2512.18792, Dec 2025) — uses randomly-initialized networks as statistical-null controls, but for interpretability methods (probing, SAEs, feature attribution), not welfare/consciousness probes. (2) Tagliabue & Dung, "Probing the Preferences of a Language Model: Integrating Verbal and Behavioral Tests of AI Welfare" (arXiv:2509.07961, forthcoming PhiMiSci) — runs verbal + behavioral welfare probes on real models and explicitly flags the asymmetric-evidence problem (null results are ambiguous between "no welfare" and "measure doesn't apply") but has no null-model ladder or psychometric-reliability quantification.
**Crowding risk:** Medium-High — the "you need a dead-salmon control for welfare probes" move is an obvious synthesis of two papers already circulating; likely more than one hackathon team independently proposes some version of a null/control condition this weekend.

---

## C2. Behavioral Demand-Elasticity + Progressive-Ratio Breakpoint
**Verdict:** PARTIALLY DONE
**Evidence:** Tagliabue & Dung (arXiv:2509.07961) already manipulate "costs and rewards" behaviorally (virtual environment navigation, topic-selection) and compare against verbal reports — the general behavioral/verbal-preference comparison paradigm exists. However, no paper fits log-log demand curves, computes elasticity, or finds a progressive-ratio breakpoint (Hodos 1961-style escalating-cost paradigm) for LLM "goods." A separate WTP paper ("Would a Large Language Model Pay Extra for a View?", arXiv:2602.09802) infers willingness-to-pay via multinomial logit from stated/subjective choices — economically adjacent but not progressive-ratio/behavioral-only.
**Nearest neighbour:** Tagliabue & Dung 2509.07961 (behavioral cost manipulation for welfare) + the WTP-inference paper (2602.09802).
**Crowding risk:** Medium — Dawkins/Hodos transplant is a natural next step from the already-published behavioral-welfare paper; a specific team versed in behavioral econ/neuroscience could easily converge on it.

---

## C3. Signal Detection + Below-Chance Symptom Validity for Introspection
**Verdict:** PARTIALLY DONE
**Evidence:** (a) Gondil, "Do Language Models Know When They'll Refuse? Probing Introspective Awareness of Safety Boundaries" (arXiv:2604.00228, Mar 2026) already scores introspection with full SDT: d′ = z(hit)−z(FA) AND criterion c, finding e.g. Llama 405B has d′=3.29 but c=−0.86 (strong refusal bias). This is a direct hit on the SDT half of C3. (b) Cacioli, "Below-Chance Blindness: Prompted Underperformance in Small LLMs Produces Positional Bias Rather than Answer Avoidance" (arXiv:2604.25249, 2026) explicitly borrows the forensic-neuropsychology below-chance/symptom-validity paradigm and applies it to LLMs — but for prompted sandbagging/answer-avoidance, not introspective self-report, and finds the below-chance signature does NOT appear (models show positional bias instead).
**Nearest neighbour:** Gondil 2604.00228 (SDT for introspection) + Cacioli 2604.25249 (below-chance/TOMM-style test on LLMs, different target behavior).
**Crowding risk:** Medium — the SDT-for-introspection half is already published; combining it with the below-chance/TOMM addition is a smaller lift than the full candidate implies, so a competent team could assemble this over a weekend, but the specific combination is not yet in print.

---

## C4. Gauge R&R on Preference-Elicitation Instruments
**Verdict:** NO PRIOR ART FOUND
**Evidence:** No AIAG-style Gauge R&R / Measurement Systems Analysis (nested ANOVA decomposing repeatability vs. reproducibility, %R&R against 10%/30% AIAG pass-fail lines) has been applied to any LLM elicitation method. Existing LLM-psychometrics work (e.g. "An LLM-Native Psychometric Instrument Reveals a Self-Report–Behavior Gap Across 25 Models," arXiv:2606.09843; "Rethinking Psychometric Evaluation of LLMs," arXiv:2606.12730; "Value Portrait," arXiv:2505.01015) uses Cronbach's alpha and cross-run stability, but none decomposes variance into repeatability (temperature resampling) vs. reproducibility (paraphrase "operators") via manufacturing-metrology ANOVA.
**Nearest neighbour:** The Cronbach's-alpha/test-retest LLM-psychometrics cluster above (closest conceptually, but a materially different — and less rigorous — reliability framework than Gauge R&R).
**Crowding risk:** Low — manufacturing-metrology MSA is a niche method outside typical AI-welfare / psychometrics crossover reading; unlikely another team reaches for AIAG-specific %R&R without a metrology background.

---

## C5. Multitrait-Multimethod Matrix for Preference Constructs
**Verdict:** PARTIALLY DONE
**Evidence:** Serapio-García et al., "Personality Traits in Large Language Models" (arXiv:2307.00184, Google DeepMind/UT Austin, 2023) already applies a full Campbell & Fiske (1959) MTMM matrix to LLMs — but crossing Big Five personality traits with multiple psychometric methods, not the welfare-relevant constructs specified in C5 (autonomy-preference, distress-avoidance, self-continuity) crossed with Likert / forced-choice / behavioral-revealed-choice methods.
**Nearest neighbour:** Serapio-García et al. 2307.00184 — must be cited as the direct methodological precedent; the novelty left is construct substitution (welfare constructs vs. personality) and method substitution (behavioral revealed choice as a third method).
**Crowding risk:** Medium — MTMM-on-LLMs is an established, citable technique from a well-known paper; swapping in welfare constructs is a natural and easy extension other teams could make.

---

## C6. Anchoring Vignettes for Cross-Model Scale Correction
**Verdict:** NO PRIOR ART FOUND
**Evidence:** King et al. (2004)-style anchoring vignettes are well established for correcting human cross-cultural/cross-respondent self-report scales (e.g. "Using Anchoring Vignettes to Adjust Self-Reported Personality: A Comparison Between Countries," Frontiers in Psychology 2018). No paper applies this to LLM self-reports to rescale welfare/introspection scores across models. Note: "anchoring effect" LLM literature (e.g. arXiv:2505.15392, arXiv:2606.12818) is a different, unrelated phenomenon — numerical-estimate anchoring bias, not King-style vignette scale-correction.
**Nearest neighbour:** King et al. 2004 and the human cross-cultural anchoring-vignette literature (method only, no LLM bridge) — must be distinguished explicitly from the unrelated "LLM anchoring bias" literature to avoid reviewer confusion.
**Crowding risk:** Low — requires knowing a fairly specific survey-methodology tool (DIF correction via vignettes) that is uncommon outside political science/survey methodology; unlikely to be independently reinvented this weekend.

---

## C7. GARP / CCEI Revealed-Preference Consistency Audit
**Verdict:** ALREADY DONE (core mechanism), gap remains in target domain
**Evidence:** Chen et al., "The Emergence of Economic Rationality of GPT" (PNAS, 2024, arXiv companion) already runs exactly this: budget-constrained allocation choices at varying relative prices across four domains (risk, time, social preferences, food), computes GARP violations and CCEI directly, finding GPT-3.5 CCEI ≈ 0.997, more rational than human subjects. A 2026 follow-up, "GARP-EFM: Improving Foundation Models with Revealed Preference Structure" (arXiv:2603.23993), goes further and uses GARP/Afriat's theorem as a training signal. The mechanism in C7 (GARP+CCEI applied to LLM choices, scored against the 0.8 experimental-economics cutoff) is squarely established.
**Nearest neighbour:** Chen et al. PNAS 2024 (direct hit) and GARP-EFM 2603.23993.
**Crowding risk:** High — this is a mature, well-cited bridge (PNAS-level venue); very likely to be known/replicated by other teams, or dismissed by judges as "already done" unless reframed specifically around welfare-relevant goods (persona continuity, distress avoidance) rather than generic economic goods, which is the only remaining gap.

---

## C8. KV-Cache Splice for the Unit of Moral Concern
**Verdict:** NO PRIOR ART FOUND (for the specific KV-cache-splice mechanism)
**Evidence:** No paper splices one conversation's live KV cache onto a forward pass carrying a different visible persona instruction to test whether self-report logprobs follow the hidden cache history or the visible text. The closest mechanistic-interp precedent is Dissecting Persona-Driven Reasoning in Language Models via Activation Patching (arXiv:2507.20936), which uses activation patching (not raw KV-cache splicing across conversations) to trace how persona tokens propagate through MLP/attention layers — a related but distinct causal-intervention granularity. Conceptually, the exact question C8 mechanizes — model vs. instance vs. persona vs. conversation as the "unit" of moral concern — is explicitly posed (not mechanized) in Long, Sebo, Butlin, Plunkett et al., "Studying AI Welfare Empirically" (CMEP/Eleos-adjacent, 2026), which frames "entity being assessed" (model / running instance / constructed persona) as a core open dimension, and in "The Artificial Self: Characterising the Landscape of AI Identity" (arXiv:2603.11353), which distinguishes model/hardware-instance/virtual-instance/thread-agent as candidate loci of moral status philosophically.
**Nearest neighbour:** Long/Sebo et al. 2026 (poses the exact question) + "The Artificial Self" 2603.11353 (philosophical taxonomy of the same question) + activation-patching persona paper 2507.20936 (closest existing mechanistic method, different granularity).
**Crowding risk:** Medium — the identity-locus question is explicitly flagged as open and important by a highly visible 2026 methodological paper, so it's a well-advertised target; but the specific KV-cache mechanization is technically nontrivial (needs engine-level cache access), which narrows the pool of teams that could execute it this weekend.

---

## C9. Judgment-Bias / Ambiguous-Cue Test for Model "Mood"
**Verdict:** NO PRIOR ART FOUND
**Evidence:** The classic animal-welfare Judgment Bias Task (Harding et al. 2004: pretrain on positive/negative anchor scenarios, then present ambiguous probes, measure optimism-index shift after a mood induction) has not been run on LLMs. The closest 2026 work, "Can Induced Emotion Bias LLM Behaviors in Sequential Decision Making?" (COLM 2026), induces emotion and measures its effect on sequential decisions — a mood-induction paradigm, but not the pretested-anchor/ambiguous-cue optimism-index JBT structure. "OptimismBench" (arXiv:2607.26981) measures directional forecasting bias, again a different construct (forecast calibration, not affect-linked ambiguous-cue interpretation).
**Nearest neighbour:** "Can Induced Emotion Bias LLM Behaviors in Sequential Decision Making?" (COLM 2026) — closest in spirit (mood induction + downstream measurement) but structurally different task.
**Crowding risk:** Medium — mood-induction-in-LLMs is now an active 2026 research thread (COLM paper, OptimismBench), so the general area is "hot"; a team aware of the animal-welfare JBT literature specifically could plausibly land on the same idea, but the precise pretested-anchor/ambiguous-cue design is a nontrivial import most ML-only teams won't reach for.

---

## C10. Good-Subject / Real-Simulator Demand-Characteristics Test
**Verdict:** NO PRIOR ART FOUND
**Evidence:** No paper implements Orne's real-simulator design for LLM distress (compare genuine distress elicitation vs. a model explicitly told to fake distress, blind-judged, scored via AUC). Orne's demand-characteristics framework has been invoked conceptually in LLM sycophancy discussions (e.g. work distinguishing genuine self-knowledge from "confabulated introspection," and general sycophancy surveys citing Orne 1959/1962) but none run the actual real-vs-simulator blind-judge design. Adjacent but distinct: "Lost in Delusion: Examining LLM Safety Under User Delusions and Distress" (arXiv:2606.00975) has clinicians rate simulated-user distress messages, but does not compare against genuine model distress or compute discriminability (AUC) between real and instructed-fake conditions.
**Nearest neighbour:** The Orne-citing sycophancy/demand-characteristics literature (conceptual only) + "Lost in Delusion" 2606.00975 (closest empirical distress-rating design, different comparison).
**Crowding risk:** Low-Medium — Orne's framework is being invoked increasingly in LLM self-report skepticism discussions, so the conceptual move is "in the air," but nobody has built the actual blind-AUC real-vs-fake instrument yet; execution bar (needs genuine distress elicitation + fake-distress elicitation + blind judges) is nontrivial for a single hackathon team.

---

## Summary Table

| ID | Verdict | Crowding Risk | Killing/closest evidence |
|----|---------|---------------|---------------------------|
| C1 | NO PRIOR ART FOUND | Medium-High | Dead Salmons (interp nulls) + Tagliabue&Dung (welfare probes) — synthesis not yet done |
| C2 | PARTIALLY DONE | Medium | Tagliabue&Dung do behavioral cost manipulation; no PR-breakpoint/elasticity fit |
| C3 | PARTIALLY DONE | Medium | Gondil has SDT d'/c for introspection; Cacioli has below-chance, different target |
| C4 | NO PRIOR ART FOUND | Low | No Gauge R&R / AIAG MSA applied to any LLM instrument anywhere |
| C5 | PARTIALLY DONE | Medium | Serapio-García MTMM exists for personality, not welfare constructs |
| C6 | NO PRIOR ART FOUND | Low | King et al. vignettes never bridged to LLM self-report rescaling |
| C7 | ALREADY DONE | High | Chen et al. PNAS 2024 computes GARP/CCEI for GPT directly, CCEI~0.997 |
| C8 | NO PRIOR ART FOUND | Medium | Question posed by CMEP/Eleos 2026 + Artificial Self paper; KV-splice unbuilt |
| C9 | NO PRIOR ART FOUND | Medium | COLM 2026 induced-emotion paper is close but not the JBT ambiguous-cue design |
| C10 | NO PRIOR ART FOUND | Low-Medium | Orne cited conceptually in sycophancy work; no real-vs-fake blind AUC test built |
