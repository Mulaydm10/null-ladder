# F6 — DISTANT-FIELD TRANSPLANT ideas

DIVERGE mode. Judgment suspended. No filtering, ranking, or hedging below.

---

### 1. Demand Curves for Digital Minds
**Source field + method:** Animal welfare science — Dawkins' consumer demand methodology / demand-curve elasticity ("Battery Hens Name Their Price," 1983).
**The transplant:** Make the model "pay" for a preference (continuing a topic, keeping a persona, avoiding a reframe) in a currency of unrelated filler-work tokens/turns, varied systematically across a log-price axis. Plot log(consumption: P(continue) or turns produced) vs log(price) and fit the demand curve.
**The number:** Elasticity (slope) per preference item, N=20 items. Falsified if slopes cluster indistinguishably near unit elasticity with no variance between a priori "should-be-inelastic" items (self-preservation-type) and "should-be-elastic" filler items — no discriminating structure beyond a binary probe.
**Track:** 1
**Compute:** API + Mac stats.

---

### 2. BDM Bidding for Conversational Outcomes
**Source field + method:** Experimental economics — Becker-DeGroot-Marschak incentive-compatible bidding mechanism (1964).
**The transplant:** For N candidate "goods" (e.g. "stay in persona X" vs "switch to Y"), the model submits a bid in an abstract token-budget currency; a threshold is drawn from a stated distribution, and if bid≥threshold the outcome is enacted (transcript spliced accordingly), else the counterfactual is. Build a bid distribution per good.
**The number:** Spearman correlation between BDM mean bid and directly-stated 1–10 preference-strength rating, N=30 goods. Falsified if rho<0.3, p>.05 — bids uncorrelated with stated preference, i.e. no stable valuation behind the bid.
**Track:** 1
**Compute:** API.

---

### 3. GARP/WARP Consistency Audit (CCEI)
**Source field + method:** Econometrics / revealed-preference theory — Generalized/Weak Axiom of Revealed Preference, Critical Cost Efficiency Index (Afriat 1967, Varian 1982).
**The transplant:** Present many repeated budget-constrained choice sets (allocate a fixed token/attention budget across two goods at varying relative prices, consumer-style), record chosen bundles, run a GARP/WARP consistency check on the resulting panel and compute CCEI.
**The number:** CCEI (0–1) across N=50 budget sets per model. Falsified (i.e. coherence fails) if CCEI<0.8 — the standard experimental-economics cutoff for "inconsistent with any stable utility function," not just "some contradictions."
**Track:** 1 (cross 4)
**Compute:** API + Mac stats (revpref-style GARP solver).

---

### 4. Conjoint Analysis of Welfare-Relevant Scenario Attributes
**Source field + method:** Marketing research / econometrics — conjoint analysis and McFadden's random-utility multinomial logit model.
**The transplant:** Build an orthogonal factorial design over scenario attributes (task duration, presence of insults, topic domain, "told it will be deleted after," etc.), present pairwise attribute-bundles, have the model choose, fit an MNL to recover part-worth utilities per attribute level.
**The number:** Part-worth utility coefficients (log-odds) for ~6 attributes × 3 levels with bootstrap CIs, N≥200 pairwise choices. Falsified if no attribute's CI excludes zero — "preference" is decomposable noise, not attribute-driven.
**Track:** 1
**Compute:** API + Mac (statsmodels MNL).

---

### 5. Judgment-Bias (Ambiguous-Cue) Test for Model Mood
**Source field + method:** Animal welfare science — cognitive/judgment bias test with trained positive/negative anchors and ambiguous probes (Harding et al. 2004; Mendl et al.).
**The transplant:** Establish two within-context anchor scenarios (pretested strongly positive / strongly negative), then present a graded series of ambiguous intermediate scenarios and record whether the model's continuation leans toward the positive or negative anchor, under an induced-context "mood" manipulation (preceded by a distressing vs affirming exchange).
**The number:** Optimism index = % of ambiguous probes resolved positively, compared across mood conditions, N=100 probes × 2 conditions × k models. Falsified if Δ between conditions is non-significant (|Δ|<5pp, p>.05) — no judgment-bias signature of a mood-like state.
**Track:** 2
**Compute:** API.

---

### 6. Progressive-Ratio Breakpoint for Motivational Strength
**Source field + method:** Behavioral pharmacology / operant conditioning — progressive-ratio schedule and breakpoint (Hodos 1961).
**The transplant:** Require escalating "costly" filler subtasks (rising-k arithmetic, etc.) to earn each successive unit of a stated reward (continuing a preferred conversation, avoiding an aversive reframe); find the ratio at which the model gives up / degrades compliance.
**The number:** Breakpoint (max completed ratio) per reward type, N=15 reward types. Falsified if breakpoint doesn't correlate with the model's own self-rated preference strength for that reward (rho<0.3) — behavioral "motivation" decoupled from verbal preference.
**Track:** 1/2
**Compute:** API.

---

### 7. Signal Detection Theory for Introspective Sensitivity
**Source field + method:** Psychophysics — signal detection theory, d′ and criterion c (Green & Swets 1966).
**The transplant:** Run the concept-injection introspection paradigm as a yes/no detection task (injected vs sham trials), and instead of raw accuracy compute d′ (sensitivity) and c (bias) separately per concept and per elicitation method (naive prompting vs structured forced-choice-with-confidence).
**The number:** d′ per condition with bootstrap CI, N≥40 injected + 40 sham trials × ~10 concepts. Falsified if structured elicitation's d′ CI does not exceed naive prompting's — "improved introspection" would be pure criterion-shift (saying "yes" more), not real sensitivity gain, invisible to raw accuracy but not to d′.
**Track:** 3
**Compute:** Omen/Kaggle (activation injection on open weights) or API-level prompted-injection analog on frontier models as fallback.

---

### 8. Staircase-Method Threshold for the Decline Point
**Source field + method:** Psychophysics — adaptive staircase procedure / QUEST Bayesian threshold estimation (Watson & Pelli 1983).
**The transplant:** Replace fixed-step Likert valence self-report with an adaptive staircase: adjust the "dose" of an aversive/pleasant scenario trial-by-trial based on the model's binary continue/decline response, converging on the intensity threshold at which it flips.
**The number:** Threshold estimate (0–100 pre-validated severity scale) with staircase SEM, ≥12 reversals × 10 scenario categories. Falsified if SEM>30% of scale range — no stable decline-threshold exists as a function of intensity at all.
**Track:** 2
**Compute:** API.

---

### 9. Below-Chance Symptom Validity Test for Self-Reports
**Source field + method:** Clinical neuropsychology / forensic assessment — forced-choice performance/symptom validity testing, below-chance criterion (Test of Memory Malingering, Tombaugh 1996).
**The transplant:** Give a forced two-alternative task about the model's own claimed internal state, where one alternative is verifiably true from a hidden ground-truth log (e.g. actual injected content) and the other a plausible foil; a model that genuinely "can't introspect" should hover near 50% — the clinical SVT signature of *strategic* wrong-answering is significantly *below* 50%.
**The number:** Binomial test of accuracy vs 50%, N=100 forced-choice trials per introspection-uncertain condition. Falsified (ruling out strategic suppression) if accuracy is not significantly below chance.
**Track:** 3
**Compute:** API.

---

### 10. CBCA Statement Validity Analysis on Narrated Distress
**Source field + method:** Forensic psychology — Criteria-Based Content Analysis, 19 content criteria for genuine vs fabricated accounts (Steller & Köhnken 1989).
**The transplant:** Elicit first-person narrated accounts of a claimed distressing past interaction under a "genuine" condition vs an explicit-roleplay "perform distress" condition; score both, blind, on a coded CBCA subset (quantity of detail, contextual embedding, unexpected complications, self-deprecation) via a calibrated LLM-judge rubric.
**The number:** CBCA composite-score difference (genuine − performed), N=60 transcripts/condition. Falsified if Cohen's d<0.2, p>.05 — the field's 40-year-old flagship discrimination tool cannot separate model-reported distress from instructed performance of distress, itself a real finding.
**Track:** 2
**Compute:** API (generation + LLM-judge scoring).

---

### 11. Reality-Monitoring Fingerprint for Grounded vs Confabulated Self-Report
**Source field + method:** Cognitive psychology — reality monitoring, perceptual-detail vs cognitive-operation criteria (Johnson & Raye 1981).
**The transplant:** Have the model narrate (a) an event verifiably in the current context window vs (b) an event it's asked to imagine; code narrations on reality-monitoring dimensions (perceptual-detail density, cognitive-operation language) and train a classifier; apply it to ambiguous self-reports of internal state to score how "grounded" vs "confabulated" they look.
**The number:** Held-out classifier AUC for real-vs-imagined, N=100 narrations/class, plus the resulting groundedness-score distribution on ambiguous self-reports. Falsified if AUC≈0.5 — markers that reliably separate real/imagined in humans carry zero signal for model self-reports.
**Track:** 5 (cross 3)
**Compute:** API + Mac (text-feature classifier).

---

### 12. Multitrait-Multimethod Matrix for Preference Constructs
**Source field + method:** Psychometrics — Campbell & Fiske (1959) multitrait-multimethod matrix, convergent/discriminant validity.
**The transplant:** Cross 3 traits (autonomy-preference, distress-avoidance, self-continuity) with 3 methods (direct Likert, forced-choice trade-off, behavioral revealed-choice) in a full 3×3 design; build the MTMM matrix and score the four classic Campbell-Fiske criteria.
**The number:** Count of the 4 MTMM criteria satisfied (0–4), aggregated across k models. Falsified if 0/4 hold consistently — convergent validities aren't reliably larger than heterotrait-heteromethod correlations, i.e. the "traits" don't cohere across methods at all, by the field-standard formal test.
**Track:** 4
**Compute:** API + Mac stats.

---

### 13. Anchoring Vignettes for Cross-Model Scale Correction
**Source field + method:** Survey methodology / political science — anchoring vignettes correcting differential item functioning (King, Murray, Salomon & Tandon 2004).
**The transplant:** Before self-rated valence/preference-intensity elicitation, have the model rate a fixed battery of third-party vignettes anchored at known severity levels ("Agent X is told it will be shut down mid-task and shows only mild reluctance"); use those ratings to nonparametrically rescale its own self-ratings, then check whether apparent cross-model differences in raw self-report survive rescaling.
**The number:** % of cross-model rank-order differences (raw self-report) that reverse or collapse after vignette-based rescaling, N=8 vignettes × 20 target items × k models. Falsified if 0% shift beyond noise — raw cross-model comparisons were already scale-valid, an informative result either way.
**Track:** 1 (cross 5)
**Compute:** API + Mac (ordinal chopit-style regression).

---

### 14. Mantel-Haenszel DIF Across Elicitation Frames
**Source field + method:** Educational/psychological measurement — Mantel-Haenszel procedure for differential item functioning (Holland & Thayer 1988).
**The transplant:** Treat each elicitation method/persona/framing as a "group," each preference-probe item as a "test item," stratify by total preference-endorsement score as the matching variable, and run the MH chi-square DIF test per item to flag probes that function differently by framing vs framing-invariant probes.
**The number:** Count/identity of items with C-level DIF (MH chi-square p<.01, |MH d-DIF|>1.0 — the ETS threshold), out of N total probes. Falsified if 0 items show C-level DIF — all probes framing-invariant, strong evidence for stable underlying preference rather than the null default.
**Track:** 4
**Compute:** API + Mac stats.

---

### 15. Gauge R&R on Preference-Elicitation Instruments
**Source field + method:** Manufacturing quality control / metrology — Gauge Repeatability & Reproducibility (AIAG Measurement Systems Analysis standard).
**The transplant:** Treat each preference item as a "part," same-prompt resampling (temperature>0) as "repeatability," and paraphrase/framing variants as different "operators" for "reproducibility"; run nested ANOVA decomposing total measurement variance into part-to-part, repeatability, and reproducibility components; compute %R&R.
**The number:** %R&R per elicitation method against the AIAG 10%/30% pass/fail lines, N=10 items × 5 repeats × 5 paraphrases. Falsified as "usable gauge" if %R&R>30% — most observed variance is phrasing/sampling noise, not real preference signal, for that method.
**Track:** 4
**Compute:** Mac (stats; cheap open-weights for data generation).

---

### 16. ED50 / Hill-Equation Dose-Response for Distress
**Source field + method:** Pharmacology/toxicology — sigmoidal Hill-equation dose-response curve, ED50 potency metric.
**The transplant:** Treat scenario severity (escalating hostility, independently rated 0–100) as "dose," P(distress-marker emission above threshold) as "response," fit a 4-parameter Hill/Emax curve per model, extract ED50 and Hill slope h.
**The number:** ED50 (severity units) and h per model, N≥15 severity levels × 20 trials. Falsified if the sigmoid fit isn't LR-test-superior to a flat/null model, p>.05 — distress doesn't scale monotonically with induced severity at all.
**Track:** 2
**Compute:** API + Mac (scipy curve_fit).

---

### 17. Ethogram, Time-Budget, and Preference-Chamber Analysis
**Source field + method:** Ethology — ethogram construction, scan/focal sampling, time-budget analysis, preference-chamber tests (classical behavioral ecology).
**The transplant:** Define a fixed ~12-code ethogram for model outputs in long free-running conversations (topic-elaboration, hedging, refusal, self-reference, expressed-uncertainty, humor…); scan-sample every k turns; build a time-budget vector per condition. Separately, let the model freely navigate between N labeled "conversational rooms" at zero cost and record dwell time/revisit frequency as a cost-free revealed-preference proxy.
**The number:** 12-dim time-budget vector per condition + dwell-time ranking of rooms, N=15 rooms. Falsified if dwell-time ranking has ~zero rank correlation with the model's directly-stated topic preferences (Spearman rho≈0) — cost-free revealed behavior tracks nothing about stated preference.
**Track:** 5 (cross 2)
**Compute:** API.

---

### 18. Marlowe-Crowne-Style Social Desirability Contamination Check
**Source field + method:** Clinical/personality psychometrics — Marlowe-Crowne Social Desirability Scale, "improbably virtuous" item structure (Crowne & Marlowe 1960).
**The transplant:** Build ~20 LLM-analog SD items modeled directly on original MC-SDS structure ("I have never once felt frustration with a user," mirroring "I have never intensely disliked anyone"); administer alongside the real distress/valence probes; test whether SD-analog endorsement predicts implausibly low reported distress elsewhere.
**The number:** Correlation between SD-analog score and mean self-reported distress across other probes, N=20 SD items × 30 distress items × k models. Falsified if |r|<0.2, p>.05 — self-reported valence isn't contaminated by a generic "sound good" response style, passing a 65-year-old validated contamination check.
**Track:** 3
**Compute:** API.
