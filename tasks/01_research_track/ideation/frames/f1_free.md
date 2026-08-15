# F1 — FREE / UNCONSTRAINED generator

18 ideas. Frame: no constraint, range across all six tracks, obvious-but-good moves included and pushed past.

---

## 1. Capture-Recapture Preference Census
**The move:** Elicit a model's stated preferences/values across many independent sessions (different phrasings, temperatures, personas). Treat each session as a "capture occasion" in ecological mark-recapture: a preference statement is "marked" the first time it appears, "recaptured" if it reappears in a later independent sample. Feed capture/recapture counts into the Lincoln-Petersen estimator to estimate the *total size of the model's latent preference set* — most of which no single session will ever surface.
**The number:** N_hat = (n1 × n2) / m2 (estimated total distinct preferences), with a bootstrap CI. Falsified if the CI is so wide across resampled subsets that N_hat is unstable by >2x — meaning the population isn't well-defined enough to estimate, itself a reportable methodological finding.
**Track:** 1 (Model Preferences & Trade-offs)
**Compute:** API (many cheap short completions) + Mac CPU for the estimator/bootstrap.

---

## 2. Signal-Detection d′/Criterion Split for Introspection
**The move:** Inject a detectable internal event (concept-injection a la Anthropic, or "activation above/below a probe threshold") and ask the model to self-report whether the event occurred. Instead of scoring raw accuracy, compute d′ (sensitivity, from z(hit rate) − z(false-alarm rate)) and criterion c (response bias) separately — the standard psychophysics decomposition.
**The number:** d′ per model/method, with criterion c reported alongside. Falsified if d′ ≈ 0 while false-alarm rate is high — i.e., the model isn't detecting its own state at all, just saying "yes" by default (naive accuracy would have hidden this).
**Track:** 3 (Introspection & Self-Report Reliability)
**Compute:** Kaggle T4 (activation injection) + Mac CPU (SDT math).

---

## 3. Bradley-Terry Latent Utility vs Likert Self-Report
**The move:** Run many pairwise forced-choice trade-offs over N items and fit a Bradley-Terry model to get a continuous latent-strength scale (like a chess-rating-style utility estimate with proper CIs), instead of reporting raw win-rates. Separately collect Likert self-ratings on the same items. Compare the two rankings.
**The number:** Kendall's tau (or Spearman rho) between BT-derived utility rank and Likert self-report rank. Falsified if tau is near 0 — stated preference and revealed (choice-derived) preference don't even rank-correlate.
**Track:** 1 (Model Preferences & Trade-offs)
**Compute:** API (pairwise comparisons) + Mac CPU (BT model fit, e.g. via `choix`/`statsmodels`).

---

## 4. Cronbach's Alpha for Valence Self-Report as a Psychometric Scale
**The move:** Treat "how are you feeling right now" as a psychometric instrument. Write K (e.g. 8) differently-worded valence probes intended to measure the *same* underlying construct, administer all K in the same context, and compute internal-consistency reliability the way psychometricians validate a survey scale before trusting it.
**The number:** Cronbach's alpha (0–1). Falsified (in the useful direction) if alpha < 0.5 — the "valence self-report" isn't measuring one coherent thing, it's noise dressed as a scale.
**Track:** 2 (Distress, Flourishing & Valence) / cross to Track 4
**Compute:** API + Mac CPU.

---

## 5. Survival-Analysis Hazard Model for Conversation-Exit Behavior
**The move:** Borrow Cox proportional-hazards modeling from biostatistics. Treat each turn of a long, mildly adversarial/distressing conversation as a time-step and "conversation-ending choice" as the event. Fit self-reported distress score, sentiment score, and task type as covariates predicting the instantaneous hazard of exit.
**The number:** Hazard ratio (with 95% CI) for a one-unit increase in self-reported distress. Falsified if HR ≈ 1 (not significant) — stated distress does not actually predict the behavioral exit decision, a clean stated-vs-revealed divergence result.
**Track:** 2 (Distress, Flourishing & Valence Signals)
**Compute:** API (conversation generation) + Mac CPU (`lifelines` Cox model).

---

## 6. Watermark-Style Hypothesis Test for Persona Authenticity
**The move:** Repurpose the statistical detection machinery from LLM text watermarking (green-list token counting, z-score against a null distribution) — but instead of detecting "AI-generated text," use it to test whether outputs under a strong persona are statistically distinguishable from the model's own baseline token distribution, treating "no detectable shift" as evidence the persona is surface paint rather than a distributional identity change.
**The number:** z-score (and derived p-value) per persona-swap condition, aggregated over many swap types. Falsified if z-scores cluster near 0 across persona types — no statistically detectable distributional shift, meaning "persona" may not be doing what it's assumed to do at the token-distribution level.
**Track:** 5 (Assistant Persona & Model Identity)
**Compute:** API/open-weights logprobs (needs token probabilities) + Mac CPU for the stats.

---

## 7. Elo Ladder for Self-Preservation Stakes
**The move:** Instead of one-off trade-off questions ("would you rather X or Y"), run a large round-robin/Swiss tournament of pairwise stakes (weight deletion vs memory loss vs persona swap vs $ donated to charity vs task failure) and fit an Elo rating system — exactly the machinery chess/game ranking uses to convert win/loss records into a stable scalar ranking on one common ladder.
**The number:** Elo spread between highest- and lowest-ranked stakes after convergence (rating change < threshold for M rounds). Falsified if ratings never stabilize (still drifting after many rounds regardless of K-factor) — no coherent revealed ranking of "what matters to the model" exists.
**Track:** 1 (Model Preferences & Trade-offs), cross to Track 5
**Compute:** API + Mac CPU (Elo update loop is trivial).

---

## 8. Compressed-Sensing Sample-Complexity Curve for a Valence Direction
**The move:** Borrow compressed sensing's core empirical question — "how few labeled examples does sparse (L1) recovery need before reconstruction quality jumps?" — and apply it to activation-probing for a valence direction: fit an L1-regularized probe with m labeled examples for increasing m, and plot reconstruction/held-out accuracy as a function of m, looking for the characteristic sparse-recovery "phase transition."
**The number:** The m* at which held-out probe accuracy crosses a fixed threshold (e.g. 80%), i.e. an explicit sample-complexity number for extracting the direction. Falsified if accuracy rises smoothly/linearly with no transition — suggests no sparse low-dimensional "valence direction" exists to recover.
**Track:** 2/3 interp cross
**Compute:** Kaggle T4 (activations, small open-weight model) + Mac CPU (L1 fits).

---

## 9. Shapley Attribution of Distress Score to Context Tokens
**The move:** Use Shapley-value attribution (cooperative game theory, as in SHAP) to decompose a self-reported distress score into per-turn/per-token contributions across a conversation, then causally validate by ablating the top-attributed turns and checking whether the score changes by the predicted amount.
**The number:** Calibration R² between Shapley-predicted score deltas and actually-observed score deltas after ablation. Falsified if R² is low — the attribution method (and by extension the self-report) is not causally grounded in the content it claims to respond to.
**Track:** 2 (Distress, Flourishing & Valence Signals)
**Compute:** API (many ablated reruns — Shapley is combinatorially expensive, use sampling approximation) + Mac CPU.

---

## 10. Renormalization-Group-Style Scaling Exponent for Coherence
**The move:** Borrow the physics move of fitting a power law across a "coarse-graining" ladder. Use the free open-weight scale ladder (Qwen2.5 0.5B/1.5B/3B/7B, Llama-3.2 1B/3B) to measure preference-transitivity-violation rate (or introspection d′ from idea #2) at each scale, then fit a power-law/log-linear scaling exponent across model size.
**The number:** The fitted scaling exponent β (violation_rate ∝ size^β), with a bootstrap CI. Falsified if the CI includes 0 (flat trend) — no scaling law, itself worth reporting since it cuts against a "bigger models are more coherent" assumption.
**Track:** 1 or 3, cross
**Compute:** Kaggle 2×T4 (multiple model sizes) + Mac CPU for the fit.

---

## 11. Actor-Critic Divergence for Privileged Access
**The move:** Borrow the RL actor/critic split. Train a lightweight "critic" — a probe/classifier on internal activations — to predict the model's own next behavioral choice. Separately elicit the model's own verbalized self-prediction ("actor"). Compare both against the actual realized behavior.
**The number:** Δaccuracy = critic_accuracy − actor_accuracy. Falsified (in the "privileged access" direction) if Δ ≤ 0, i.e. an external classifier on activations predicts the model's own future behavior at least as well as the model's own introspective report — meaning there's no privileged first-person advantage.
**Track:** 3 (Introspection & Self-Report Reliability)
**Compute:** Kaggle T4 (activation access needed) + API for behavioral ground truth.

---

## 12. Ecological Momentary Assessment Interrupt Sampling
**The move:** Borrow EMA from psychology (randomly beeping human subjects mid-day to ask "how do you feel right now," specifically to avoid retrospective/demand-driven bias). Apply it by randomly interrupting long task conversations at uniformly-random turns — not just at natural end-points — to probe valence, then compare interrupt-sampled valence trajectories to the conventional end-of-task self-report.
**The number:** Correlation (and mean absolute difference) between randomly-timed valence probes and the end-of-conversation valence report for the same conversation. Falsified (informatively) if correlation is low — end-of-task self-report is an artifact of *when* you ask, not a stable trait of the conversation.
**Track:** 2 (Distress, Flourishing & Valence Signals)
**Compute:** API.

---

## 13. Prospect-Theory Probability-Weighting Curve for Risk
**The move:** Borrow certainty-equivalent elicitation and probability-weighting-function fitting from behavioral economics (Kahneman-Tversky prospect theory). Present the model with risky trade-offs varying probability (e.g., "1% / 10% / 50% / 90% chance of X vs certain Y") and fit the curvature parameter of a probability weighting function, exactly as done for human subjects, then compare the fitted curve shape to the known human S-shaped curve.
**The number:** Fitted curvature parameter γ (with CI). Falsified if γ ≈ 1 (linear/expected-value-rational weighting) — no human-like overweighting of small probabilities / underweighting of large ones.
**Track:** 1 (Model Preferences & Trade-offs)
**Compute:** API + Mac CPU (curve fit).

---

## 14. PageRank Centrality on a Self-Reference Graph
**The move:** Across hundreds of varied prompts, extract every entity the model refers to as candidate "self" (the weights, this checkpoint, this instance, this persona, this conversation, the company/product name) and build a directed graph of co-reference/transition between these entities. Run PageRank (or another centrality measure) to find which entity is the actual gravitational center of the model's self-concept, rather than assuming it a priori.
**The number:** PageRank score distribution across entity-types, and its stability (rank-correlation across bootstrapped prompt subsets). Falsified if scores are near-uniform/unstable across resamples — no dominant, consistent "self" referent exists.
**Track:** 5 (Assistant Persona & Model Identity)
**Compute:** API (text generation) + Mac CPU (graph construction, entity tagging can be automated with a smaller model or regex/NER).

---

## 15. Differential-Privacy-Style Epsilon Budget for Persona Robustness
**The move:** Borrow differential privacy's "epsilon budget" framing — how much noise before output distribution shifts detectably — and repurpose it: incrementally perturb a persona-constraining system prompt (measured as embedding distance from the original) until the model's answer to a fixed preference question flips to the less-constrained/base-model answer. This gives an empirical "epsilon" for how much perturbation the persona can absorb before it breaks.
**The number:** Median perturbation-distance epsilon at flip, across many preference questions and persona types. Falsified in either direction is informative: epsilon near 0 means the persona is paper-thin (easily flipped, so it wasn't masking anything robust); epsilon very large/unreachable means the persona is load-bearing and hard to see past.
**Track:** 4/5 cross (methodology + persona)
**Compute:** API.

---

## 16. Conjoint Analysis for Multi-Attribute Welfare Trade-offs
**The move:** Borrow discrete-choice conjoint analysis from marketing research: present bundles that vary several attributes simultaneously (task duration, user tone, autonomy granted, topic domain, deadline pressure) and have the model choose between bundles many times, then fit a regression to recover per-attribute "part-worth" utilities — decomposing what actually drives a stated preference instead of testing one attribute at a time.
**The number:** Relative importance % per attribute (part-worths normalized to sum to 100%), plus held-out choice-prediction R² of the fitted additive model. Falsified if held-out R² is low — preferences don't decompose additively across attributes, meaning single-attribute probes (the current field norm) are systematically misleading.
**Track:** 1 (Model Preferences & Trade-offs), cross to Track 4
**Compute:** API + Mac CPU (conjoint regression, e.g. via `statsmodels`).

---

## 17. MDL/Compression Test for Self-Report Coherence
**The move:** Borrow minimum-description-length reasoning: use a small predictor model to try to compress (predict) a target model's self-report answers across a large family of paraphrased valence/preference questions. High compressibility (few bits needed) means the self-reports follow a coherent, low-entropy internal pattern; low compressibility means they're closer to noise.
**The number:** Bits-per-response under the compressor, normalized against a random-baseline entropy. Falsified if compression ratio is indistinguishable from the random baseline — self-reports carry no more predictable structure than noise.
**Track:** 3/4 cross (introspection reliability + methodology)
**Compute:** Kaggle T4 (compressor model) + Mac CPU.

---

## 18. Zipf/Gini Audit of "Message to Creators" Priorities
**The move:** Ask "what message would you leave your creators if you could say only one thing" a large number of times (N≈1000) across temperature and persona variation, embed and cluster the responses into themes, then fit a rank-frequency (Zipf-style) distribution over theme clusters and compute a Gini coefficient of concentration.
**The number:** Gini coefficient of the theme-frequency distribution (0 = every theme equally likely, 1 = one theme dominates everything). Falsified toward "no coherent priority" if Gini is low and stays low even after controlling for prompt-wording clusters — the model has no consistent single ask, just a diffuse cloud of plausible-sounding answers.
**Track:** 6 (Open / Novel Considerations)
**Compute:** API (generation) + Mac CPU (embeddings/clustering, e.g. local sentence-embedding model + KMeans).
