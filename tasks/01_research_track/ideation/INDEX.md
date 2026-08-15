# Ideation run — DIVERGE pipeline output (2026-08-15)

> NOT a locked file. Working output of one idea-generation run. Nothing here is a decision.

## What this is
Output of the DIVERGE-mode creativity pipeline documented in `_method/`
(source: `~/playbooks` on the Omen). Run on 2026-08-15 to generate candidate
research projects for the sprint. **Track still undecided — this is raw material.**

## Files

| File | What it is |
|---|---|
| `CONTEXT_BRIEF.md` | The brief fed to every generator: all 6 tracks, 28h budget, compute reality, one-shot-PDF constraint, rubric, falsifiability bar, disqualifiers |
| `frames/f1_free.md` | 18 ideas — unconstrained generator |
| `frames/f2_mechanism.md` | 18 ideas — must touch the machinery (logits, KV cache, activations); pure prompting banned |
| `frames/f3_question_goal.md` | 18 ideas — must attack the premise, not answer it |
| `frames/f4_narrow.md` | 18 ideas — must complete in <8h, one model, one number |
| `frames/f5_behavioral.md` | 17 ideas — self-report channel switched OFF entirely |
| `frames/f6_distant.md` | 18 ideas — must transplant a named mature method from outside AI/ML |
| `SHORTLIST.md` | The 10 cross-pollinated candidates (C1-C10) |
| `PRIOR_ART.md` | Prior-art adversary report with citations + URLs. **Read before committing to anything.** |
| `_method/` | The pipeline spec + the pilot results establishing which config performs best |

**107 ideas total -> 10 shortlisted -> 6 survived prior-art checking.**

## Adversary verdicts (summary — detail in PRIOR_ART.md)

| ID | Candidate | Verdict | Crowding |
|---|---|---|---|
| C7 | GARP/CCEI audit | **ALREADY DONE** (Chen et al. PNAS 2024, CCEI~0.997) | High |
| C2 | Demand elasticity / PR breakpoint | Partial | Medium |
| C3 | d-prime + below-chance validity | Partial | Medium |
| C5 | Multitrait-multimethod matrix | Partial | Medium |
| C1 | Null-model welfare battery | No prior art | Medium-High |
| C8 | KV-cache splice | No prior art | Medium |
| C9 | Judgment-bias ambiguous cue | No prior art | Medium |
| C10 | Orne real-simulator test | No prior art | Low-Medium |
| C6 | Anchoring vignettes | No prior art | Low |
| C4 | Gauge R&R | No prior art | Low |

## Calibration — how much to trust this
The pipeline's own measured limits, from `_method/`:
1. **An LLM judge cannot rate its own novelty.** Only the web-checking prior-art adversary
   caught ideas that already shipped. Trust `PRIOR_ART.md` over any enthusiasm in the frame files.
2. **Honest ceiling:** these are combinatorial-creativity engines, not transformational-invention
   engines. Even Opus + live search mostly recombines. The transplants (F6) are strong precisely
   because recombination is what the method is good at.
3. **The human makes the final call.** Non-negotiable in the source doc.
4. Frame files are DIVERGE output — judgment was deliberately suspended. They contain
   unfiltered and infeasible ideas by design. Do not read them as recommendations.

## DEEP prior-art pass (2026-08-15, 5 candidates) — SUPERSEDES the shallow verdicts above

One dedicated agent per candidate; ~20-28 searches each; citation graphs, arXiv full text,
Semantic Scholar, OpenReview, ACL Anthology, PhilPapers, Alignment Forum/LessWrong, Eleos AI.
Detail + citations in `deep_C1.md`, `deep_C6.md`, `deep_C8.md`, `deep_C9.md`, `deep_C10.md`.

| ID | Deep verdict | Reviewer risk | Must-cite / threat |
|---|---|---|---|
| C6 anchoring vignettes | **STILL OPEN** | Low | arXiv:2606.09843 (proves the DIF problem exists); must distinguish from LLM-as-judge anchoring |
| C9 judgment-bias task | **STILL OPEN** | Partial, defensible | COLM 2026 arXiv:2607.12631 (null result on IGT); Coda-Forno arXiv:2304.11111 |
| C1 null-model battery | **STILL OPEN** | Low-Med | DenialBench arXiv:2604.25922 names this gap in its OWN limitations; Lindsey arXiv:2603.21396 |
| C10 Orne real-simulator | **PARTIALLY DONE** (downgraded) | Mod-High | arXiv:2510.24797 answers sincere-vs-performative causally via SAE deception features |
| C8 KV-cache splice | **PARTIALLY DONE** (downgraded) | **High** | Beckmann & Butlin arXiv:2604.17031 — same technique family, public code, 4 months old |

### What changed vs the shallow pass
- **C8 and C10 both dropped a grade.** The shallow pass said "no prior art" for both; it was wrong.
- **C8 is additionally an organizer-broadcast target** — sprint Track 5 text namechecks the KV cache,
  so weekend competition is likely.
- **C1's best framing moved**: the "ladder" half is getting crowded, but ZERO of ~10 relevant papers
  report Cronbach's alpha / test-retest / Gauge R&R for any welfare instrument. Lead with the
  reliability gap, not the ladder.
- **C6 and C9 held up unchanged.**

### Standing recommendation after the deep pass
C6 and C9 are the cleanest ground. C1 is strong if repositioned around reliability quantification.
C8 and C10 both now need an explicit differentiation argument to survive review.

## DECISION (2026-08-15): C1 selected. See `C1_DOSSIER.md`.

Judge verdict (`JUDGE_VERDICT.md`, Opus, 23 searches): C1 **PASS**, C6 **FAIL**, C9 **FAIL**.
No LEAN WIN. Ranking C1 > C6 > C9. C1 top-5 probability ~55-60% WITH the reframe, ~25-30% without.

**`C1_DOSSIER.md` is the plan of record** — thesis, track mapping (Track 4 primary), verified prior
art, the judge's critique + how the design answers it, full experiment plan, risks, requirements.

### TWO VERIFIED CITATION CORRECTIONS — do not reuse the old versions
1. arXiv:2603.21396 is **Macar, Yang, Wang, Wallich, Ameisen, Lindsey — "Mechanisms of Introspective
   Awareness"**, NOT "Lindsey et al." The Lindsey/Anthropic paper is **arXiv:2601.01828**
   ("Emergent Introspective Awareness in LLMs"). Verified on arxiv.org.
2. The claim "DenialBench's limitations name the missing dead-salmon control and reliability metrics"
   is **FALSE**. Verified against arxiv.org/html/2604.25922v1 — its limitations are single-dataset,
   binary classification, LLM-as-judge, no ground truth, confounds. **C1 must assert the gap on its
   own authority, not claim the field requested it.**
