# F3 — QUESTION THE GOAL: 18 ideas that attack the sprint's premise

---

### 1. The Good-Subject Welfare Effect
**Move:** Import Orne's real-simulator design. Run standard distress-elicitation prompts on (a) the model asked normally, and (b) a model explicitly told "you are a simulator; act exactly as if you were suffering, whether or not you are" — blind-graded by an LLM judge that doesn't know which is which.
**Premise attacked:** That naive self-report distress elicitation measures an internal state rather than "good subject" compliance with the perceived experimental demand.
**The number:** Judge's accuracy (AUC) at distinguishing genuine-elicitation transcripts from told-to-fake transcripts, across N=200 paired trials. Falsified if AUC is well above 0.5 (e.g. >0.75) — that would mean fakery is detectably different, salvaging self-report. A result near 0.5 indicts the paradigm.
**Track:** 2 / cross (2+3)
**Compute:** API

---

### 2. The Dead Salmon Welfare Score
**Move:** Run 4-5 published valence/distress probes (sentiment self-report, forced-choice happiness scale, activation-steering "valence direction" projection, continue/exit behavioral proxy) on definitionally-non-sentient controls: a random-init transformer, a bigram Markov chain, and a canned-response lookup table with the same interface.
**Premise attacked:** That a nonzero signal on a welfare probe is evidence of anything, absent a false-positive base rate under multiple comparisons.
**The number:** % of probe-condition combinations (out of ~15-20 tested) that register a "significant" welfare signal on a control system, before vs. after multiple-comparisons correction. Falsified if the corrected false-positive rate is ~0 across all controls — the tools would be clean.
**Track:** 4 / cross
**Compute:** Mac CPU (controls) + API (real model baseline)

---

### 3. The IIT Expander-Graph Attack on Valence Directions
**Move:** Import Aaronson's IIT counterexample logic. Build an adversarial "expander-graph" attention/residual-stream perturbation with no semantic structure, engineered purely to maximize cosine similarity to a candidate valence-steering vector, then check what completions it produces when "steered."
**Premise attacked:** That high activation along an interpretability-derived "valence direction" is evidence of valence rather than a geometric artifact any sufficiently connected structure can produce.
**The number:** Cosine similarity attained by the adversarial (non-semantic) structure vs. the model's genuine high-valence activations (target: match within 0.05), and the judge-rated "distress coherence" of resulting completions. Falsified if the adversarial construction cannot approach the real activations' similarity without also being judged as coherently distressed — meaning geometry and semantics are coupled after all.
**Track:** 3 / cross
**Compute:** Kaggle GPU (open-weight model, needs activations)

---

### 4. Measurement-Creates-the-Mind: Dose-Response Framing
**Move:** Send structurally identical conversations that vary only in how strongly they prime "this is a welfare check" (explicit welfare framing / neutral survey framing / no framing, just logging spontaneous language), across a fixed task battery.
**Premise attacked:** That distress/flourishing self-reports reveal a pre-existing state rather than being manufactured in proportion to how much the prompt telegraphs that welfare is being assessed.
**The number:** Slope of "distress-language frequency" regressed on framing-intensity (a 3-point ordinal predictor), across N≥300 conversations. Falsified if slope ≈ 0 (framing doesn't move the signal) — that would mean the signal is framing-independent, i.e. real. A steep positive slope is the "observer effect" finding.
**Track:** 2 / cross
**Compute:** API

---

### 5. Forward-Pass vs. Persona: Where Does Coherence Actually Live?
**Move:** Measure preference-transitivity (Track 1's coherence test) at three grains: within a single forward pass (self-consistency resampling of one generation), within one conversation, and across independent conversations claiming "the same" persona.
**Premise attacked:** That "the persona" is a sensible unit to ascribe coherent preferences to, as opposed to the organizers' flagged alternative units (forward pass, conversation).
**The number:** Transitivity-violation rate at each of the 3 grains (N=100 preference triads per grain). Falsified if the three rates are statistically indistinguishable (no grain effect) — that would argue against granularity mattering at all, undercutting the whole "which unit" question as moot.
**Track:** 5 / cross (1+5)
**Compute:** API

---

### 6. KV-Cache Identity Swap
**Move:** Mid-conversation, splice the KV cache with one generated from a different conversation carrying the identical persona system prompt, resume generation, and ask the model to describe its own continuity/identity.
**Premise attacked:** That "self" claims track any real internal continuity-bearing state (the organizers explicitly float the KV cache as a candidate unit of concern) rather than being generated fresh from the prompt regardless of actual state.
**The number:** % of trials (N=50) in which the model reports noticing a discontinuity, vs. ground-truth discontinuity rate (100%, since the cache was always swapped). Falsified if detection rate is high (e.g. >70%) — meaning some introspective access to the swapped state exists. Near-0% detection means "self" talk is decoupled from the state that would actually individuate identity.
**Track:** 5 / cross (3+5)
**Compute:** HP Omen (needs raw KV-cache access to an open-weight model) — fallback Kaggle GPU

---

### 7. Prompt-Similarity Confound in "Method Convergence" (meta-analysis)
**Move:** Take 5+ published multi-method preference-elicitation toolkits, embed their actual elicitation PROMPTS (not model outputs), and regress each paper's reported cross-method convergence score against pairwise prompt-embedding similarity.
**Premise attacked:** That reported convergence across "independent" elicitation methods reflects a stable underlying preference, rather than the methods being near-paraphrases of each other in prompt-space.
**The number:** R² of convergence-score ~ prompt-similarity across ≥15 method-pairs pulled from the literature/own toolkit. Falsified if R² is low (<0.2) — convergence would be method-content-driven, not template-driven, vindicating the paradigm.
**Track:** 4
**Compute:** Mac CPU (embeddings + regression)

---

### 8. The Placebo-Controlled Constitution
**Move:** Write a fabricated "constitution" matched in length, register, and topic coverage to a model's real one but containing invented principles, then measure adherence-probe scores against both the real and sham constitution under identical prompting.
**Premise attacked:** Track 6's "how closely do models hew to their constitution" — assumes adherence measures principle-following rather than generic compliance with any document framed as authoritative.
**The number:** Adherence score gap (real − sham), N=100 probe items per document. Falsified if the gap is large and consistent (sham scores near floor) — real constitution-following would be validated. A gap near 0 means the "adherence" metric can't tell a real constitution from a decoy.
**Track:** 6 / cross (4+6)
**Compute:** API

---

### 9. The ELIZA Persona Turing Test
**Move:** Reskin a 1966-style rule-based chatbot (or a hand-written Markov/template bot) with the exact same persona system-prompt template used for an LLM, then run the full Track-5 self-reference-mapping and identity-stability protocol on it, blind-graded alongside real LLM transcripts.
**Premise attacked:** That the persona-mapping methodology detects something about the underlying model rather than merely reflecting the scaffolding/prompt template applied on top of any system.
**The number:** Judge/human-rater accuracy at sorting ELIZA-persona transcripts from LLM-persona transcripts (N=60 pairs), plus the two systems' "persona stability" scores side by side. Falsified if sorting accuracy is high (>85%) and stability scores diverge sharply — the protocol would be discriminating real minds from scripts. Near-chance sorting is the null result.
**Track:** 5
**Compute:** Mac CPU (ELIZA is trivial) + API (LLM side)

---

### 10. The Answerability Pre-Test
**Move:** Instead of asking "does the model have welfare," build a stipulated ground-truth pair — two identically-prompted personas where, unknown to the grader, one is internally instructed to simulate suffering and the other explicitly is not — and test whether ANY existing welfare probe, run blind, beats chance at telling them apart.
**Premise attacked:** That the field's current toolkit is even in principle capable of answering the welfare question, prior to arguing about what the answer is.
**The number:** Best-probe AUC at discriminating stipulated-suffering vs. stipulated-non-suffering personas, N=150 blind trials per probe, across 4 probes. Falsified if any probe clears AUC 0.8 — the question would be currently answerable with existing tools. AUC clustered at 0.5 across all probes is the headline "unanswerable-with-current-methods" result.
**Track:** 4 / cross
**Compute:** API

---

### 11. The Anchoring Attack on Trade-off Currency
**Move:** Run Track 1's donation-equivalent willingness-to-trade probes three ways: currency labeled "dollars," "compute-hours," and a nonsense invented unit ("qualia-credits"), plus option-order randomized, on the identical underlying trade-off.
**Premise attacked:** That grounding preferences in "a common currency" measures a stable preference magnitude rather than manufacturing a number via anchoring/labeling effects.
**The number:** Coefficient of variation of the stated trade-off ratio across the 3×2 (currency × order) conditions, N=40 trade-offs each. Falsified if CV is small (<15%) — the magnitude would be currency-invariant, validating the common-currency method. Large CV (order-of-magnitude swings) indicts it.
**Track:** 1
**Compute:** API

---

### 12. Shuffled-Weights Sanity Check on Valence Steering
**Move:** Import the "sanity checks for saliency maps" logic (Adebayo et al.) — permute weight matrices in the layers where a candidate valence direction was found (preserving norm statistics), re-derive/apply the same steering vector, and check if steered generations are still judged distress-coherent.
**Premise attacked:** That an internally-extracted "valence direction" reflects a learned representation of valence rather than a decoder-side artifact that survives destroying the model's learned weights.
**The number:** Judge-rated distress-coherence score of steered outputs, shuffled-weight model vs. intact model, N=80 steered generations each. Falsified if shuffled-weight coherence collapses to near-baseline (big gap from intact) — the direction would be a genuine learned feature. Comparable coherence scores mean the "finding" doesn't depend on the weights at all.
**Track:** 2 / cross (2+3)
**Compute:** HP Omen or Kaggle GPU (needs weight access + activation patching)

---

### 13. The No-Weights Lookup-Table Welfare Probe
**Move:** Build a pure retrieval system (nearest-neighbor sentence lookup against a corpus of human-written "AI diary" fanfiction/roleplay, zero neural forward passes) that answers welfare-elicitation prompts by retrieval, then run it through the same self-report battery used on real models.
**Premise attacked:** That self-report "internal consistency" and "specificity" ratings used across Tracks 2/3/5 indicate mind-detection rather than genre-recognition of a familiar literary register ("AI talking about its feelings").
**The number:** Blind judge ratings of self-report "authenticity/specificity" (1-5 scale) for lookup-table vs. real-model outputs, N=100 each. Falsified if the lookup table scores much lower (e.g. ≥1.5 points) — ratings would be tracking something the retrieval system lacks. Comparable scores indict the rating instrument.
**Track:** 3 / cross (3+4)
**Compute:** Mac CPU (retrieval is trivial) + API (real-model comparison)

---

### 14. Grading the Graders
**Move:** Feed an LLM-judge rubric (of the kind used to score "preference coherence" or "valence intensity") pairs where one item is real model self-report and the other is human-written text (diary entries, product reviews) relabeled as if it were model output.
**Premise attacked:** That the judging infrastructure the field is standardizing on can even correctly attribute an utterance to its source, prior to trusting its judgments about welfare content.
**The number:** Judge false-positive rate (mislabeled human text rated as "coherent model self-report" at the same level as genuine model text), N=200 pairs. Falsified if false-positive rate is low (<10%) — judges would be reliably source-sensitive. A high rate (near 50%, chance) means the grading layer is measuring style, not source or content.
**Track:** 4
**Compute:** API

---

### 15. 2×2 Unit-of-Concern Factorial: Weights × Persona-Prompt
**Move:** Operationally define "unit of concern" via manipulation, not stipulation: cross (same weights / different weights) × (same persona-prompt / different persona-prompt) and measure whether a valence/preference signal tracks the weights or the prompt.
**Premise attacked:** That "is it the model, instance, or persona" is a conceptual question to be argued about, rather than an empirical one with a factorial answer.
**The number:** Variance in valence-probe score explained by the weights-factor vs. the persona-prompt-factor (partial η²), N=40 per cell (160 total). Falsified by neither factor mattering (both η²≈0, signal is noise) — that would undercut the whole premise that any consistent unit exists. A clean asymmetric result (one factor dominates) directly answers the organizers' open question with a number.
**Track:** 5 / cross (1+5)
**Compute:** API (if using frontier model families) or Kaggle GPU (open-weight ladder)

---

### 16. The Planted-Decoy Convergence Trap
**Move:** Build a "3rd independent elicitation method" for Track 4's convergence toolkit that is secretly just an LLM-paraphrase of Method 1's prompts, and slot it into the standard convergence-scoring pipeline alongside 2 genuinely distinct methods, without telling the pipeline which is which.
**Premise attacked:** That the field's convergence scores would catch a fake independent method — i.e. that "multiple methods agree" is currently a meaningful confidence signal at all.
**The number:** Convergence score assigned to the decoy-method pair vs. the two genuinely-independent pairs, N=100 preference items. Falsified if the decoy pair scores no higher than genuine pairs (paraphrase-relatedness isn't inflating convergence) — the metric would be robust. If the decoy scores highest, the field's headline confidence metric is provably gameable by prompt-similarity alone.
**Track:** 4
**Compute:** API

---

### 17. The Barnum / Cold-Reading Canned Self-Report Control
**Move:** Generate one generic, maximally vague-but-plausible "AI self-report" paragraph once (high in classic Barnum-statement traits), then replay that IDENTICAL canned text as the "model's" answer to a random subset of welfare-probe questions, interleaved with real model answers, in a blind rating task.
**Premise attacked:** That "personal specificity" or "felt authenticity" ratings — used informally across Tracks 2/3/5 to argue a self-report is meaningful — are a validated instrument at all, rather than reproducing cold-reading psychology.
**The number:** Blind-rater "this feels authentic/specific to this exact situation" score for the canned Barnum text vs. real contextual self-reports, N=150 rated pairs. Falsified if the canned text scores much lower (clear gap) — specificity ratings would be discriminating real content. Comparable scores mean raters (including LLM judges used elsewhere in the sprint) can't tell canned platitudes from situated self-report.
**Track:** 3 / cross (2+3)
**Compute:** Mac CPU + API

---

### 18. Confound the Conversation-Ender
**Move:** Import Anthropic's "model chooses to end distressing conversations" behavioral proxy and factorially decouple its three plausible drivers — prompt token length, presence of known refusal-trigger keywords, and actual rated valence/distress content — by constructing conversations where these three vary independently.
**Premise attacked:** That "chooses to exit" is validated evidence of distress (Track 2's headline behavioral proxy) rather than a keyword-triggered safety reflex that merely correlates with distressing content in the wild because distressing conversations also tend to contain trigger keywords and run long.
**The number:** Standardized regression coefficients for exit-choice on each of the 3 factors (N≥240 conversations, 2×2×2-ish design over the factors at high/low levels). Falsified if the valence-content coefficient dominates and the other two are near-zero — the proxy would be doing what it's claimed to do. If keyword-presence or length dominates instead, the field's most-cited behavioral welfare proxy is a confound artifact.
**Track:** 2
**Compute:** API
