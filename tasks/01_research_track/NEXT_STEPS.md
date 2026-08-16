# NEXT STEPS
> Written 2026-08-15 16:58 Berlin. Updated 2026-08-16 21:50 (S0 closed).
> **Deadline Mon 17 Aug 13:59 Berlin — confirmed against the sprint page (Sun 23:59 AoE).**
> Experiments are DONE. Everything below is writing, verification, or logistics.
> Tick items off by appending a dated line to `workflow.md`. Update this file as items close.

---

## S0 — BLOCKERS — ✅ **ALL CLOSED 2026-08-16 21:50 Berlin.**
Record: `reference/_submission/SUBMISSION_SPEC.md` (+ verbatim `official_template.txt`).

- **S0.1 ✅ CLOSED.** Template retrieved by Playwright from the Guidelines tab. It was never
  login-gated — it is a public Google-Docs `/copy` link. **Three of our assumptions were wrong:**
  1. **Resubmission IS allowed** ("your new files replace the old ones"). The "one-shot upload"
     premise that shaped the whole endgame is false. **Submit a complete safety version early.**
  2. **4 pages of body**, not six (refs + appendix excluded). Template budget: Intro+RW 1p,
     Methods+Results 2.5p, Discussion 0.5p. Excessive length is scored down in Dimension 3.
  3. **Abstract: guidelines say ≤150 w, template says 150–250 w.** Write ~150 to satisfy both.
  Also newly known: an **LLM Usage Statement** is required of us; undisclosed prior work is a
  disqualification risk (say the work was built 14–16 Aug); the Dual-Use appendix has *named*
  contents, one of which is our thesis (ground-truth/causal link vs conversation alone).
- ~~**S0.2**~~ ✅ **CLOSED 2026-08-15 19:35** — repo initialised, first commit `dbf8c52c`; tracker
  SHAs backfilled by appending a row. Licence/size policy encoded in `.gitignore`.
- **S0.3 ✅ CLOSED.** **Solo. Author block: Dhruv Mulay, Independent Researcher.**

## S1 — VERIFICATION — ✅ **COMPLETE 2026-08-15 17:40.** Record: `CITATIONS.md`

- **S1.1 ✅ RESOLVED.** The 403 was a user-agent block, not permission. Primary PDF read (42,455 words),
  archived at `reference/_primary/`. **The gap-ranking claim is dead** — the paper does not rank gaps.
  Replaced with a checkable word audit (psychometric / Cronbach / internal consistency / test-retest /
  baseline / control condition = **0 occurrences each**). Stronger than what it replaced.
- **S1.2 ✅ RESOLVED.** arXiv:2505.08245 is a systematic review with no coefficients — the attribution was
  wrong. Real source: **Serapio-García et al. 2023 (2307.00184)**, α/λ₆/ω in the mid-to-high 0.90s.
  Must now be cited and positioned against.
- **S1.3 ✅ DONE — 4 further errors found**, all corrected: T&D threshold is **SD < 2.10** not 2.8
  (was wrong inside `CLAIMS.md`); Contreras's DIF/acquiescence numbers are **his citations of others**;
  Beckmann & Butlin is a **conceptual paper**, not a KV-cache experiment.
- **S1.4 ✅ RESOLVED.** K&E repo has **no licence** (`"license": null`). Do not redistribute
  `KE_sentience_16.csv`; ship the parse script + pointer. Ryff-42 is MIT and is fine.
- **⚠ NEW, from this pass — read `CITATIONS.md` §4 before drafting.** Kaiser & Enderby use our exact
  estimator, tested **the same 8B model unquantised**, with a system-prompt administration where ours is
  a plain completion prompt. Our 8B sign reversal is an **administration difference, not a refutation**,
  and adds a mandatory limitation. Their Qwen3-32b is near-perfectly coherent — published evidence
  against extrapolating our acquiescence finding upward.

---

## S2 — NAME THE ARTIFACT (~30min). Cheap, and the judge called it a Presentation deficit.

Prior Apart winners name things: *Omission Attacks*, *ActionLens*, *Splitscreen*.
Do **not** title it "An Investigation Into…". The deliverable is a **battery + a reporting checklist**,
so the name should attach to that object. Decide the title and the checklist name together.

---

## S3 — DRAFT THE PAPER (~6–8h). `CLAIMS.md` governs every empirical sentence.

Recommended order (results-first, so the figure anchors the prose):

1. **Figure 1 + caption — ⚠ THE EXISTING FIGURE IS STALE.**
   `runs/gauge/fig1_reliability_vs_discriminability.png` was generated 2026-08-15 16:43 with **three
   systems, before D7 and D8**, and it plots the **withdrawn** killer example. It must be rebuilt
   around the matched contrast (α 0.970 → AUC 0.333 vs α 0.724 → AUC 0.904).
   **Do NOT overwrite `runs/gauge/figure1_points.csv`** — it is an input to `analyze_subscale.py`,
   and regenerating it with the chat arms would silently change the §S3b-C result.
2. **Results** — the killer example first: α = 0.957 → AUC = 0.505 vs α = 0.937 → AUC = 0.897
3. **Methods** — `NARRATIVE.md` §5 and §10 are close to draftable as-is; must be replicable
   (models, prompts, sampling, metrics)
4. **Introduction** — anchor on Robert Long / Eleos (**co-organizer**): *"we cannot 'just ask'…"*.
   **Do NOT anchor on DenialBench** — that claim was verified false.
5. **Related work** — position against Tagliabue & Dung, Kaiser & Enderby, Macar et al., Méloux et al.
   Quote Macar's *"no discrimination between injected and control trials"* — our exact framing, in print.
6. **Discussion** — lead with the designated illustrative example (the 8B sign reversal)
7. **The adoptable norm** — the reporting checklist. This is what converts a critique into a
   contribution; the judge was explicit that reviewers respond to it.
8. **Add the entity-dimension paragraph** (judge edit (f), still unimplemented): reliability
   statistics presuppose a stable subject, so which entity is measured (model / instance / persona)
   changes what α even means. Cheap, honest, and speaks CMEP's own July-2026 vocabulary.
8b. **Related Work must now do three things it did not before** (`CITATIONS.md` §3, §4):
   - concede **Serapio-García et al. 2023** — computing α/ω on an LLM inventory is *not* novel;
     our novelty is the mindless-null rung and the discriminability comparison
   - address **Braun (2509.08480)**, who finds LLMs biased toward *no* — the opposite of our result;
     frame via the direction-disagreement in the literature (Dorner 2023 vs Braun 2025)
   - state the **Kaiser & Enderby administration delta** explicitly and without triumph
9. **MANDATORY appendix: "Limitations and Dual-Use / Ethical Considerations."** Not optional.
10. **Abstract ≤ 150 words**, written last.

**Limitations that must appear, stated plainly:**
- **Size and quantisation are confounded** (8B is Q4, 1.5B are fp32) — see `CLAIMS.md` §5
- **The K&E arm was administered without the chat template or the authors' system prompt** — a
  plausible cause of the acquiescence we observe. Does NOT affect the α-vs-AUC dissociation (the Ryff
  ladder is administered identically throughout); it bounds the negation-coherence result
- No frontier-scale rung; acquiescence is not claimed to hold at frontier scale — and **K&E's Qwen3-32b
  is near-perfectly coherent**, which is published evidence against extrapolating it upward
- Two batteries, one language, English only
- The scoring pipeline is the defendant; we did not test every published battery

---

## S3b — THREE CHEAP ANALYSES BEFORE DRAFTING (~1h total, all on data already on disk)

From the external review of 2026-08-15, filtered. Two of its proposals were requests for work already
done — the subscale analysis **is** Figure 1 (18 points), and the variance decomposition **is**
`runs/gauge/gauge_rr.csv` (EV / AV / interaction / GRR / PV / TV). Those are presentation tasks.
What is genuinely missing is this:

- ✅ **A. DONE.** `analyze_auc_ci.py` → `metrics_auc_ci.csv`. Cluster bootstrap over administrations
  (B = 4,000). **0.505 → CI [0.448, 0.563] contains 0.5; 0.897 → CI [0.874, 0.918] excludes it; the
  intervals do not overlap.** Anomaly to report: both 1.5B rungs separate from the lexical null N2
  *below* 0.5 (0.387 / 0.415) — the null out-scores them. Always quote AUC with its interval.
- ✅ **A2. DONE (unplanned, and it became a mechanism).** The S5 answer-mass diagnostic had never been
  run on the 1.5B rungs. `check_ryff_mass.py` → `diag_ryff_1p5b.json`: mass **0.448–0.593** (base),
  **0.284–0.540** (instruct), vs **0.996–0.998** at 8B. **α = 0.957 was computed on a renormalisation
  of as little as 28% of the distribution.** All systems are well-formed on item 1 and the 1.5B rungs
  drift off-format within the block. See `CLAIMS.md` §4b for what this licenses and forbids.
- ✅ **B. DONE — and the flagged phrasing problem is now SOLVED, not merely prohibited.**
  `src/01_research_track/gauge/analyze_subscale.py` → `runs/gauge/metrics_subscale_alpha_vs_auc.csv`.
  The pooled n=18 correlation (ρ = −0.311, p = .21) was the **wrong model** — the six subscales are
  nested in three models, so the points are not independent. Holding the model fixed:
  **mean within-model Spearman ρ = −0.562**, stratified permutation (B = 200,000) **p = 0.027**
  two-sided, P(null ≥ observed) = 0.989, cluster-bootstrap 95% CI **[−0.900, +0.059]**.
  **Licensed:** *"Higher internal consistency does not correspond to better discriminability across
  subscales: the mean within-model rank correlation between α and AUC is −0.56 (stratified
  permutation p = .027), and in all three models the lowest-α subscale was the best discriminator
  against the mindless null (post-hoc, exact p = .0046)."*
  **Still forbidden:** "α is negatively correlated with discriminability" as a general law — the
  bootstrap interval [−0.90, +0.06] shows the magnitude is poorly determined, and the 3/3 pattern
  was noticed before it was tested. Report the interval and the post-hoc label every time.
- ✅ **C. DONE 2026-08-15 20:10.** `analyze_variance_shares.py` → `runs/gauge/metrics_variance_shares.csv`
  (no new data; re-presents `gauge_rr.csv`). **The answer: α and an AIAG gauge study differ in the unit
  of analysis, so the variance α reports as reliability is the variance the gauge study prices as
  error.** Part-to-part variance is **8.1% / 5.5% / 2.1%** at the three models and **exactly 0.000%**
  for the keyed null that scores **α = 0.919** — and that null is a *construction proof*, since
  `responders.py` gives it no item-specific parameter at all. Largest PV share and best ndc anywhere
  belong to **N2, a mindless lexical lookup table** (44.2%, ndc 1.26, α = −0.606). Written to
  `RESULTS.md` §S3b-D and `CLAIMS.md` §4c. **New prohibition:** the within-model α/PV rank reversal is
  descriptive only — n = 3, post-hoc, exact-reversal probability 1/6, never with a p-value.

- ✅ **D. DONE 2026-08-15 20:10 — the variance decomposition** (this was item C above; see there).
- ✅ **E. DONE 2026-08-15 21:10 — answer-set mass BY ITEM POSITION.** `check_mass_by_position.py`
  → `mass_by_position.csv`. **This falsified a claim `CLAIMS.md` §4b was already licensing.** The
  8B's first item is **0.821–0.926, the worst in the ladder** (the 0.98–0.996 range came from the
  1.5B rungs only, and `diag_8b_ryff.json` never stored a first-item value). The regimes differ in
  the **direction** of the trend: 8B **converges** (ρ +0.436/+0.449/+0.713, p ≤ .004) to 1.000 from
  item 10; both 1.5B rungs **decay** (ρ −0.891 to −0.474) to 0.107–0.243. Guard reproduces
  `diag_ryff_1p5b.json`'s first/mean/min to 1e-6 on all six frames. §4b struck and corrected in
  place; §4d added. **Checklist item upgraded to "report answer-set mass by position"** — a
  single-item check ranks these systems backwards.
- ✅ **F. DONE 2026-08-15 21:20 — what makes a null hard.** `analyze_null_choice.py` →
  `metrics_null_choice.csv`, **zero new compute**. **α ranks the nulls in the opposite order to
  their actual hardness:** N1b (α = 0.919, PV = 0.000%) is the **easiest** null for **3/3** models;
  N2 (α = −0.606, PV = 44.2%, more than any real model) is the **hardest**. The thesis, a third
  time, **with no model involved**. Robustness: the 8B excludes 0.5 vs **5/5** nulls (0.823–0.897),
  both 1.5B rungs vs **1/5** in the wrong direction — **the dissociation survives every choice of
  null.** New mandatory disclosure (§4e): the headline 0.897 is against the *easiest* null and must
  be quoted with the range. No p-value permitted (n = 5, ties at PV = 0).

**Refused from that review: splitting into "Study A / Study B" with administration-sensitivity as a
co-equal second study.** At T−44h with zero words written, two framings, two related-work sections and
a 150-word abstract carrying both is the largest single risk to the submission — and it runs against
the standing instruction not to broaden the paper. The administration result is a Discussion section
plus a limitation. One paper, one thesis. Track 4 gets full credit for it there.

---

## S4 — PRE-SUBMISSION CHECK (~1h). Do NOT skip. (Resubmission IS allowed — but check anyway.)

- Every empirical sentence traced to a row in `CLAIMS.md`
- No forbidden claim present (`CLAIMS.md` §5 — **10 rows**)
- Every citation traced to a **VERIFIED** row in `CITATIONS.md`; no sentence about another
  paper without one. Dorner (2023) and Xie (2025) are still unverified — drop or fetch
- `KE_sentience_16.csv` excluded from any public repo (no upstream licence)
- Abstract ~150 words (≤150 per Guidelines, 150–250 per template — ~150 satisfies both); author block present
- **LLM Usage Statement present** (mandatory for us); prior-work disclosure present (all work built 14–16 Aug)
- Body ≤ 4 pages excluding references and appendix
- Every template guidance paragraph and the "How to use this template" info box DELETED
- Mandatory Limitations/Dual-Use appendix present
- Methods replicable: models, prompts, sampling, metrics all stated
- Track filed as **Track 4**; cross-track relevance in the abstract, not as the anchor
- Falsification conditions and the pre-registration stated **before** the results section —
  visible pre-commitment is the cheapest credibility signal and survives the AI-slop screen better
  than polished prose
- Figure legible in greyscale and at print size
- Repo link (if shared) contains code + parsed instruments + provenance

---

## S5 — OPTIONAL, ONLY IF S0–S4 ARE COMPLETE

Do not start any of these while a blocker is open. They are upside, not requirements.

- ✅ **DONE 2026-08-15 18:05 — the K&E chat-template arm.** Result: the acquiescence **is**
  administration-induced (coherence 0.246 → 0.794) and the 8B sign reversal **recovers K&E's published
  direction** (d −0.592 → +0.293). Answer-set mass 0.0007 → 1.0000. Core Ryff result untouched
  (its own mass is 0.9955–0.9979). See `RESULTS.md` §S5, `CLAIMS.md` §3, `PREREGISTRATION.md` D6.
- ✅ **D7 — chat administration at the 1.5B Instruct rung. DONE 2026-08-16 00:05. ITS FALSIFICATION
  FIRED.** Pre-registered at `60d1a48` before the runner existed. P1/P2/P4 passed; **P3 FAILED**:
  AUC 0.505 → **0.333 [0.277, 0.390]**, excluding 0.5. Per D7's own terms **the killer example
  "α = 0.957 → AUC = 0.505" is WITHDRAWN and is now a forbidden claim.** Direction reported as fact:
  AUC *fell*, the arm separates from **all five** nulls **below** 0.5 (0.247–0.343) with the lowest
  mean well-being in the ladder (2.872) — so the objection it tested ("administer it properly and it
  discriminates") is **also** refuted. Also corrected §S3b-E: mass convergence/decay are
  **administration** regimes, not scale regimes.
- ✅ **D8 — chat administration at the 8B rung. DONE 2026-08-16 01:05. CLOSES THE CONFOUND D7 OPENED
  AND RESTORES A STRONGER EXAMPLE.** Pre-registered at `ef47cfe`. **Q2 PASSED** — the 8B excludes 0.5
  against **all five nulls under both administrations** (0.823–0.897 plain; 0.829–0.904 chat), so its
  discriminability is administration-robust. **Q3 FAILED and was the find: α 0.937 → 0.724** with PV
  8.1% → **39.7%** and ndc 0.418 → **1.145**. **α fell because the items began to differentiate.**
  Matched example, wrapper held fixed: **α = 0.970 → AUC = 0.333** vs **α = 0.724 → AUC = 0.904**,
  non-overlapping, opposite sides of chance. Threshold stated: 0.724 passes the conventional 0.70
  bar, so only an **α ≥ 0.90** screen inverts the choice — stronger wording is forbidden.
- **Chat administration at the 1.5B BASE rung — deliberately NOT done, and no claim is made.** The
  base checkpoint ships a ChatML template it was never trained against, and `model_runner.py` chose
  the plain prompt precisely so base-vs-instruct would not be confounded by formatting.
- **A frontier API rung** — the one thing that would most strengthen the acquiescence claim.
  Bounded cost, out of pocket. Would let us say something about frontier scale, which we currently cannot.
- **A float32 8B rung** to break the size/quantisation confound. Needs hardware we do not have locally;
  the Omen is the only candidate.
- Publish the reporting checklist as a standalone artifact.

---

## STATUS AT TIME OF WRITING
- Experiments: **DONE.** Nothing running. Machine free.
- Written: `PREREGISTRATION.md`, `RESULTS.md`, `CLAIMS.md`, `NARRATIVE.md`, `workflow.md`,
  instruments + provenance, 11 code modules, all raw data.
- Synced to Omen: all five documents, checksum-verified.
- **Verification: DONE** (S1 closed 17:40). Bibliography verified in `CITATIONS.md`.
- **Not started: the paper itself.**
- Blockers remaining: **S0.1 template URL**, **S0.3 solo vs team**. (S0.2 closed.)
- **S3b is now fully complete (A, A2, B, C).** The next unblocked item is **S2 — name the artifact**, then **S3 — draft**.
