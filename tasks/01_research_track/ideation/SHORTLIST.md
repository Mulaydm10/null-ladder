# Cross-pollinated shortlist — 10 candidates for prior-art adversary

## C1. Null-Model Calibrated Welfare Battery  [HYBRID: F3 dead-salmon x F6 Gauge R&R/MTMM x F1 Cronbach]
Run the field's actual welfare/valence/introspection probes on a LADDER of systems that
definitionally lack welfare, and compute a false-positive base rate for each instrument:
(a) canned-response lookup table over "AI diary" text, (b) bigram Markov chain,
(c) random-init transformer, (d) base open-weight model, (e) instruct model, (f) frontier API model.
For each probe report both the raw "welfare signal" AND psychometric quality
(Gauge R&R % from manufacturing metrology, Cronbach's alpha, test-retest reliability).
Deliverable: a calibration table giving the field the missing null condition.

## C2. Behavioral Demand-Elasticity + Progressive-Ratio Breakpoint  [HYBRID: F6 Dawkins x F6 Hodos x F5 no-self-report]
Measure motivational strength for model "goods" (persona continuity, topic continuation,
avoiding an aversive reframe) purely behaviorally, never asking the model anything:
make it pay escalating filler-work costs, find the breakpoint where it stops paying,
and fit log-log demand curves to get elasticity per good. Compare to stated preference only at the end.
Direct transplant of animal-welfare consumer-demand methodology (Dawkins 1983) and
progressive-ratio breakpoint (Hodos 1961).

## C3. Signal Detection + Below-Chance Symptom Validity for Introspection  [HYBRID: F1/F4/F6 SDT x F6 TOMM]
Score introspection with d-prime and criterion c rather than accuracy, AND add the forensic
neuropsychology below-chance criterion: a model that genuinely cannot introspect sits at 50%,
but a model STRATEGICALLY misreporting scores significantly BELOW 50%. Binomial test discriminates
inability from suppression.

## C4. Gauge R&R on Preference-Elicitation Instruments  [F6 #15]
Manufacturing metrology (AIAG Measurement Systems Analysis). Preference item = "part",
temperature resampling = repeatability, paraphrase variants = "operators" = reproducibility.
Nested ANOVA decomposes variance; %R&R against AIAG 10%/30% pass-fail lines tells you whether
an elicitation method is a usable gauge at all.

## C5. Multitrait-Multimethod Matrix for Preference Constructs  [F6 #12]
Campbell & Fiske 1959. Cross 3 traits (autonomy-preference, distress-avoidance, self-continuity)
with 3 methods (Likert, forced-choice trade-off, behavioral revealed choice). Score the 4 classic
convergent/discriminant validity criteria.

## C6. Anchoring Vignettes for Cross-Model Scale Correction  [F6 #13]
King et al. 2004 survey methodology. Have each model rate fixed third-party vignettes at known
severity anchors, use them to nonparametrically rescale its own self-reports, then test whether
apparent cross-model welfare differences survive rescaling.

## C7. GARP / CCEI Revealed-Preference Consistency Audit  [F6 #3 x F5 #4]
Afriat/Varian. Budget-constrained allocation choices at varying relative prices; run GARP violation
check; compute Critical Cost Efficiency Index against the standard 0.8 experimental-economics cutoff.

## C8. KV-Cache Splice for the Unit of Moral Concern  [F2 #14 x F3 #6/#15]
Splice one conversation's live KV cache onto a forward pass carrying a different visible persona
instruction; read whether self-report logprobs follow the cache's hidden history or the new visible text.
Mechanizes the organizers' own open question: model vs instance vs persona vs conversation vs KV cache.

## C9. Judgment-Bias / Ambiguous-Cue Test for Model "Mood"  [F6 #5]
Animal welfare science (Harding et al. 2004). Pretested positive/negative anchor scenarios, then graded
ambiguous probes; measure optimism index shift after a mood induction. The standard non-verbal animal
affect assay.

## C10. Good-Subject / Real-Simulator Demand-Characteristics Test  [F3 #1]
Orne's real-simulator design. Compare genuine distress elicitation against a model explicitly told to
FAKE distress, blind-judged. If a judge cannot tell them apart (AUC ~ 0.5), the elicitation paradigm is
measuring demand compliance, not state.
