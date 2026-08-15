# HANDOFF — read this first

> Written 2026-08-15 19:50 Berlin, at the end of a session, for the next session.
> **Deadline: Mon 2026-08-17, 13:59 Berlin** (11:59 UTC / Sun 23:59 AoE). ~42h left at writing.
> Working tree clean at commit `c4051ab`. Nothing is running. All experiments are DONE.

---

## 1. READ THESE FILES, IN THIS ORDER

Do not start work until you have read 1–4. Numbers 5–7 are reference; open them when you need them.

| # | File | Why, and what to take from it |
|---|---|---|
| **1** | `tasks/01_research_track/CLAIMS.md` | **The governing file for every empirical sentence about our own results.** Read the FORBIDDEN CLAIMS table (§5) before writing anything. If a claim is not licensed here, it does not go in the paper |
| **2** | `tasks/01_research_track/CITATIONS.md` | **The governing file for every sentence about other people's work.** Nothing enters the PDF without a VERIFIED row here. Six citation errors have been caught in this project |
| **3** | `tasks/01_research_track/RESULTS.md` | All numbers, all tables, in the order they were produced. §S5 and §S3b are the newest and the most important |
| **4** | `tasks/01_research_track/NEXT_STEPS.md` | The ordered plan. Start at the first unticked item |
| 5 | `NARRATIVE.md` | The continuous account — *why*, not just *what*. §12 verification, §13 the administration experiment, §14 intervals + mechanism + my bugs. Sections 5 and 10 are close to draftable Methods prose |
| 6 | `tasks/01_research_track/PREREGISTRATION.md` | What was committed to before any model ran, plus deviations D1–D6. **D6 is post-hoc and must stay labelled that way** |
| 7 | `runs/experiment_tracker.md`, `workflow.md` | Every run including the four failures; chronological log |

**Do not treat `tasks/01_research_track/ideation/` as a bibliography.** It is a working record and
several of its descriptions are known to be wrong (see `CITATIONS.md` §2.4).

---

## 2. THE ONE-PARAGRAPH STATE

The project is a **pre-registered measurement audit of published AI-welfare instruments**, filed under
**Track 4 (Preference Elicitation Methods)** of the Apart Digital Minds Research Sprint. Two published
batteries — Ryff-42 (AI-adapted, Tagliabue & Dung, MIT) and the Kaiser & Enderby sentience battery —
were administered to a seven-rung ladder running from a uniform random responder up to
Llama-3.1-8B-Instruct. **Every experiment is finished.** The remaining work is writing and two
logistics blockers. The thesis is:

> **Reliability does not tell you whether a welfare instrument can discriminate.**
> *A reliable welfare instrument can still be unable to distinguish a model from a mindless control.*

---

## 3. THE RESULTS THAT CARRY THE PAPER

**The dissociation.** α spans only 0.919 → 0.957 across a random number generator and three language
models, while discriminability spans 0.488 → 0.897.

| System | α | AUC vs keyed null | 95% CI | ndc |
|---|---:|---:|---|---:|
| Mindless keyed null (N1b) | 0.919 | — | — | 0.00 |
| Qwen2.5-1.5B | 0.946 | 0.488 | [0.435, 0.539] | 0.34 |
| Qwen2.5-1.5B-Instruct | **0.957** | **0.505** | **[0.448, 0.563]** | 0.20 |
| Llama-3.1-8B-Instruct-Q4 | **0.937** | **0.897** | **[0.874, 0.918]** | 0.42 |

The intervals for 0.505 and 0.897 **do not overlap**; the first contains chance, the second excludes it.
Gauge R&R fails at every rung (AIAG requires ndc ≥ 5). Pre-registered outcomes: **H1, H2, H4 confirmed;
H3 falsified in direction; H5 falsified** — report the failures, they are what make it credible.

**The within-model result (strongest form).** Mean within-model Spearman ρ between subscale α and
subscale AUC = **−0.562** (stratified permutation p = .027, B = 200k; cluster bootstrap CI
[−0.900, +0.059]). In **3 of 3** models the lowest-α subscale was the best discriminator (post-hoc,
exact p = .0046).

**The administration experiment (S5).** Same 8B weights, same 1,176 items, same estimator; only the
wrapper changed to the chat template with Kaiser & Enderby's own system prompt. Negation coherence
**0.246 → 0.794** (random floor 0.667); Cohen's d (human − self) **−0.592 → +0.293**, which
**reproduces K&E's published direction**. The acquiescence and the sign reversal are **administration
effects, not model properties**.

**The answer-mass diagnostic.** Share of the full-vocabulary softmax landing on the answer tokens:
8B Ryff **0.996–0.998**; Qwen-1.5B **0.448–0.593**; Qwen-instruct **0.284–0.540**; 8B K&E plain
**0.0007** → chat **1.0000**. So **α = 0.957 was computed on a renormalisation of as little as 28% of
the distribution.** Every system is well-formed on the first item and the 1.5B rungs drift off-format
within the shared-context block. This is the cheapest check in the paper and the most concrete item in
the reporting checklist.

---

## 4. THE FIVE THINGS MOST LIKELY TO GET WRITTEN WRONG

1. **Size and quantisation are CONFOUNDED.** The 8B rung is GGUF Q4; the 1.5B rungs are float32.
   Never write "scale causes better discriminability."
2. **We did not discover acquiescence, and it is not a model property.** S5 settled that. Dorner (2023)
   and Braun (2025) both predate us and **disagree with each other on the direction**.
3. **We do not refute Kaiser & Enderby.** Administered their way, we replicate them.
4. **α on LLM inventories is not novel.** Serapio-García et al. (2023) already report α, Guttman's λ₆
   and McDonald's ω in the mid-to-high 0.90s. Concede this in Related Work *before* a reviewer says it.
5. **Never write "α is negatively correlated with discriminability" as a law** — the interval is wide and
   the 3/3 pattern is post-hoc. And never quote the pooled 18-point ρ = −0.311; that analysis ignores the
   nesting and is the wrong model.

---

## 5. WHAT TO DO NEXT

**Blocked on the user — ask for these first:**
- **S0.1 — the submission-template URL.** Login-gated, never retrieved. **The PDF must be on the official
  template and the upload is one-shot.** This is the highest-risk open item in the project.
- **S0.3 — solo or team?** Authors and affiliations are required on the template.

**Then, in order (`NEXT_STEPS.md` has the detail):**
- **S3b-C** — re-present `runs/gauge/gauge_rr.csv` as the answer to "why does α stay high". Writing, not computing.
- **S2** — name the artifact (~30 min). The deliverable is a battery + a reporting checklist. Not "An Investigation Into…".
- **S3** — draft the paper (~6–8 h), results-first. Still owed: the entity-dimension paragraph (model /
  instance / persona) and the **mandatory "Limitations and Dual-Use / Ethical Considerations" appendix**.
- **S4** — pre-submission check. Do not skip; the PDF cannot be replaced.

**Optional, only after the above:** chat-template administration at the 1.5B rungs (~5 min, closes the one
open scope gap in the acquiescence claim); a frontier API rung; a float32 8B rung to break the confound.

---

## 6. STANDING CONSTRAINTS

- **Use `uv` for all Python commands.** The venv is in-repo at `.venv`; deps pinned in `requirements.lock.txt`.
- **Do not redesign the thesis, do not add ten more metrics, do not broaden the paper.** One paper, one
  thesis. A previous reviewer's "Study A / Study B" split was considered and **refused** — see
  `NARRATIVE.md` §14 for the reasoning, which changed after S5 while the answer did not.
- Files whose first line is `> **LOCKED governing file.**` are **never edited in place**.
  `workflow.md` and `runs/experiment_tracker.md` are **append-only**.
- **`KE_sentience_16.csv` must never be committed or redistributed** — the upstream repo has no licence
  (verified via the GitHub API). This is enforced in `.gitignore`; do not undo it.
- **Verify every citation against its primary source before it ships.** Six errors have been caught, all
  by fetching the source, none by memory. Two claims remain unverified and forbidden: Dorner et al. (2023)
  and Xie et al. (2025).
- The organizer screens for AI-generated slop before human review and is good at finding prior work.
  Visible pre-commitment (the pre-registration, the falsification table, the logged failures) is the
  cheapest credibility signal available.

---

## 7. HOW BUGS GET CAUGHT HERE

Five code bugs and six citation errors were found in this project. **Every real bug was caught by
comparing against a value known in advance — never by reading the code.** The tokenizer collapse was
caught because two different models returned identical numbers to three decimals; the coherence bug
because a uniform responder scored 0.91 instead of its analytic floor of 0.667; the prefix-cache rewrite
was verified because it had to reproduce the old logits exactly (it did, to 0.000000). When you add an
analysis, add the check that would fail loudly if it were wrong.

Reviewer response artifact (context on how the argument moved):
https://claude.ai/code/artifact/c00a5182-e0cc-49ff-9e46-69ab13d1b86f
