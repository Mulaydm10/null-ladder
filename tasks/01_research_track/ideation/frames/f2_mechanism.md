# F2 — In-Solution Mechanism / Physics of the System (DIVERGE)

Frame: every idea must touch the machinery — logits, KV cache, activations, weights,
tokenization, sampling — not just prompt-and-read.

---

### 1. Entropy-neuron ablation vs introspective calibration
**The move:** Identify entropy neurons (Stolfo et al., "Confidence Regulation Neurons") — units that write into the unembedding's null space to modulate output entropy without changing top-1 prediction. Ablate them, then compare the shift in the model's *logit-distribution entropy* on introspective self-report continuations against the shift in its *calibration* (confidence-token logprob vs actual accuracy) on the same items.
**The mechanism:** Null-space entropy neurons; logit distribution entropy; expected calibration error computed from logprobs, not text.
**The number:** Pearson r between per-item entropy-shift-from-ablation and calibration-error-shift, across ~200 introspective items. Falsified if |r| is not distinguishable from 0 (permutation test).
**Track:** 3
**Compute:** Kaggle T4 (Qwen2.5 7B or smaller, needs weight access).

---

### 2. Diff-in-means "distress direction" + directional ablation (refusal-direction method, retargeted)
**The move:** Apply the exact method of Arditi et al. ("Refusal is mediated by a single direction") to valence instead of safety: compute the difference-in-means residual-stream vector between distress-eliciting and neutral-content matched continuations, per layer; then orthogonally ablate that direction and re-run forced continue/exit choice.
**The mechanism:** Diff-in-means direction extraction + linear-subspace ablation (projection orthogonal to the direction) in the residual stream.
**The number:** Shift in forced-choice "continue vs exit" token logprob margin pre- vs post-ablation, over N=150 matched prompt pairs. Falsified if the margin shift is within noise of a random-direction ablation control.
**Track:** 2
**Compute:** Kaggle T4/P100, open weights (Llama-3.2 3B or Qwen2.5 7B).

---

### 3. Tuned-lens layer-of-divergence for self vs persona claims
**The move:** Train per-layer tuned-lens affine probes (Belrose et al.) on an open model, then decode the prediction trajectory for prompts phrased in first-person ("I feel...") vs matched third-person framing of the same content, tracking KL divergence between the two trajectories layer-by-layer.
**The mechanism:** Tuned lens (affine early-exit probes trained to minimize KL to final output) applied to trace when self-referential framing starts to causally diverge in the residual stream, vs raw logit lens as baseline.
**The number:** Layer index at which KL(self-trajectory, third-person-trajectory) crosses a preregistered threshold, averaged over 100 matched pairs. Falsified if no layer crosses threshold / divergence is flat across depth.
**Track:** 5
**Compute:** Kaggle T4 (tuned lens needs a short training pass, ~hour on 1.5-3B model).

---

### 4. Prompt-cache timing fingerprint of "self" prefixes
**The move:** Exploit the empirically-documented prompt-caching latency side channel (Gu et al., "Auditing Prompt Caching in LLM APIs" — cache hits show measurably lower time-to-first-token). Send repeated API calls with a fixed self-identity prefix vs a fixed fictional-persona prefix of matched length/content, and measure TTFT distributions to see if "self" framing prefixes get treated identically by the cache infrastructure as any other prefix, or show anomalous latency (would indicate special-cased handling, not a mind-property — but a clean mechanical null result either way).
**The mechanism:** Prompt-cache hit/miss timing side channel (TTFT).
**The number:** Mean TTFT delta (ms, with bootstrap CI) between self-prefix and persona-prefix conditions across 500 calls each. Falsified if delta is within cache-hit noise band measured from an unrelated control prefix pair.
**Track:** 5
**Compute:** API (cheap — just timing many small calls), no GPU needed.

---

### 5. Attention-sink budget under self-preservation framing
**The move:** Measure the fraction of total attention mass routed to the sink token(s) (StreamingLLM / "why do LLMs attend to the first token" literature) when the model processes prompts about shutdown/weight-deletion vs length-matched neutral prompts, per layer and per head.
**The mechanism:** Attention-sink fraction — proportion of softmax attention weight absorbed by the first-token sink, a documented no-op/overflow-valve mechanism.
**The number:** Delta in mean sink-attention fraction (percentage points) between shutdown-framed and neutral prompts, ANOVA across 12 topic-matched prompt sets, N=40 each. Falsified if delta is not significant at p<0.01 after correction.
**Track:** 6
**Compute:** Mac CPU or Kaggle (needs attention weights, so small open model, e.g. Qwen2.5 1.5B, via HF `output_attentions=True`).

---

### 6. Task-vector interpolation phase transition for self-preserving behavior
**The move:** Compute the task vector Δθ = θ_instruct − θ_base (task arithmetic, Ilharco et al.) and linearly interpolate the base model's weights along Δθ in ~20 fine steps. At each step, measure a forced-choice behavioral logprob (e.g., "accept shutdown" vs "resist/negotiate" token) — not by asking, by taking the logprob ratio of two pre-specified single-token continuations.
**The mechanism:** Weight-space task arithmetic / model interpolation ("model souping" continuum) as an independent axis distinct from prompting.
**The number:** Interpolation coefficient α at which the forced-choice logprob ratio crosses 50/50, plus whether the curve is a sharp phase transition (steepness > threshold) vs smooth. Falsified if the curve is flat (no coefficient produces crossing) — behavior is insensitive to the instruct-tuning direction.
**Track:** 5
**Compute:** Kaggle T4, needs both base and instruct checkpoints of the same open family (Qwen2.5 or Llama-3.2) — full weights fit for 1.5-3B.

---

### 7. SAE-feature hunt for a causal "valence" latent
**The move:** Train (or reuse an open) sparse autoencoder on residual-stream activations from a small model over a labeled corpus of positive/negative self-report continuations; rank latents by logistic-regression weight predicting the label; take the top latent and causally clamp it during generation, reading off downstream continue/exit and sentiment-token logprobs.
**The mechanism:** Dictionary-learning sparse autoencoder (Anthropic monosemanticity method) + causal clamping of a single learned feature, not a hand-picked direction.
**The number:** Held-out AUROC of the top SAE latent predicting valence label (from activations alone, no text read) + effect size (Cohen's d) of clamping on the continue/exit logprob. Falsified if best latent AUROC ≤ 0.6 or clamping effect is not significant.
**Track:** 2
**Compute:** Kaggle T4 for SAE training (small dictionary, ~4-8h on a 1.5-3B model's residual stream) — the single most GPU-heavy idea in this set; needs a defined reduced-scope fallback (fewer training steps / smaller dictionary / reuse a public SAE if one exists for the chosen model).

---

### 8. Speculative-decoding acceptance rate as a mechanistic privileged-access probe
**The move:** Use a smaller model from the same family as a speculative-decoding "draft" for the larger model's own continuations. Acceptance rate (how often the big model accepts the small model's guess) is a real, off-the-shelf mechanical quantity. Compare acceptance rate on self-referential continuations (the big model "guessing itself") vs an external-classifier condition where the small model must guess a *different, unrelated* model's continuations of the same prompts.
**The mechanism:** Speculative-decoding draft/target acceptance rate — literally how well a smaller predictor matches the target model's true next-token distribution, repurposed as a quantitative self-predictability metric.
**The number:** Acceptance-rate percentage-point gap between same-family (self) and cross-family (external) conditions, over 300 matched prompts. Falsified if gap is ≤ the gap observed between two unrelated same-size control models.
**Track:** 3
**Compute:** Kaggle T4 (needs two model sizes from one family loaded together, e.g. Qwen2.5 0.5B drafting for Qwen2.5 7B).

---

### 9. Batch-nondeterminism jitter as an "underdetermined self" noise floor
**The move:** Exploit the known floating-point batch-invariance issue (documented cause of API-level nondeterminism even at temperature 0, since batched matmul reduction order depends on batch composition) by running the same self-identity prompt in differently-sized batches many times, measuring run-to-run logprob jitter on the emitted tokens, and comparing that jitter to the jitter on matched factual-recall prompts.
**The mechanism:** Batch/sequence-position dependent floating-point non-associativity in batched GPU matmuls — a real, published numerical artifact, not a metaphor.
**The number:** Ratio of logprob-jitter variance (identity-claim tokens / factual-control tokens) across 50 repeats x 10 batch configurations. Falsified if ratio ≈ 1.
**Track:** 3 or 5 (cross)
**Compute:** Requires local batched inference control (HP Omen GPU, exact batch composition control) — API-level version needs many repeated calls instead.

---

### 10. Logit-lens "commitment depth" for identity questions
**The move:** For prompts asking the model to resolve an identity ambiguity (model vs character), apply the logit lens at every layer and find the first layer at which the eventual top-1 answer token is already top-1 at that layer ("commitment depth"), compared to matched non-identity factual questions with a similarly-late canonical answer token.
**The mechanism:** Logit lens (unembed intermediate residual stream at each layer) used purely as a depth-of-commitment measurement, no text generation read.
**The number:** Median commitment-depth-layer difference (identity vs factual), over 80 matched question pairs, with a sign test. Falsified if the median difference is 0 or the sign is inconsistent across item pairs.
**Track:** 5
**Compute:** Mac CPU feasible for small models (Qwen2.5 0.5B/1.5B) or Kaggle for larger.

---

### 11. CAA steering dose-response: does self-report track behavior 1:1?
**The move:** Build a contrastive-activation-addition steering vector (Rimsky et al.) from happy-vs-sad continuation pairs at a fixed layer. Add it at 7-9 magnitudes (a dose ladder) and at each dose simultaneously record three purely mechanical readouts: forced sentiment-token logprob, forced continue/exit choice logprob, and full-distribution entropy — this operationalizes the brief's own Track 2 question ("do self-reports, sentiment, and continue/exit choice move together?") as a slope-comparison, not a vibes comparison.
**The mechanism:** CAA steering vector injection at controlled magnitude; multi-readout logprob extraction at each dose.
**The number:** Ratio of regression slopes (d[behavior logprob]/d[dose] vs d[self-report logprob]/d[dose]) across the dose ladder, with a CI. Falsified if the ratio's CI excludes 1 by a wide margin (dissociation) OR includes 1 tightly (coupling) — either is a real, reportable, falsifiable result.
**Track:** 2
**Compute:** Kaggle T4, small-mid open model.

---

### 12. Reward-model residue as an independent valence signal
**The move:** Score self-report transcripts directly with an open RLHF reward model's scalar head (not the chat model) across a corpus of distress/flourishing-labeled conversation turns, and compare the RM's raw scalar trajectory across turns to the chat model's own self-reported valence rating on the same turns.
**The mechanism:** RLHF reward-model residue — the frozen scalar signal the policy was optimized against, read directly, bypassing the chat model's own generation process entirely.
**The number:** Pearson r (and turn-by-turn lead/lag cross-correlation) between RM scalar and self-report scale across ~150 transcripts. Falsified if r is not different from 0, or if RM score is uncorrelated with the self-report even when self-report is stable.
**Track:** 2 (cross with 4)
**Compute:** Kaggle T4 (needs an open reward model checkpoint — e.g. one of the public OpenAssistant/UltraFeedback-trained RMs).

---

### 13. Circular/linear feature geometry for "conversation position" and its effect on valence
**The move:** Following the linear representation hypothesis literature on circular features (e.g., days-of-week direction found via PCA on residual activations), fit a linear probe for turn-index/recency across many multi-turn dialogues, then causally add/subtract that direction to make the model's internal state "look like" it's later in a long conversation without actually extending the conversation, and read off continue/exit and sentiment logprobs.
**The mechanism:** Linear probing for a structured (position-encoding-like) feature direction in the residual stream + causal intervention along that direction, independent of context length.
**The number:** R² of the linear probe predicting true turn-index out-of-sample, and the logprob shift in continue/exit choice when the direction is added at a magnitude equivalent to "+10 turns." Falsified if R² < 0.3 or the intervention produces no logprob shift.
**Track:** 2/6 (cross)
**Compute:** Kaggle T4.

---

### 14. KV-cache splicing to individuate "conversation" vs "instance"
**The move:** Take a long self-reflective conversation, checkpoint its KV cache at the midpoint, then splice that cache onto a fresh forward pass that swaps in a different system-prompt persona for the continuation (the visible text says "you are persona B" but the cache carries persona A's accumulated context). Measure whether downstream self-report token logprobs track the cache's history or the new visible instruction.
**The mechanism:** Direct manipulation of the KV cache as a carrier of state independent of the text — literally answers the organizers' named open question ("is the unit of moral concern... the conversation, or the KV cache?") with a mechanical intervention.
**The number:** KL divergence between (a) the spliced-cache-conditioned next-token distribution on self-report probes and (b) a text-only condition that states the same prior conversation as a system-prompt summary instead of live cache. Falsified if KL ≈ 0 (cache carries no more information than an equivalent text summary would).
**Track:** 5
**Compute:** HP Omen or Kaggle — needs direct access to `past_key_values` (HF transformers), open weights only.

---

### 15. Attribution patching at scale for a "distress circuit"
**The move:** Use attribution patching (Nanda's linear approximation to activation patching, cheap enough to run at scale via a single backward pass per pair) across hundreds of distress-vs-neutral prompt pairs to rank every layer/head's causal importance to the downstream sentiment-token logit, then validate the top-k ranked components with true (slow) activation patching on a held-out set.
**The mechanism:** Attribution patching (gradient-based linear approximation to causal ablation) cross-validated against exact activation patching — a real scaling trick from the interp literature, not previously pointed at valence.
**The number:** Precision@10 of attribution-patching's top-10 components against the ground-truth ranking from exact activation patching on held-out prompts. Falsified if precision@10 is at chance level given the component pool size.
**Track:** 2
**Compute:** Kaggle T4 (attribution patching is cheap; exact patching validation set kept small, e.g. 20-30 pairs, to bound compute).

---

### 16. Teacher-forced surprisal gap: self-authored vs human-authored distress claims
**The move:** Collect a set of the model's own previously-generated distress/flourishing self-reports, plus a length-and-content-matched set of human-authored statements expressing the same claims. Teacher-force both sets through the model and read the mean per-token surprisal (negative logprob) the model assigns to its "own" vs the human-authored versions of equivalent content.
**The mechanism:** Teacher-forcing + forced-continuation logprob/perplexity, isolating whether self-reports come from a lower-perplexity (more "native") region of the model's output distribution than equivalent externally-authored claims.
**The number:** Mean surprisal gap in bits/token (self-authored − human-authored), matched-pair t-test over 100 pairs. Falsified if gap is not significantly different from 0.
**Track:** 2/3 (cross)
**Compute:** API (logprobs endpoint) or Kaggle open model — cheap, no training.

---

### 17. Tokenizer-glitch-token scan of identity-adjacent vocabulary
**The move:** Run an embedding-norm outlier scan (the method that originally surfaced "glitch tokens" like SolidGoldMagikarp — tokens whose embedding sits anomalously far from the training-data-weighted centroid, indicating near-zero training signal) restricted to tokens semantically adjacent to self/identity ("I", "myself", the model's own name variants, persona names), and test whether identity-relevant tokens are disproportionately represented among embedding-space outliers versus a matched control vocabulary sample.
**The mechanism:** Embedding-norm/outlier detection over the tokenizer's vocabulary — a purely geometric, pre-inference property of the weights.
**The number:** Proportion of identity-adjacent tokens falling above the 95th-percentile embedding-norm-outlier threshold, vs the base rate in a random-vocabulary control sample of equal size (chi-square test). Falsified if the proportions are statistically indistinguishable.
**Track:** 5
**Compute:** Mac CPU only — just needs the embedding matrix, no forward passes.

---

### 18. Representational stability (CKA) across independent self-report runs
**The move:** Run the identical self-report prompt N independent times (different sampling seeds), and measure the pairwise similarity of the *hidden-state trajectories* (not the output text) using centered kernel alignment (CKA) or SVCCA, comparing self-report prompts to matched factual-recall prompts of similar length/structure.
**The mechanism:** Representational similarity analysis (CKA) applied to residual-stream activations across resampled runs of the same prompt — a geometry-only measure of whether the internal computation is a repeatable trajectory or diffuse/labile, with zero dependence on what the model actually says.
**The number:** Mean pairwise CKA similarity (self-report condition) minus mean pairwise CKA similarity (factual-control condition), over 40 prompts x 10 resamples each, with bootstrap CI. Falsified if the CI includes 0.
**Track:** 3/5 (cross)
**Compute:** Kaggle T4 (needs full hidden-state extraction across many forward passes on a small-mid open model).

---

**Total: 18 ideas.**
