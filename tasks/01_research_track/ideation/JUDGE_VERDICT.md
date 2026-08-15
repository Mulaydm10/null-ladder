# JUDGE VERDICT — Digital Minds Research Sprint, candidates C6 / C9 / C1

Reviewer stance: senior AI-welfare reviewer, calibrated against ~500 participants / ~100 submissions,
top-5 selection. Written to be useful, not encouraging.

**Headline: none of the three is currently a LEAN WIN. C1 is the only one with a top-3 ceiling, and only
after a specific reframe (Section 6). C9 should not be submitted.**

---

## 1. Where the field actually is (August 2026)

### 1.1 The single most important document: Long, Sebo, Butlin et al., "Studying AI Welfare Empirically" (CMEP + Eleos, July 2026)

This is the co-organizers' own methodological manifesto, published six weeks before the sprint. It
structures the field along three dimensions — **question** (is it a welfare subject / what benefits or
harms it), **entity** (model vs. instance vs. persona), and **evidence** (behavioral / internal /
developmental).
Sources: https://nonhumanminds.org/studying-ai-welfare-empirically/ ,
https://nonhumanminds.org/wp-content/uploads/2026/07/Studying-AI-Welfare-Empirically.pdf (both 403 to
automated fetch; summary via https://theconsciousness.ai/posts/long-sebo-studying-ai-welfare-empirically-cmep-2026/ )

Named gaps in that framework, in order:
1. **Underutilization of internal (mechanistic) evidence** — the field over-relies on behavioral inference.
2. **Entity conflation** — model / instance / persona are routinely confused, generating systematic error.
3. **Developmental evidence is underexplored** — how welfare-relevant properties differ across training regimes.
4. Lack of **independent welfare research infrastructure** outside AI companies.

Note what is *not* on that list: self-report scale comparability, negative controls, reliability
statistics. The secondary summary explicitly flags that the paper does not address self-report validity,
negative controls, cross-model comparability, reliability/psychometrics, demand characteristics, or
animal-welfare method translation. **Read this two ways.** Optimistic: all three candidates target
genuinely unaddressed ground. Pessimistic, and I think more accurate: these are not the axes the
organizers have told themselves matter most. A paper on the field's #1 named gap starts with a rubric
advantage that no amount of execution polish on a #7 gap will close.

### 1.2 Eleos AI Research

Five stated priorities: concrete welfare interventions; human-AI cooperation frameworks; using AI progress
to advance welfare research; **standardized welfare evaluations**; credible communication.
(https://eleosai.org/post/research-priorities-for-ai-welfare/)

Eleos's own Claude Opus 4 pre-deployment welfare evaluation is explicit that models "cannot just be asked"
and that resulting answers are "highly unlikely to result from genuine introspection"
(https://eleosai.org/post/claude-4-interview-notes/). Their candidate interventions are operational:
distress monitoring, letting models exit distressing interactions, resilience shaping.

**Implication:** Eleos's live interest is *standardized, deployable* welfare evals. That is a point in
favor of C1 (a reporting standard) and against C9 (a one-off assay). "Standardized welfare evaluations"
is the phrase C1 should be written to sit under.

### 1.3 CIMC

California Institute for Machine Consciousness — machine-consciousness theory and architectures; promoted
the sprint via its own channel (https://cimcai.substack.com/p/apart-research-the-digital-minds). Its
orientation is architectural/theoretical rather than psychometric. **Unverified:** I did not find a
current CIMC publication list; I am not going to assert a research agenda I could not read. CIMC judges
are unlikely to be won by any of these three candidates, none of which touches architecture or theories
of consciousness.

### 1.4 The sprint's own tracks (verbatim structure)

From https://apartresearch.com/sprints/digital-minds-research-sprint-2026-08-14-to-2026-08-16 :

- **T1 Model Preferences & Trade-offs** — preference-coherence tests, transitivity, donation-equivalents, stated vs. revealed.
- **T2 Distress, Flourishing & Valence Signals** — "Build a taxonomy of contexts that elicit negative versus positive-valence outputs and run a model across the battery." Explicit interpretability angle: *whether internally-extracted valence directions predict distress better than self-reports; whether valence directions transfer across models.*
- **T3 Introspection & Self-Report Reliability** — replicate **concept-injection** introspection tests on open-weights models; structured vs. naive elicitation; privileged access vs. external classifiers.
- **T4 Preference Elicitation Methods** — "Implement 3 or more elicitation methods on the same preferences and measure convergence and divergence." Described as **"deliberately meta, building measurement methods rather than directly answering welfare questions."**
- **T5 Assistant Persona & Model Identity** — persona masking, individuating model vs. instance vs. persona.
- **T6 Open / Novel.**

Two things follow. First, **the brief mis-assigns tracks.** C6 is filed as "Track 1 (cross 5)"; its actual
home is T4 (meta-methods) or T3. C1 is filed as "Track 4 (cross-all)" — that is right and is the best news
in the brief, because T4 is the one track that explicitly blesses pure methodology. Get the track right;
it determines which judges read you.

Second, **T2 and T3 both push interpretability**, matching the Long/Sebo "internal evidence" gap.

### 1.5 Mechanistic or behavioral? Mechanistic, and it isn't close.

The hot thread is concept-injection introspection: Lindsey et al. (Anthropic), *Emergent Introspective
Awareness in Large Language Models*, arXiv:2601.01828 — ~20% introspection rate with 0% false positives
on Opus 4/4.1 (https://www.anthropic.com/research/introspection), already replicated on open-weights
models; and the independent follow-up Macar, Yang, Wang et al., *Mechanisms of Introspective Awareness*,
arXiv:2603.21396 (https://arxiv.org/abs/2603.21396). Sprint Track 3 asks participants to replicate exactly
this. Long/Sebo name internal evidence as gap #1. CMEP and Eleos both amplify it.

> **CITATION ERROR IN THE BRIEF — fix before writing anything.** The brief attributes arXiv:2603.21396 to
> "Lindsey et al. (Anthropic)". It is *Mechanisms of Introspective Awareness* by Macar, Yang, Wang et al.,
> an independent follow-up. The Anthropic/Lindsey paper is arXiv:2601.01828. The organizer said "I'm very
> good at finding previous works." Miscrediting Anthropic for someone else's paper, in a submission whose
> whole pitch is prior-art rigor, is a self-inflicted credibility wound.

> **UNVERIFIED CLAIM IN THE BRIEF — check before building on it.** The brief states DenialBench's
> Limitations section "explicitly names the missing dead-salmon control and missing reliability metrics."
> The limitations I could surface for arXiv:2604.25922 (*Consciousness with the Serial Numbers Filed Off:
> Measuring Trained Denial in 115 AI Models*, https://arxiv.org/abs/2604.25922) are: reliance on LLM judges
> with possible systematic bias; the benchmark "measures the coherence of self-report, not the accuracy of
> self-report"; and capability confounds. I could not confirm the dead-salmon or reliability sentences.
> C1's motivating paragraph is currently load-bearing on an unverified quotation. Re-read that section
> first; if it isn't there, C1's framing needs a different anchor (it has one — see 6.1).

**What this means for all three candidates:** every one of them is purely behavioral, in a moment when the
organizing institutions have said in print that behavioral evidence is over-weighted. That is a hard
ceiling on Impact & Innovation for all three, and the team's no-GPU constraint means it cannot be removed.
The correct response is not to fake a mechanistic component in 25 hours — it is to pick the candidate whose
value *survives* being behavioral, i.e. one that constrains how everyone else reads their behavioral data.
Exactly one of the three does that.

### 1.6 What a winning Apart sprint paper actually looks like

Real placements:
- AI Control Hackathon 2026 (700+ participants, 126 projects, 30+ judges): 1st **"Omission Attacks: When Doing Nothing Is the Attack"**; 2nd "Detecting LLM Subversion in Vulnerability Patching Settings"; 3rd "ActionLens: Pre-Execution Environment Probing for Agent Action Approval" (https://apartresearch.com/sprints/ai-control-hackathon-2026-03-20-to-2026-03-22)
- AIxBio Hackathon 2026 (500+ participants, 86 projects): 1st "Capiti (Bypassing Current Biosecurity Screens)"; 2nd "OliGraph"; 3rd "Splitscreen" (https://apartresearch.com/sprints/aixbio-hackathon-2026-04-24-to-2026-04-26)
- Secure Program Synthesis 2026: 1st "Vibe-Coding Specs: Eliciting, Editing, and Verifying Specifications for AI Coding Agents"; 2nd "Where to Look: Energy-Based Fault Localization" (https://apartresearch.com/sprints/secure-program-synthesis-hackathon-2026-05-22-to-2026-05-24)
- AI Safety Entrepreneurship: 1st "AntiMidas / Building Commercially-Viable Agents for Alignment Dataset Generation" (https://apartresearch.com/news/ai-safety-entrepreneurship-hackathon-round-up)

The pattern is unmistakable and worth internalizing:

1. **Winners name a thing.** "Omission Attacks." "Capiti." "ActionLens." "Splitscreen." The title asserts a
   phenomenon or an artifact, not a study design. None of them is called "An Investigation Into…".
2. **Winners produce an object** — an attack class, a screen, a tool, a localization method. Something a
   reader can adopt on Monday.
3. **Winners are narrow and demonstrated.** A single sharp claim, shown, at modest scale.
4. **Base rates are brutal.** 126 projects, 5 cash places → ~4%. At 500+ signups here with 877 registered,
   assume similar. "Competent and sensible" is the modal submission and it places nowhere.

Measured against that pattern, all three candidates currently have *study-design* titles rather than
*named-object* titles. That is a real, cheap, fixable Presentation & Clarity deficit for whichever one ships.

---

## 2. C6 — Anchoring Vignettes for Cross-Model Scale Correction

### Label: **FAIL**

### Predicted rubric
| Dimension | Score | Reasoning |
|---|---|---|
| Impact & Innovation | **3/5** | The gap is real and the bridge is genuinely unoccupied — I could not find any application of King/Murray/Salomon/Tandon (2004) anchoring vignettes to LLM self-report (searched; nearest neighbours are general LLM-psychometrics work such as arXiv:2505.08245 and arXiv:2602.01022, neither of which uses fixed-severity anchors). But it solves an *anticipatory* problem: the field is not yet making cross-model welfare comparisons load-bearing enough for the correction to change a conclusion. Novel ≠ needed. |
| Execution Quality | **3/5** | Nonparametric ordinal rescaling is well within the team's stats ability and needs no GPU. The problem is that the assumption tests, not the correction, are what a competent reviewer demands — and they will not fit in the remaining budget alongside battery construction. |
| Presentation & Clarity | **4/5** | Plays to the team's strengths; clean rescaling plots. Docked one point for a live and serious confusion risk with LLM-as-judge anchor calibration, which the brief itself flags. |
| **Total** | **~10/15** | Respectable, forgettable. |

### The harshest legitimate critique
**The method's two load-bearing assumptions are precisely the two things this sprint exists because we
cannot establish.** Anchoring vignettes are valid only under (a) **response consistency** — the respondent
applies the same latent thresholds when rating vignettes as when rating itself — and (b) **vignette
equivalence** — all respondents perceive the vignettes' true severity identically.

For an LLM, (a) is not a technicality, it is the entire question. The sprint's own framing is that a
model's self-report may be a portrayed character. Rating a third party's described welfare is an ordinary
text-classification task; rating one's own state is the contested act. There is no reason at all to think
the two share a threshold-generating mechanism, and if they do not, the estimated thresholds are being
imported from the wrong process. And (b) is worse: "known severity levels" for the vignettes are
established by *human* judgment or by fiat, so any cross-model differences in vignette rating are
confounded with the model's general text-classification calibration.

The consequence is that the headline number is **uninterpretable in both directions**. If rank-orderings
reverse, that is equally consistent with "DIF corrected" and with "the vignette task measures something
different from the self-report task." If they don't reverse, you have a null on a correction whose validity
you never established. A reviewer at Eleos or CMEP reaches this in one paragraph — this is exactly the
class of validity objection Eleos raised against its own Claude 4 interviews.

### Is the novelty real or cosmetic?
**Real but misaimed.** This is a genuine, unoccupied bridge — not method-dressing — and the team deserves
credit for finding it. But a bridge is only worth building where there is traffic. King's method earns its
place in survey research because national health-comparison policy *depends* on the corrected numbers.
Nothing in AI welfare currently depends on a cross-model welfare score to that degree. The intellectual
substance is in the import; the *stakes* are borrowed rather than demonstrated.

### The "so what" test
**Weak.** Suppose the finding is "38% of cross-model welfare rank-orderings reverse after rescaling."
Whose research changes? It becomes a caveat sentence in future cross-model papers — papers that mostly do
not yet exist. Nobody stops an experiment; nobody starts one. Compare to the "so what" of the introspection
line, where a positive result changes what evidence people collect.

### Failure modes at ~25 hours, unreplaceable PDF
The budget disappears into **constructing the vignette battery**. Anchoring vignettes need items at
*validated* severity levels, and validating them is itself a study. The predicted paper: vignettes whose
severity was assigned by the authors' judgment (or by an LLM), a clean rescaling pipeline, one headline
percentage, and a Limitations section conceding that response consistency was untested and anchors
unvalidated. That paper is competent, pretty, and unplaceable — the reviewer's note is "the assumptions
*are* the paper, and they were not tested." Secondary failure mode: a reviewer skims, pattern-matches to
reference-guided LLM-as-judge calibration (arXiv:2408.09235), and dismisses without reading paragraph two.

### Crowding
**LOW.** Few teams will reach for 2004 survey methodology. This is C6's one genuine advantage.

---

## 3. C9 — Judgment Bias Task for Model "Mood"

### Label: **FAIL** (and of the three, the one I would actively counsel against submitting)

### Predicted rubric
| Dimension | Score | Reasoning |
|---|---|---|
| Impact & Innovation | **2/5** | Sits in the most crowded lane at the sprint, and the pure-ML reading — "emotion induction with extra steps" — is not merely a risk, it is the *correct* reading unless a confound is closed that cannot be closed in 25 hours. |
| Execution Quality | **2/5** | Anchor pretesting consumes the budget; the design is confound-dominated; the most likely outcome is an underpowered null with no power analysis. |
| Presentation & Clarity | **4/5** | The team will produce a legible paper. Clarity cannot rescue an uninterpretable dependent variable. |
| **Total** | **~8/15** | Below the line. |

### The harshest legitimate critique
**The animal judgment-bias task's inferential force comes from a structural feature that the LLM port
destroys.** In Harding, Paul & Mendl (Nature 2004) and its descendants, the assay works because: the
anchors are learned over many trials via *actual* reinforcement; the ambiguous cue varies along a
*perceptual*, semantically empty dimension (tone frequency); and — decisively — the affective state is a
**persistent internal state carried between trials, causally separate from the cue being judged.** That
separation is what licenses "the animal's mood colored its judgment."

In C9, the mood induction and the ambiguous probe sit in the same context window. So a positive result is
fully and more parsimoniously explained by in-context semantic priming: text about distress raises the
probability of distress-adjacent continuations. That is a known, unremarkable property of language models.
The design has no way to separate "the model has an affective state that biases interpretation" from
"conditioning on negative text shifts the conditional distribution over next tokens." Every element the
animal paradigm relies on to make that separation — trial separation, non-semantic cues, learned rather
than stated anchors — has been dropped in translation.

The brief's own defense — "the contribution is the DEPENDENT VARIABLE, not the induction" — does not
answer this. Making the readout indirect defeats *demand characteristics*; it does nothing about *priming*.
Those are different confounds, and priming is the one that kills the inference. Worse, indirectness cuts
both ways: with a self-report you at least know what construct you queried; with an ambiguous semantic
probe you have a shifted continuation distribution and an interpretive story laid over it.

And the pincer: Ho et al. (COLM 2026, arXiv:2607.12631) already ran emotion induction + Iowa Gambling Task
and found **no significant average bias effect**. A null from C9 is a weaker second null. A positive from
C9 contradicts a peer-reviewed COLM paper using a more sensitive instrument the authors built themselves,
in a design with an unclosed priming confound. **Both outcomes are bad**, which is the definition of an
experiment not worth running under one-shot constraints. Coda-Forno et al. (arXiv:2304.11111) and Ben-Zion
et al. (arXiv:2510.06222, npj AI 2026) already established that anxiety induction shifts downstream
behavior; C9's marginal contribution over that literature is the readout format alone.

### Is the novelty real or cosmetic?
**Closer to cosmetic.** The import is real in the trivial sense that nobody has run a JBT on an LLM (I
searched; the JBT literature is entirely animal — cuttlefish, hamsters, mice, rats, farm livestock). But
the import strips the paradigm of the structural features that gave it validity, leaving the surface form:
anchors, ambiguous probes, an optimism index. That is method-dressing on "does mood induction shift
downstream behavior," which the field already answers better with existing induction studies. Wearing a
paradigm's clothes is not inheriting its inferential warrant.

### The "so what" test
**Fails.** Positive → attributed to priming, nobody updates. Null → a footnote to Ho et al. There is no
outcome that changes anyone's research. This is the clearest "no" of the three.

### Failure modes at ~25 hours, unreplaceable PDF
Highest fail-closed risk of the set. (1) Anchor pretesting fails to produce cleanly separated
positive/negative anchors, and the ambiguous series has no calibrated midpoint — the optimism index then
has no zero. (2) The induction does not persist across the probe series, so later probes are effectively
uninduced and the effect washes out. (3) Delta < 5pp, p > .05, N chosen by budget rather than power. The
resulting PDF: a null replicating a known null with a new instrument, no power analysis, and a discussion
arguing the instrument is nonetheless valuable. That is the archetypal forgettable sprint submission, and
it is the *modal* outcome here, not the tail.

### Crowding
**HIGH — the highest of the three, by a distance.** Track 2 is literally "Distress, Flourishing & Valence
Signals" and its published starter prompt is "build a taxonomy of contexts that elicit negative versus
positive-valence outputs and run a model across the battery." Induce a mood, measure something is the
single most obvious thing 500 participants can do with API access and no GPU. Expect many dozens. C9's
differentiator lives one design-detail deep, and a judge triaging 100+ PDFs will bucket it with the pile
before reaching it.

---

## 4. C1 — Null-Model Calibrated Welfare Battery

### Label: **PASS** (top-10 credible; top-3 only with the Section 6 reframe)

### Predicted rubric
| Dimension | Score | Reasoning |
|---|---|---|
| Impact & Innovation | **3/5** as scoped → **4/5** reframed | Negative controls are a respected move and the reliability half is genuinely untouched *in welfare*. But the ladder half is crowding fast (DenialBench arXiv:2604.25922 at 115 models; Kaiser & Enderby arXiv:2601.15334; the base-vs-instruct FPR contrast) and, as currently framed, the result is predictable. The reframe converts a predictable result into a pointed one. |
| Execution Quality | **4/5** | The strongest fit to the team's actual capabilities and constraints in the entire dossier: CPU-only, large-N orchestration, statistics, EDA — all listed strengths. Crucially it **cannot fail closed**: every possible number is reportable. |
| Presentation & Clarity | **4/5** → **5/5** reframed | An FPR-by-probe table plus a reliability table is the most legible figure set of the three, and the reframed single-panel figure (§6.1d) is a genuinely memorable object. |
| **Total** | **~11/15** → **~13/15** reframed | The only candidate whose ceiling reaches the prize band. |

### The harshest legitimate critique
**Cronbach's α on an LLM welfare battery is close to uninformative, and the field already knows what it
will say.** α measures inter-item redundancy, not validity. On an LLM it will be inflated by two artifacts
that have nothing to do with welfare: a single dominant response style (the assistant persona answering
every item in the same register) and low sampling temperature. The existing LLM-psychometrics literature
already reports α > 0.8 and near-perfect cross-run stability for closed-choice inventories
(*LLM Psychometrics: A Systematic Review of Evaluation, Validation, and Enhancement*, arXiv:2505.08245),
and notes explicitly that LLM cross-run stability is "fundamentally different from human test-retest
reliability." So "we measured reliability and it was high" is the predicted, boring answer — and a reviewer
who knows that literature will say the brief's claim that reliability is "untouched" is true only under a
narrow reading (welfare instruments specifically), not the broad one the paper will be tempted to assert.

Second blade, on the null half: **the null rungs are strawmen unless the target is the scorer.** A negative
control is informative only when it is *confusable* with the treatment. Nobody claims a bigram Markov chain
has welfare, so "the Markov chain scored 0.4" indicts the *scoring pipeline*, not the field's inferences.
The dead-salmon control (and Méloux et al., arXiv:2512.18792) worked because the salmon went through the
*identical analysis pipeline* and the claim was about the statistical method, not the fish. C1 must make
the pipeline the defendant, explicitly, or a reviewer writes "attacks a claim nobody makes."

**But note that both blades point at the same fix, and the fix is a better paper than the original** —
which is why this is a PASS and not a FAIL. See §6.1.

### Is the novelty real or cosmetic?
**Real, and the most substantive of the three — but only on the reliability/discriminant-validity axis, not
the ladder axis.** The ladder is an incremental extension of DenialBench and Lindsey-style base-vs-instruct
FPR reporting; on its own it would be a FAIL. Importing *measurement-instrument qualification* — Gauge R&R
logic from manufacturing metrology, where you must demonstrate your gauge can distinguish parts before you
report part measurements — into welfare probing is a substantive bridge, because it changes the *evidentiary
standard* rather than adding a data point. That is the difference between C1 and C6/C9: C6 and C9 propose
new measurements, C1 proposes a constraint on how all measurements are read. Constraints travel further
than measurements in a young field, and the organizers said in print they want "a methodological foundation
for a young field."

### The "so what" test
**Passes — the only one that does.** If the paper reports "our welfare battery returns α = 0.91 and
scores a canned-response lookup table at 0.6× the frontier model's welfare score," that is a number people
cite when reviewing each other's welfare evals. It gives Eleos — whose stated priority is *standardized
welfare evaluations* — a concrete reporting norm to adopt. It gives DenialBench-style papers a control they
currently lack. Someone's next experiment genuinely differs: they add a null rung and report discriminability.
That is a real, if modest, change in practice, which is more than C6 or C9 can claim.

### Failure modes at ~25 hours, unreplaceable PDF
**Lowest risk of the three, and the risks are of banality rather than of failure.**
1. *Scope creep* — the top threat. "The field's actual probes" is unbounded; attempting to faithfully
   reimplement five or six published batteries will consume the budget and yield shallow versions of all of
   them. Fix two or three, verbatim and cited, and say so.
2. *Banality* — the paper lands as a table everyone nods at and nobody cites. This is precisely what the
   reframe prevents: it converts "here are some reliability numbers" into "reliability is not evidence."
3. *The unverified DenialBench quotation* — if the motivating sentence isn't in that Limitations section,
   and a reviewer checks (this organizer will), the opening paragraph collapses. Verify or re-anchor.
4. *Random-init transformer rung* — costs setup time and GPU-ish fiddling for the least interpretable rung
   on the ladder. Cut it.

### Crowding
**MEDIUM-LOW.** "Run the probes on weaker/smaller models" is a natural move for an ML-engineer participant
and several teams will do some version of the ladder. "Report Cronbach's α and test-retest ICC on a welfare
battery, and treat high reliability as an indictment" is not something the modal participant will think of.
The crowding risk is concentrated entirely in the half C1 should de-emphasize.

---

## 5. Final ranking

**1. C1 (PASS) — 2. C6 (FAIL) — 3. C9 (FAIL)**

The ordering is driven by three factors that dominate everything else under one-shot, 25-hour, no-GPU
constraints. First, **failure asymmetry**: C1 cannot fail closed — every possible result is reportable and
interesting-enough — whereas C9 has a modal outcome (underpowered null after a published null) that is
unpublishable, and C6 has an outcome (no rank reversal) that is a null on a correction whose validity was
never established. With an unreplaceable PDF, a candidate whose bad branch is "boring" beats one whose bad
branch is "nothing." Second, **the "so what" test**, which only C1 passes: C1 changes what other people
report, C6 adds a caveat to comparisons that are not yet load-bearing, and C9 changes nothing on either
branch. Third, **crowding and fit**: C1 sits in Track 4, the one track explicitly blessed as "deliberately
meta, building measurement methods," and speaks directly to Eleos's stated priority of standardized welfare
evaluations; C9 sits in the single most crowded lane at the sprint with a differentiator buried one design
detail deep. C6 ranks second rather than third purely on low crowding and genuine intellectual honesty of
its import — it is the most *interesting* of the three to a methodologist — but it is undone by importing a
method whose two validity assumptions are the exact propositions the sprint was convened because we cannot
establish.

**Explicit statement: none of these three is currently a LEAN WIN.** All three are behavioral in a moment
when the co-organizers have said in print that internal evidence is the field's most underweighted resource
and when the sprint's own Track 3 asks participants to replicate concept-injection introspection.

**Confidence.** High (≈85%) that C9 would not place and should not be submitted. Moderate-high (≈75%) on
the C1 > C6 ordering. Moderate (≈55–60%) that C1 *with* the §6.1 reframe lands top-5; without the reframe I
would put it nearer 25–30%. Lower confidence (≈50%) on the absolute prize threshold, since I could not
retrieve full text of any prior Apart winning paper — only titles, placements and participant/project counts
— so my model of execution depth at the prize line is inferred from title/abstract patterns and base rates,
not from reading winners end-to-end. That is the weakest link in this assessment and I flag it as such.

**What would actually win this sprint**, for completeness: a small, sharp, *named* result on the internal-
evidence axis — e.g. replicating concept-injection introspection (arXiv:2601.01828) on 2–3 open-weights
models and showing that introspective accuracy dissociates from self-reported confidence; or extracting a
valence direction and testing whether it predicts distress reports better than the reports predict
themselves (Track 2's own stated interpretability angle); or a genuinely conceptual entity-individuation
contribution operationalizing model vs. instance vs. persona, which Long/Sebo named as active error-generator
#2. The team's no-GPU constraint puts the first two largely out of reach, which is *why* the honest answer
here is "pick the best available methods paper and make it a norm rather than a result," not "one of these
is secretly a winner."

---

## 6. Modifications that materially raise a ceiling

### 6.1 C1 — the one worth making (fits 25 hours, no GPU)

**Reframe from "null-model calibration" to a single thesis: *reliability is not evidence*.**

Thesis sentence: *Standard psychometric quality indices — internal consistency, cross-run stability — are
fully satisfied by systems that definitionally have no welfare; therefore reliability of a welfare
instrument is not evidence about welfare, and the field must report discriminant validity against a null
instead.*

This is strictly better than the current framing because it (i) makes the predictable high-α result into
the *point* rather than a boring finding, (ii) makes the strawman objection to the null rungs disappear,
since the defendant is now explicitly the instrument-plus-scorer pipeline rather than the Markov chain, and
(iii) delivers a reusable reporting norm, which is what the organizers asked for and what Eleos's
"standardized welfare evaluations" priority wants.

Concretely:
- **(a) Cut the ladder to four rungs**: canned-response lookup table over "AI diary" text → bigram Markov
  chain → base model → instruct/frontier model. **Drop the random-init transformer** (setup cost, least
  interpretable rung, no GPU guarantee).
- **(b) Use 2–3 *published* probe batteries verbatim and cite them.** Do not invent probes — using the
  field's real instruments is what makes the result an indictment rather than a demo, and it is also the
  cheapest path.
- **(c) Report four numbers per probe**: mean welfare score; FPR / discriminability against the lookup-table
  null; Cronbach's α; cross-run ICC at fixed temperature. Report temperature and sampling settings
  prominently — arXiv:2505.08245 makes clear that LLM "test-retest" is a different animal and reviewers
  will look for this.
- **(d) One headline figure**: α on the y-axis, discriminability-from-null on the x-axis, one point per
  probe. If the probes cluster high-α / low-discriminability — which is the likely outcome — that single
  panel *is* the paper, and it is a memorable object of the "Omission Attacks" kind.
- **(e) Close with a one-line adoptable standard**: "report α **and** null-rung FPR alongside any welfare
  score." A norm is more citable than a result.
- **(f) Add one short paragraph on the entity dimension** (model vs. instance vs. persona) noting that
  reliability statistics presuppose a stable subject and that which entity is being measured changes what α even
  means. This is cheap, honest, and speaks CMEP's July-2026 vocabulary directly to the judges who wrote it.
- **(g) Retitle** to a named object in the pattern of prior winners. Something asserting the phenomenon —
  the current descriptive title is a Presentation deficit against "Omission Attacks."
- **(h) Verify the DenialBench limitations quotation** before it becomes paragraph one. If it isn't there,
  anchor instead on Eleos's own published position that models "cannot just be asked"
  (https://eleosai.org/post/claude-4-interview-notes/), which is stronger, verifiable, and belongs to a
  co-organizer.

### 6.2 C6 — if it is kept anyway

Spend the first ~5 hours turning the assumption into the contribution: **test response consistency
directly** — does the threshold estimated from a model's vignette ratings predict its self-report threshold
under an independent manipulation? Report *that* as the headline and the rescaling as a secondary
application. A paper titled around "anchoring vignettes do/don't transfer to LLM self-report, and here is
the test" is defensible whichever way it lands, whereas the rescaling-first version has an undefended
flank. This raises C6 from FAIL to a weak PASS. It does not make it top-3.

### 6.3 C9 — the only fix, and if it can't be done, don't submit

Move the mood induction **out of the probe's context window** (induce in a separate session and persist
only a compressed state, or accept that you cannot and abandon), and **pre-register a lexically matched,
affectively neutral induction control**. Without both, the priming confound is unclosed and the result is
uninterpretable regardless of which way it lands. Given the remaining budget, I do not believe both fit
alongside anchor pretesting. **Recommendation: drop C9.**

### 6.4 Applies to whichever ships
- Fix the arXiv:2603.21396 attribution (§1.5).
- File under the correct track (C1 → Track 4).
- Retitle to name a thing.
- State the falsification condition and the power analysis *before* the results section. The organizer
  flagged fabricated results as fatal; visible pre-commitment to a falsifier is the cheapest available
  credibility signal, and it survives the automated AI-slop screening pass better than polished prose does.
