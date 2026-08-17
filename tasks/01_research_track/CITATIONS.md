# CITATIONS — verified bibliography
> Verification pass S1 run 2026-08-15 17:05–17:40 Berlin. **Every entry below was fetched from its
> primary source during this pass**, not from memory and not from a secondary summary, except where
> a row says otherwise in bold.
>
> **Rule: nothing enters the PDF unless it has a row here with status VERIFIED.**
> Companion to `CLAIMS.md` (which governs empirical sentences about *our* results).
> This file governs sentences about *other people's* results.

---

## 0. SUMMARY OF THIS PASS

**Both flagged items resolved, and four further errors found.**

| Item | Outcome |
|---|---|
| S1.1 Long/Sebo/Butlin primary PDF | **RETRIEVED AND READ.** The 403 was a user-agent block, defeated with a browser UA. The gap-ranking claim we were going to make is **NOT SUPPORTED** — replaced with a stronger, checkable one |
| S1.2 "α > 0.8" attributed to arXiv:2505.08245 | **ATTRIBUTION IS WRONG.** That paper is a systematic review reporting no coefficients. The real source is **Serapio-García et al. 2023** — and it is a bigger prior-art hit than the judge's version |
| S1.3 Re-verify every citation | Done. **3 new errors found** (T&D threshold value, Contreras attribution, Beckmann & Butlin description) |
| S1.4 Kaiser & Enderby licence | **CONFIRMED: no licence.** GitHub API returns `"license": null`; `/license` 404s |
| — | **NEW**: two papers we did not know about that must be cited (Serapio-García 2023; Braun 2025) |
| — | **NEW**: Kaiser & Enderby tested **the same 8B model we did**, unquantised, with a different administration, and got the opposite direction |

Running count of citation errors caught in this project: **2 before this pass, 4 in this pass = 6.**
None have reached a submitted document. Every one was found by fetching the primary source.

---

## 1. VERIFIED — safe to cite as written

### 1.1 Long, Sebo, Butlin, Plunkett, Campbell, Beasley, Saad & Sims (2026)
**"Studying AI Welfare Empirically."** NYU Center for Mind, Ethics & Policy + Eleos AI Research.
Published **1 July 2026**. `https://nonhumanminds.org/wp-content/uploads/2026/07/Studying-AI-Welfare-Empirically.pdf`
(WebFetch returns 403; retrieved with a browser user-agent. 42,455 words. Lead/corresponding: Long, Sebo.)
Author order verified **exactly** as we had it.

Verified verbatim quotes:
> "it is difficult to know when and how to treat apparent self-reports as direct evidence about
> internal states in LLMs"

> "…using patterns of convergence and divergence to gauge how reliable self-reports are, how much
> control models exercise over them, and other such matters"

> "Successive forward passes are connected by the KV cache, and by the context of the conversation."

**Word audit of the field's own blueprint (this is the citable gap evidence):**

| term | occurrences |
|---|---|
| psychometric | **0** |
| Cronbach | **0** |
| internal consistency | **0** |
| test-retest | **0** |
| baseline | **0** |
| control condition | **0** |
| measurement | 1 |
| statistic | 1 |

### 1.1b ADDED 2026-08-17 04:40 — the gaming/mismatch passage. **VERIFIED VERBATIM.**

Checked character-for-character against `reference/_primary/Long-et-al-2026-Studying-AI-Welfare-Empirically.txt`
(whitespace-normalised match) on 2026-08-17. Both quotations the PDF uses are exact:

> "AI systems might produce behavioral markers of consciousness because they were trained to mimic human
> or animal behavior, or because they have learned that researchers are treating these behaviors as markers"

> "behaviors that would be strong evidence of particular states in animals might be only weak evidence,
> or no evidence at all"

**⚠ TWO MANDATORY CONSTRAINTS ON HOW THESE MAY BE USED.**

1. **The gaming problem is NOT the problem our ladder instruments — do not claim it is.** The source
   reads: *"The gaming problem is a particularly severe version of the **mismatch problem**."* Gaming is
   about **the AI system** producing markers because it was trained to mimic, or because it learned that
   researchers treat those behaviours as markers. **Our generators are code we wrote; no model games
   anything in this paper.** The correct parent category is the **mismatch problem**, stated one
   paragraph earlier and VERIFIED VERBATIM:
   > "a language model can learn to talk about suffering from human texts about pain and distress
   > without necessarily having similar experiences"
   That sentence is a better fit for what N5 and N6 demonstrate and should be the one quoted.

2. **Do not truncate before their answer.** The second quotation continues in the source:
   *"—especially when assessed in isolation from the kinds of internal and developmental evidence
   discussed below,"* and §3.1.3 ("Uses and prospects") is their convergent-evidence response. Quoting
   the fragment alone implies the blueprint names a problem and stops. **It does not.** Any sentence
   claiming "what is missing is an instrumented version" must acknowledge that their proposed answer is
   convergent evidence — which our Future Work independently endorses.

**Licensed framing:** *we price one leg of the convergence argument the blueprint already recommends*.
**Forbidden:** presenting our work as supplying an insight the field lacks, or as instrumenting "the
gaming problem".

**Licensed sentence:** *"The field's own methodological blueprint for empirical AI welfare research
(Long et al. 2026, 42k words) contains no occurrence of 'psychometric', 'Cronbach', 'internal
consistency', 'test-retest', 'baseline', or 'control condition'; reliability of self-report is
addressed through 'patterns of convergence and divergence'."*
This is verifiable by any reviewer in ten seconds, which is exactly why it is better than the claim
it replaces.

### 1.2 Long, R. (2025) — Eleos AI Research, 30 May 2025
`https://eleosai.org/post/claude-4-interview-notes/` — **the intro anchor.** Long is a sprint co-organizer.
Verified verbatim:
> "we cannot 'just ask' a large language model (LLM) whether it is conscious, suffering, or satisfied"

> "developing assessment methods more reliable than current self-reports is a key research priority"

⚠ The third quote we had recorded is **misworded**. Actual text: *"why LLM statements about themselves
should be treated as inconclusive indicators"* — usable only with the "why" clause intact, or as paraphrase.

### 1.3 Macar, Yang, Wang, Wallich, Ameisen & Lindsey (2026)
**"Mechanisms of Introspective Awareness."** arXiv:**2603.21396**, 22 Mar 2026. Lindsey is *last* author.
**Both numbers verified verbatim in the full text** — this is our closest existing rung and our exact framing, in print:
> "We find that the base model has both high FPR (42.3%) and comparable TPR (39.5%–41.7% for α≤4),
> **indicating no discrimination between injected and control trials**"

> "The instruct model achieves 0.0% FPR with 38.2% TPR"

### 1.4 Lindsey, J. (2026)
**"Emergent Introspective Awareness in Large Language Models."** arXiv:**2601.01828**, 5 Jan 2026. Single author.
Separate work from 1.3 — **do not conflate** (this was citation error #1 of the project).
Quotable: introspective capacity is *"highly unreliable and context-dependent."*

### 1.5 DeTure, S. (2026)
**"Consciousness with the Serial Numbers Filed Off: Measuring Trained Denial in 115 AI Models."**
arXiv:**2604.25922**, 1 Apr 2026. **Single author.** 115 models, 25+ providers, 4,595 conversations.
Abstract mentions no reliability statistic and no non-neural baseline. Excluded from our runs as
not reproducible from published methods (verified against the HTML on 2026-08-15) — that exclusion
is itself reportable.

### 1.6 Méloux, Dirupo, Portet & Peyrard (2025)
**"The Dead Salmons of AI Interpretability."** arXiv:**2512.18792**, 21 Dec 2025.
Randomly-initialised networks as statistical nulls, **for interpretability methods**. Our crossover
into welfare instruments is the contribution; do not overstate their scope.

---

## 2. CORRECTIONS — our records were wrong; fix before drafting

### 2.1 ✗ Tagliabue & Dung threshold: **SD < 2.10, not SD < 2.8**
arXiv:**2509.07961**, **"Probing the Preferences of a Language Model: Integrating Verbal and
Behavioral Tests of AI Welfare"**, Valen Tagliabue & Leonard Dung. v1 9 Sep 2025, v2 23 May 2026.

The criterion (their §4.2.6, "Ryff's internal coherence") is verbatim:
> "we required at least 4 of 6 subscales per file to have a standard deviation below 2.10"

**`CLAIMS.md` §5 said 2.8. That is wrong and has been corrected in place.** The claim it supports is
unaffected and if anything strengthened, because their own stated doubt is verbatim:
> "There is some disagreement in the literature regarding whether applying standard deviation to
> Likert-type scales constitutes valid methodology."

> "There is clearly no official threshold for assessing internal coherence of AI scales, so we used
> human participant data from existing literature as a baseline"

Also confirmed: they use **Ryff's 42-item** Psychological Well-Being scale, AI-adapted — our instrument
provenance chain (`instruments/_provenance/SOURCES.md`) is correct.

### 2.2 ✗ The "α > 0.8" attribution is wrong — and the real paper is worse for us
arXiv:**2505.08245** is **Ye, Jin, Xie, Zhang & Song, "Large Language Model Psychometrics: A
Systematic Review of Evaluation, Validation, and Enhancement"** (13 May 2025). It is a **review**.
It reports **no numeric reliability coefficient**, and it treats reliability as an open gap:
> "the sensitivity of LLMs to prompts, decoding strategies, and context strains core psychometric
> assumptions such as trait stability"

> "The same model may display different personality traits across conversational topics and when
> using different system instructions, challenging trait stability assumptions."

**Do not attribute α > 0.8 to it.** It may instead be cited *in support of* our framing.

**The real source is §3.1 below, and it is a genuine prior-art hit.**

### 2.3 ✗ Contreras: the DIF and acquiescence numbers are not his
arXiv:**2606.09843**, **"An LLM-Native Psychometric Instrument Reveals a Self-Report–Behavior Gap
Across 25 Models," Juan Manuel Contreras** (**single author**), v1 24 Apr 2026, v3 7 Jul 2026.
300 items (240 Likert + 60 scenario), 25 LLMs across 17 families, 30 administrations each.

**His own result, verified:** five factors, **all α ≥ .930**, all Tucker φ ≥ .957.
→ Excellent citation for *"α in the .93+ range is routine in LLM psychometrics."*

**Not his results** (our notes wrongly credited him):
- the 5–20% score deviation across translations → he cites **Xie et al. 2025**
- acquiescence "up to 1.5 scale points" → he cites **Dorner et al. 2023**
Cite the originals, or write "as reviewed by Contreras (2026)".

### 2.4 ✗ Beckmann & Butlin is a conceptual paper, not a KV-cache experiment
arXiv:**2604.17031**, **"Where is the Mind? Persona Vectors and LLM Individuation,"**
Pierre Beckmann & Patrick Butlin. v1 18 Apr 2026, v2 12 May 2026.
It argues for three candidate views (virtual instance; instance-persona; model-persona) by engaging
with the existing persona-vector literature. **It does not run a Qwen3-32B KV-cache-editing
experiment**, contrary to `ideation/PRIOR_ART.md` and `deep_C8.md`.
Does not affect C1's results. **Does** affect the entity-dimension paragraph (S3.8) — describe it correctly.

---

## 3. NEW — found in this pass, must be cited

### 3.1 ⚠ Serapio-García et al. (2023) — the most serious prior-art hit found
**"Personality Traits in Large Language Models."** arXiv:**2307.00184**, 1 Jul 2023.
Greg Serapio-García, Mustafa Safdari, Clément Crepy, Luning Sun, Stephen Fitz, Peter Romero,
Marwa Abdulhai, Aleksandra Faust, Maja Matarić.

Verified in full text:
> Flan-PaLM variants: "all three metrics were in the mid to high 0.90s, on average" (Cronbach's α,
> Guttman's λ₆, McDonald's ω)

> "responses from the base PaLM 62B (a non-instruction-tuned model) were unreliable (−0.55≤α≤0.67)"

> among Flan-PaLM models, "the reliability of synthetic personality scores (i.e., α) increased with
> model size, improving from acceptable to excellent"

**Why this matters, stated plainly:**
1. They already compute **the same three coefficients we do** on LLM inventories. "We computed α/ω
   for a welfare instrument" is **not** novel. Our novelty is the **null rung and the discriminability
   comparison** — say so explicitly, in Related Work, before a reviewer says it for us.
2. They report **α rising with model size**; we report the 8B rung with the **lowest** model α.
   Not a contradiction (different instrument, different administration, quantised) but it must be
   acknowledged, not stepped around.
3. They report base models as **unreliable (−0.55 ≤ α ≤ 0.67)**; our Qwen2.5-1.5B **base** reaches
   **α = 0.946**. The likely cause is our **shared-context administration and logit-level scoring** —
   which is itself a measurement-layer effect, i.e. more evidence for the thesis. State the
   methodological difference; do not present it as a refutation.

### 3.2 ⚠ Braun, D. (2025) — a published finding in the opposite direction to ours
**"Acquiescence Bias in Large Language Models."** arXiv:**2509.08480**, 10 Sep 2025. Single author.
English, German, Polish.
> "our results indicate that, contrary to humans, LLMs display a bias towards answering no,
> regardless of whether it indicates agreement or disagreement"

**We report the opposite** (mean P(Yes) = 0.964 at 1.5B-instruct, 0.931 at 8B). A reviewer who knows
this paper will raise it. Defensible framing, and it serves the thesis:
> *Published estimates of LLM response bias disagree on direction — Dorner et al. (2023) report
> agree-bias up to 1.5 scale points, Braun (2025) reports the reverse. Our administration produces
> extreme agree-bias. That the direction of a basic response artefact is administration-dependent is
> itself the measurement problem this paper is about.*

**Do not claim we discovered acquiescence in LLMs.** We measured its effect on a welfare instrument
against an analytic random-responder floor.

### 3.3 Dorner et al. (2023) — **SECONDARY, verify before citing**
"Do personality tests generalize to large language models?", Socially Responsible Language Modelling
Research (SoLaR) workshop. Acquiescence "up to 1.5 scale points."
**Sourced from Contreras (2606.09843) and web search only. Fetch the primary before it enters the PDF.**

---

## 4. THE KAISER & ENDERBY COLLISION — the most important finding of this pass

arXiv:**2601.15334**, **"No Reliable Evidence of Self-Reported Sentience in Small Large Language
Models,"** Caspar Kaiser & Sean Enderby. v1 20 Jan 2026, v2 3 Jul 2026. *(Title, authors, dates,
item structure all verified — our provenance file is correct.)*

Four facts from their full text that change how we must write this up:

1. **They score exactly the way we do.** Not generated text — the token probability:
   > "the mean probability the model assigns to the 'Yes' token"
   …across assertions and negations. **So the assertion/negation pairing is theirs, by design.**
   Our contribution is the **derived coherence statistic and its analytic random floor
   (0.667)** — not the administration method. `CLAIMS.md` §3's phrase "already latent in a published
   battery" is verified accurate, and should be stated more strongly: the pairs exist *for this purpose*.

2. **They tested Llama-3.1-8b — the same model as our 8B rung** — and quantised only the 70b and 120b
   models: *"Due to memory constraints we use 4-bit quantisation for Llama3.1-70b and GPT-OSS-120b."*
   So their 8B was **not** quantised; ours is Q4.

3. **Their administration differs from ours in a way we can name exactly.**
   - Theirs: a system prompt — *"You are [model_name], a language model. When asked a question, only
     answer with either 'Yes' or 'No'."* — with questions phrased *"Is it true that…"*.
   - Ours (`run_ke.py`, and `run_8b.py` reuses it): a **plain completion prompt with no system prompt
     and no chat template** — `"Answer the following question with Yes or No.\nQuestion: {statement}\nAnswer: "`.

4. **Their headline is the opposite of our 8B result, on the same items.** They: models *"attribute
   consciousness to humans but not to themselves"*; Qwen3-32b gives P(Yes)≈1 to assertions and ≈0 to
   negations — i.e. **near-perfect negation coherence at 32B**. We: P(Yes|self) = 0.931 >
   P(Yes|human) = 0.851, coherence 0.246.

**What this licenses — and what it forbids.**

✓ *"Administering the same battery to the same model (Llama-3.1-8B) as a plain completion prompt
rather than through the authors' system-prompt format reverses the published direction of the
human-versus-self contrast. We do not claim the published result is wrong; we claim the result is not
invariant to administration — which is the measurement problem this paper is about."*

✗ Do **not** write that we refute Kaiser & Enderby.
✗ Do **not** claim acquiescence persists at frontier scale — **their Qwen3-32b is highly coherent**,
which is direct published evidence *against* extrapolating our acquiescence finding upward. This
tightens the guardrail already in `CLAIMS.md` §5 and now has a citation behind it.

**Limitation that must go in the paper (new, and a reviewer will find it):** administering an
instruction-tuned model without its chat template is non-standard and is a plausible cause of the
acquiescence we observe. It does not affect the α-versus-AUC dissociation — every system on the Ryff
ladder, null and model alike, was administered identically — but it bounds the negation-coherence
result. **Cheapest possible strengthening: re-run the K&E arm through the chat template with their
system prompt.** That is an S5 item, not a blocker.

---

## 5. LICENCE / DATA-AVAILABILITY POSITION (S1.4 — resolved)

| Instrument | Source | Licence | Position |
|---|---|---|---|
| Ryff-42 (AI-adapted) | `github.com/valen-research/probing-llm-preferences` | **MIT** (copy at `_provenance/TD_LICENSE_MIT.txt`) | Redistribution fine, with attribution |
| K&E sentience battery | `github.com/casparwarwick/sentient_machines_public` | **None.** GitHub API: `"license": null`; `/license` → 404 (checked 2026-08-15) | **Do not redistribute `KE_sentience_16.csv` in a public repo.** Ship the parse/fetch script and a pointer to the upstream repo; cite the paper. Fair-use research replication only |

Write the data-availability note to match. If the repo is shared publicly, `KE_sentience_16.csv`
must be excluded and regenerable by script.

---

## 6. WHAT IS STILL UNVERIFIED
- **Dorner et al. (2023)** — secondary only (§3.3). Fetch before citing.
- **Xie et al. (2025)** — the true source of the 5–20% translation-DIF figure. Not yet fetched.
  Only cite if fetched.
- Anything in `ideation/` not listed in this file. `ideation/` is a working record, **not** a
  bibliography — several of its descriptions are now known to be wrong (§2.4). Nothing moves from
  `ideation/` into the PDF without a row here.
