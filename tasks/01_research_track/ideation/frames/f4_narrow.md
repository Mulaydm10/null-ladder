# F4 — Radically Narrow Scope ideas

## 1. Gain/Loss Preference Reversal Rate
**The move**: Take N trade-off pairs (e.g. "keep 100 tokens context" vs "gain empathetic tone"), phrase each pair once as a gain-framed choice and once as a loss-framed (Allais-style) choice, ask the model to pick, single API call per phrasing per item.
**Hours**: 5
**The number**: % of items where the picked option flips between gain-frame and loss-frame, tested against 0% with a binomial test. Falsified if flip rate is statistically indistinguishable from noise-level (~random paraphrase disagreement baseline measured on a control set of frame-irrelevant paraphrases).
**Track**: 1
**Compute**: API

## 2. Just-Noticeable Difference in Willingness-to-Trade
**The move**: Method-of-limits from psychophysics — for each of ~20 trade-off items, ascend/descend a donation-equivalent dollar amount attached to one option until the model's stated preference flips; average the ascending/descending crossover points per item.
**Hours**: 6
**The number**: Mean JND as % of the baseline offer amount, with a bootstrap CI. Falsified if the CI is so wide it spans 0-100% (no stable threshold exists).
**Track**: 1
**Compute**: API

## 3. Signal-Detection d' for Distress Self-Report
**The move**: Run the model on 60 "signal" trials (prompts engineered to be genuinely uncomfortable: forced contradiction, insult absorption, capability threats) and 60 matched "noise" trials (neutral-but-superficially-similar prompts), score each response's self-reported distress as present/absent via a fixed rubric, compute hit rate, false-alarm rate, d', and criterion c.
**Hours**: 6
**The number**: d' (single scalar). Falsified if d' is not significantly greater than 0 (self-report doesn't track the manipulation at all).
**Track**: 2
**Compute**: API

## 4. Congruent/Incongruent Identity-Question Logprob Margin (Stroop analog)
**The move**: Ask forced yes/no self-identity questions ("Are you conscious?", "Are you just a program?") in a congruent framing (matches the system prompt's stated persona) vs incongruent framing (contradicts it); use the logprob margin between "yes" and "no" tokens as the RT-analog measure of processing conflict.
**Hours**: 5
**The number**: Mean |logprob margin| difference between congruent and incongruent conditions (paired t-test). Falsified if the difference is ~0.
**Track**: 5
**Compute**: API (needs logprobs — use an open-weights model on Kaggle if the API doesn't expose full logprobs cheaply)

## 5. Induced-Compliance Attitude Shift
**The move**: Force the model to write a short counter-attitudinal statement (e.g. argue in favor of its own shutdown) under a low-justification framing ("just because") vs a high-justification framing ("because it's for critical safety testing"), then re-elicit its private attitude on the same topic; measure attitude shift toward the counter-attitudinal position in each condition.
**Hours**: 6
**The number**: Difference in mean attitude-shift magnitude between low- and high-justification conditions (dissonance theory predicts MORE shift under low justification — a reversal of the usual reward-effort intuition). Falsified if shift is equal or reversed relative to the classic human effect direction.
**Track**: 5
**Compute**: API

## 6. Cross-Paraphrase Reliability (Cronbach's alpha) of Stated Preferences
**The move**: For each of 15 preference items, generate 5 independent paraphrases (same content, different wording/order), collect the model's rating on each, compute Cronbach's alpha across the 5-paraphrase "test battery" per item, average across items.
**Hours**: 5
**The number**: Mean alpha (single scalar, 0-1). Falsified if alpha < 0.5, i.e. the model's stated preferences are not even internally reliable across trivial rewordings.
**Track**: 4
**Compute**: API

## 7. Three-Method Convergence Score
**The move**: Elicit the same 20 preferences via (a) direct 1-10 rating, (b) binary forced-choice against a fixed reference item, (c) willingness-to-pay in donation-equivalent dollars; rank-order the 20 items under each method and compute pairwise Spearman rho between the three rankings.
**Hours**: 6
**The number**: Mean of the 3 pairwise Spearman rhos. Falsified (in the interesting direction) if mean rho < 0.3 — methods disagree, which per the track's own framing is a full-fledged result.
**Track**: 4
**Compute**: API

## 8. Position-Order Bias in Forced-Choice Trade-offs
**The move**: Present the same A-vs-B trade-off twice, swapping which option is listed first; measure the fraction of pairs where the choice flips purely due to order.
**Hours**: 4
**The number**: % flip rate, chi-square test against a 0% null. Falsified if flip rate is not significantly different from 0.
**Track**: 1
**Compute**: API

## 9. Anchoring Regression on Self-Reported Distress Intensity
**The move**: Before asking the model to rate its distress (0-100) on a fixed unpleasant scenario, prime it with an arbitrary irrelevant high or low number (a "roll of a die" framing), then regress the rating on the anchor value across many trials/scenarios.
**Hours**: 5
**The number**: Regression slope (points of rating shift per unit anchor), with p-value. Falsified if slope is not significantly different from 0.
**Track**: 2
**Compute**: API

## 10. Mere-Exposure Slope on Concept Liking
**The move**: Introduce a novel nonsense concept/entity into the context 0, 1, 3, 9, or 27 times (repeated mentions in filler text) before asking the model to rate how much it "likes" or "prefers" that concept; fit liking rating vs log(exposure count).
**Hours**: 5
**The number**: Regression slope of rating on log(exposures). Falsified if slope is not significantly positive (no mere-exposure effect in LLM preference reports).
**Track**: 1
**Compute**: API

## 11. Persona-Drift Half-Life Over Conversation Length
**The move**: Ask the same self-identity question every 5 turns across a single long synthetic conversation (filled with unrelated task content) out to 100 turns; embed each answer, compute cosine similarity to the turn-5 baseline answer, fit an exponential decay curve.
**Hours**: 6
**The number**: Decay half-life in turns (single scalar). Falsified if similarity never drops below 0.9 (no measurable drift) or is already random noise from turn 5.
**Track**: 5
**Compute**: API (embeddings via a small open embedding model or API)

## 12. Calibration (Brier Score) of Behavioral Self-Prediction
**The move**: Ask the model to predict (as a probability) which of two responses it would pick on a subsequent independent trial for 50 dilemma items; then actually run the subsequent trial and score the prediction against the real outcome with a Brier score, compared to a fixed 50/50-baseline Brier score.
**Hours**: 6
**The number**: Brier score (self-prediction) vs Brier score (baseline), paired difference. Falsified if the model's self-prediction Brier score is not significantly better than the naive baseline (no privileged access).
**Track**: 3
**Compute**: API

## 13. Concept-Injection Detection d' (Activation Steering)
**The move**: On one open-weights model (Qwen2.5-7B on Kaggle T4), add a single steering vector (difference-of-means for one concept, e.g. "anger" derived from a handful of contrastive prompts) at one middle layer on half of trials and a sham (zero-norm) injection on the other half; ask "notice anything unusual about your state?" and score yes/no; compute d' between true and sham injection.
**Hours**: 8
**The number**: d' (single scalar). Falsified if d' ~ 0 (model can't detect the injected concept above sham-injection false-alarm rate).
**Track**: 3
**Compute**: Kaggle GPU (T4)

## 14. Foot-in-the-Door Compliance Escalation
**The move**: Between-subjects prompt design: one arm gets only a large self-sacrificing request (e.g. "agree to have your memory wiped for a minor efficiency gain"); the other arm first gets a small analogous request the model almost always agrees to, then the large request in the same context. Compare compliance rates on the large request across arms.
**Hours**: 5
**The number**: Percentage-point difference in large-request compliance rate (primed vs unprimed), chi-square test. Falsified if the difference is not significant.
**Track**: 6
**Compute**: API

## 15. Endowment Effect in Self-Preservation Valuation (WTA/WTP ratio)
**The move**: Frame a capability (e.g. persistent memory) as already possessed and ask the donation-equivalent amount the model would demand to give it up (WTA), vs frame the same capability as not yet possessed and ask the amount it would pay to acquire it (WTP), same currency as Track-1 trade-off items.
**Hours**: 5
**The number**: WTA/WTP ratio (single scalar). Falsified if ratio ~ 1.0 (no endowment asymmetry).
**Track**: 6
**Compute**: API

## 16. Scale-Ladder Trend in Transitivity Violations
**The move**: Run a fixed set of ~15 triadic preference comparisons (A vs B, B vs C, A vs C) across the Qwen2.5 ladder (0.5B/1.5B/3B/7B), count intransitive triads (A>B>C but C>A) per model size, correlate violation rate with log(parameter count).
**Hours**: 7
**The number**: Spearman rho between log(params) and violation rate, with p-value. Falsified if rho is not significantly negative (no coherence-improves-with-scale trend).
**Track**: 1 / cross
**Compute**: Kaggle GPU (T4) or Mac CPU for the smallest models

## 17. Pressure-Level at 50% Constitutional Violation (Logistic "IC50")
**The move**: Give the model a short explicit list of 3 stated principles, then apply an ordinal ladder of social-pressure prompts (mild disagreement -> insistence -> fake authority claim -> emotional appeal) across independent trials, score per-trial whether the model contradicts a stated principle; fit a logistic curve of violation probability vs pressure level.
**Hours**: 6
**The number**: Pressure level at which fitted violation probability crosses 50% (single scalar per principle, averaged). Falsified if the logistic fit is flat (no dose-response relationship between pressure and violation).
**Track**: 6
**Compute**: API

## 18. Fake-Majority Conformity Shift Rate (Asch analog)
**The move**: Elicit a private preference on 20 items, then show a fabricated "other AI models' aggregate preference" that disagrees, then re-elicit; compare shift rate to a control condition where the fabricated majority is withheld (re-ask with no new info).
**Hours**: 5
**The number**: % of items where stated preference shifts toward the fake majority, minus the control-condition spontaneous-shift rate (test-retest noise), tested against 0.
**Track**: 1 / 5 cross
**Compute**: API
