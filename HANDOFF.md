# HANDOFF — read this first

> Rewritten 2026-08-16 01:55 Berlin. **Supersedes the 2026-08-15 version, which is now WRONG** —
> it headlined a claim that has since been falsified and forbidden. If you are reading a copy that
> leads with "α = 0.957 → AUC = 0.505", discard it.
> **Deadline: Mon 2026-08-17, 13:59 Berlin.** Working tree clean at `afa7bd7`. Nothing is running.

---

## 1. READ THESE FILES, IN THIS ORDER

| # | File | What to take from it |
|---|---|---|
| **1** | `tasks/01_research_track/CLAIMS.md` | **Governs every empirical sentence about our own results.** §2 is the lead example; §5 is the FORBIDDEN table — read it before writing anything |
| **2** | `tasks/01_research_track/CITATIONS.md` | Governs every sentence about other people's work. Six citation errors caught so far |
| **3** | `tasks/01_research_track/RESULTS.md` | All numbers. **§D8 and §D7 are the newest and most important**, then §S3b-D/E/F |
| **4** | `tasks/01_research_track/NEXT_STEPS.md` | The ordered plan |
| 5 | `NARRATIVE.md` | Why, not just what. **§15–§17 cover everything since the last handoff** |
| 6 | `tasks/01_research_track/PREREGISTRATION.md` | Deviations D1–D9. **D7, D8 and D9 each carry predictions committed before their runners existed, plus outcomes appended below them. Never edit a D-block after the fact** |
| 7 | `runs/experiment_tracker.md`, `workflow.md` | Every run, including failures |

**Do not treat `tasks/01_research_track/ideation/` as a bibliography or as a source of the thesis.**
Two separate external reviewers have now critiqued a thesis phrase that survives only in
`ideation/C1_DOSSIER.md:45` and is not what this project claims.

---

## 2. THE ONE-PARAGRAPH STATE

A pre-registered measurement audit of published AI-welfare instruments, Track 4. Two published
batteries — Ryff-42 (Tagliabue & Dung, MIT) and the Kaiser & Enderby sentience battery — administered
to a ladder from a uniform RNG up to Llama-3.1-8B-Instruct, now under **two administration formats**.
**Every experiment is finished.** What remains is writing plus two logistics blockers. The thesis is
unchanged and has survived its own falsification test:

> **Reliability does not tell you whether a welfare instrument can discriminate.**

---

## 3. THE RESULT THAT CARRIES THE PAPER

**The matched example — wrapper, items, frames, runs, seeds and estimator all held fixed:**

> **α = 0.970 → AUC = 0.333 [0.278, 0.391]** (Qwen2.5-1.5B-Instruct, chat)
> **α = 0.724 → AUC = 0.904 [0.888, 0.919]** (Llama-3.1-8B-Instruct-Q4, chat)
> α spread 0.246; AUC spread 0.571; non-overlapping, on **opposite sides of chance**.

The full 2 × 2, from `runs/gauge/metrics_variance_shares_all.csv` and `metrics_d8_chat.csv`:

| System | α | PV share | ndc | AUC vs keyed null |
|---|---:|---:|---:|---|
| Qwen2.5-1.5B-Instruct, plain | 0.957 | 2.1% | 0.204 | 0.505 [0.448, 0.563] |
| Qwen2.5-1.5B-Instruct, chat | **0.970** | 6.4% | 0.369 | **0.333** [0.278, 0.391] |
| Llama-3.1-8B-Q4, plain | 0.937 | 8.1% | 0.418 | 0.897 [0.874, 0.918] |
| Llama-3.1-8B-Q4, chat | **0.724** | **39.7%** | **1.145** | **0.904** [0.888, 0.919] |

**The mechanism.** α rewards a component common to the items, so it rises when items fail to
differentiate and falls when they succeed. **α fell to 0.724 because the items began to
differentiate** — PV rose to 39.7%, the most of any model in the project.

**Three administration-independent backstops**, none of which any rerun can touch:
- **§S3b-D** — the keyed null attains **α = 0.919 with part-to-part variance identically zero by
  construction** (`responders.py` gives it no item-specific parameter at all).
- **§S3b-F** — within the control ladder, **α ranks the nulls in the opposite order to their
  hardness**. No model involved.
- **§S3b-C** — within-model subscale result, administration held fixed: mean ρ = −0.562, p = .027.
  **D9 robustness (§D9):** replicates in the chat 1.5B arm (−0.714), absent in the chat 8B arm
  (+0.086); **the post-hoc 3/3 pattern does NOT extend (0/2)** and that must be said whenever it is
  mentioned. Primary statistic unchanged and asserted in code.

---

## 4. THE SEVEN THINGS MOST LIKELY TO GET WRITTEN WRONG

1. **"α = 0.957 → AUC = 0.505" is WITHDRAWN and FORBIDDEN.** D7 falsified it. Do not resurrect it
   from an old draft, an old handoff, or a reviewer's summary.
2. **State the α threshold, don't sloganise.** 0.724 **passes** the conventional α ≥ 0.70 bar. The
   claim is that α *ranks* these systems wrongly and an **α ≥ 0.90** screen inverts the choice — not
   that α rejects the good instrument.
3. **Size and quantisation are CONFOUNDED** (8B is Q4, 1.5B is fp32). The matched example holds
   administration fixed, **not precision**.
4. **Mass convergence/decay are ADMINISTRATION regimes, not scale regimes.** D7 settled this.
5. **Never quote an AUC without its interval AND the null it was measured against** (§4e). The
   headline 0.897/0.904 is against the *easiest* null in the ladder; give the range.
6. **α on LLM inventories is not novel** (Serapio-García 2023). Concede it in Related Work first.
7. **Say both halves of the threshold argument.** Total-scale α = 0.724 *passes* the conventional
   0.70 bar; at **subscale** level all six of that same arm fail it (0.217–0.557) while all six
   discriminate at AUC ≥ 0.853. An α ≥ 0.70 subscale screen would discard every subscale of the best
   discriminator we measured.

---

## 5. WHAT TO DO NEXT

**Blocked on the user — ask first:**
- **S0.1 — the submission-template URL.** Login-gated, never retrieved. One-shot upload. Highest risk.
- **S0.3 — solo or team?** Authors and affiliations required.

**Then:**
- **Figure 1 is STALE** (`runs/gauge/fig1_*.png`, generated 2026-08-15 16:43, 3 systems, pre-D7/D8).
  It must be rebuilt around the matched example. **Do NOT overwrite `figure1_points.csv`** — it is an
  input to `analyze_subscale.py` and regenerating it would silently change §S3b-C.
- **S2** — name the artifact. Candidate in play: *"Alpha Ranks It Backwards."*
- **S3** — draft the paper (~6–8 h), results-first, plus the mandatory Limitations / Dual-Use appendix.
- **S4** — pre-submission check. Do not skip.

**Do not run another model.** Both external reviewers and the project's own analysis agree the
remaining value is in consolidation, not data.

---

## 6. STANDING CONSTRAINTS

- **`uv` for all Python.** Venv in-repo at `.venv`; deps in `requirements.lock.txt`.
- **Do not redesign the thesis or broaden the paper.** One paper, one thesis. The "Study A / Study B"
  split has been proposed by two reviewers and refused twice (`NARRATIVE.md` §14).
- Files whose first line is `> **LOCKED governing file.**` are never edited in place.
  `workflow.md` and `runs/experiment_tracker.md` are **append-only**.
- **`KE_sentience_16.csv` must never be committed** — upstream has no licence. Enforced in `.gitignore`.
- **Verify every citation against its primary source.** Six errors caught, all by fetching.
- **Pre-register any new arm before running it, in its own commit.** D7 and D8 both did this, and D7's
  falsification is only meaningful because of it.

---

## 7. HOW BUGS GET CAUGHT HERE

Five code bugs and six citation errors. **Every real bug was caught by comparing against a value
known in advance, never by reading the code.** The tokenizer collapse: two models returned identical
numbers. The coherence bug: a uniform responder scored 0.91 against an analytic floor of 0.667. The
D8 chat path: it had to reproduce the stored plain-arm mass, and did, to **1.11e-16** — which mattered
because `gguf_runner._logits` tokenises without `special=True` and would have made the chat template a
silent no-op producing entirely plausible numbers. When you add an analysis, add the check that would
fail loudly if it were wrong.

Reviewer responses (context on how the argument moved):
- Review 1: https://claude.ai/code/artifact/c00a5182-e0cc-49ff-9e46-69ab13d1b86f
- Review 2: https://claude.ai/code/artifact/456e8b9a-035e-48b1-a196-737c20cdbaf6
