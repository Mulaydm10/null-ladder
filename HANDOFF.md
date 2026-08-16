# HANDOFF — read this first

> Rewritten 2026-08-16 23:30 Berlin; S0 section updated 2026-08-16 21:50. **Supersedes all earlier versions.**
> **DEADLINE: Mon 2026-08-17 13:59 Berlin** (= Sun 23:59 Anywhere-on-Earth, confirmed on the sprint page).
> Judged on a PDF only. **Read `reference/_submission/SUBMISSION_SPEC.md` before writing a word.**
> Working tree clean. Nothing running. **ALL RESEARCH IS CLOSED. The remaining work is writing.**

---

## 0. THE SITUATION IN FOUR LINES

1. **There is no paper.** Zero words. That is the only thing that scores.
2. All experiments and all audits are finished and recorded. Do not run another arm.
3. **Both blockers are closed.** Template retrieved and archived; **solo, Dhruv Mulay, Independent Researcher**.
4. Judged on **Impact & Innovation / Execution Quality / Presentation & Clarity**, 1–5 each, by
   full-time AI researchers, after an automated AI-slop screen. **The PDF CAN be replaced** — resubmit
   with the same title and the new files replace the old (verified on the Guidelines tab 2026-08-16
   21:45). So **upload a complete safety version early**, then improve it.

---

## 1. READ IN THIS ORDER

| # | File | Why |
|---|---|---|
| **1** | `tasks/01_research_track/CLAIMS.md` | Governs every empirical sentence. **§2 = lead result, §4g = the load-bearing finding, §5 = forbidden claims (24 rows)** |
| **2** | `tasks/01_research_track/RESULTS.md` | All numbers. **§D10 is the newest and most important**, then §D8, §D7, §S3b-D/E/F, and the A1/A2 audit |
| **3** | `tasks/01_research_track/CITATIONS.md` | Governs every sentence about other people's work |
| **4** | `tasks/01_research_track/NEXT_STEPS.md` | The plan |
| 5 | `NARRATIVE.md` §§15–18 | Why, not what |
| 6 | `tasks/01_research_track/PREREGISTRATION.md` | D1–D11. **Never edit a D-block; append** |
| 7 | `runs/experiment_tracker.md`, `workflow.md` | Every run and every failure |

**Never treat `tasks/01_research_track/ideation/` as a source.** Three separate reviewers have now
attacked a thesis phrase that survives only in `ideation/C1_DOSSIER.md:45`.

---

## 2. THE RESULT THE PAPER LEADS WITH (changed 2026-08-16 — do not use an older lead)

**D10.** We built the adversary our own reasoning predicted and had never run: **N5, a keyed-extremity
responder — two scalars plus the published reverse-key, zero forward passes, no mind.** It agrees with
positively-worded items and disagrees with negatively-worded ones, which is what the 8B does (raw mean
**1.52** vs **6.15**).

| Check | Defeated by | |
|---|---|---|
| Cronbach's α | N1b (**0.919**) **and** N5 (**0.961**) | ✗ |
| AUC vs a declared null | N5 — reproduces the 8B's profile (0.786–0.880 vs 0.823–0.897) | ✗ |
| **Part-to-part variance / ndc** | only **N2** (44.2%) — whose α is **−0.606**. N1b **0.00%**, N5 **0.11%**, models **2.05–39.74%** | **✓ catches both** |

> **[CORRECTED 2026-08-16 22:25 — S4 check, `RESULTS.md` CORRECTION C1.]** This read *"the part-to-part
> variance is the only one of the three that no mindless generator in our ladder passes."* **False —
> N2_lexical_lookup has 44.2%, more than any model.** The corrected, stronger claim:
> **No single check is sufficient, and NO CONTROL IN OUR LADDER PASSES ALL THREE.** Every mindless
> responder we built fails at least one; all three models pass all three. Also corrected: the model
> range is **2.05–39.74%**, not 8.07–39.74%.

This makes the **AIAG Gauge R&R transfer the load-bearing argument**, not the second one. It also
means *"report discriminability against a declared null instead of α"* **fails its own test** — say so.

**Supporting, in order:** the matched example (α 0.970 → AUC 0.333 vs α 0.724 → AUC 0.904, wrapper
held fixed); the construction proof (keyed null, **α ≈ 0.94 — 40 redraws: mean 0.941, range 0.918–0.954**;
**PV ≡ 0 by construction**);
the administration reversal (same weights, wrapper alone moves Cohen's d −0.592 → +0.293 and coherence
0.246 → 0.794, recovering Kaiser & Enderby's published direction).

---

## 3. THE TWELVE THINGS MOST LIKELY TO GET WRITTEN WRONG

1. **"α = 0.957 → AUC = 0.505" is WITHDRAWN and FORBIDDEN.** D7 falsified it. Do not resurrect it.
2. **Never say the 8B "is the only arm that separates from all five nulls."** N5 does too (§4g).
3. **Every AUC is a marginal-distribution statistic.** It pools 2,646 item-level responses. Mean-centre
   and the 8B's 0.897 becomes **0.513**. Disclose this.
4. **Whenever 0.897/0.904 appears, give the N5 figure too** — 0.597 [0.544, 0.651] / 0.607 [0.569, 0.645].
5. **α values are on different item counts** (8B-chat k=38, Qwen-chat k=42). Like-for-like at k=24 it
   is **0.951 vs 0.664**. State k.
6. **AUC is two-sided.** An arm at 0.333 with an interval excluding 0.5 **does** discriminate —
   downward. Never write "cannot discriminate"; use |AUC − 0.5|.
7. **"Total α passes, subscales fail" is Spearman–Brown**, predicted to within 0.006–0.054 in all five
   arms. Keep only the operational consequence; presenting it as novel is forbidden.
8. **The plain-arm coherence is a marginal-rate effect, not a pairing effect** (shuffled null 0.2434 vs
   observed 0.2456 — a 0.0022 gap). The chat arm's real benchmark is **0.563**, not 0.667.
9. **Size and quantisation are confounded** (8B is Q4, 1.5B fp32). The matched example holds
   administration fixed, **not precision**.
10. **α on LLM inventories is not novel** (Serapio-García 2023). Concede it in the introduction.
11. **The keyed null's α is a SIMULATION DRAW, not a measurement.** 0.919 is the **2nd percentile** of
    40 redraws (mean **0.941**, range 0.918–0.954). Always give the range; quote 0.919 only as the
    realised draw used in the ladder.
13. **"Part-to-part variance is the one number no mindless generator can fake" is FORBIDDEN**, as is
    "models 8.07–39.74%". N2 has 44.2%. Say: no control passes all three checks (CORRECTION C1).
12. **α is computed across POOLED administration frames**, which inflates it — by **+0.127** at the
    8B-chat arm (0.724 pooled vs **0.597** within-frame). Disclose the pooling.

---

## 4. WHAT TO DO NEXT

**S0 IS CLOSED (2026-08-16 21:50).** Template retrieved; spec at
`tasks/01_research_track/reference/_submission/SUBMISSION_SPEC.md` — **read it before drafting.**
**Solo: Dhruv Mulay, Independent Researcher.** Body target is **4 pages**, not six; abstract ~150 w;
an **LLM Usage Statement** is required; resubmission is allowed.

Then: **S2 name it → draft → S4 check.** Budget for four body pages (template's own split: Intro+RW 1p,
Methods+Results 2.5p, Discussion 0.5p): Figure 1 + caption; the D10
result; the matched example; the construction proof; the administration reversal in Discussion; **the
reporting checklist as a boxed, numbered object** (it does not yet exist as one — it is scattered
across §4b/§4d/§4e/§4g and it is the thing a reader adopts); mandatory Limitations/Dual-Use appendix.

**Cut §4a** (exploratory, CI spans zero, fails 0/2 on replication, and its "new fact" is Spearman–Brown).

**Figure:** `runs/gauge/fig1_alpha_vs_discriminability.png` + `.pdf`, rebuilt and correct.
**Do NOT overwrite `runs/gauge/figure1_points.csv`** — it feeds `analyze_subscale.py`.

---

## 5. THE 17 AGENT FINDINGS — STATUS, READ THIS BEFORE CITING ANY OF THEM

Four review agents were run on 2026-08-16. They produced ~21 findings. **These are external
assertions about our code, NOT results from our pipeline. None has entered our documents as a claim.**

- **6 were verified and fixed:** figure unit mismatch; §2 mixed-null span; duplicate CIs; §4a heading;
  the "cannot discriminate" contradiction; the α = 0.724 threshold row.
- **4 were tested:** the location/adversarial-null attack (**true — became D10**); Spearman–Brown
  (**true**); the coherence null (**substantively true**); the `SD < 2.8` stale citation (**true, fixed**).
- **Three more tested 2026-08-16 23:20:** the null α single-draw problem (**A1, true — fixed**);
  α inflated by frame pooling (**A2, true — disclosed**); and **"part is confounded with item order"
  (B1, REFUTED** — no system shows a positional trend in item means, ρ −0.136 to +0.126, all p > 0.39,
  so **D10's load-bearing claim survives**).
- **~12 remain UNTESTED, all Group C (labelling and hygiene, no claim impact).** Examples: `mcdonald_omega` uses PC1 not a factor solution; AV excludes the
  interaction term contra AIAG; the gauge ANOVA omits the run factor so EV absorbs administration
  variance; `n_pairs` 587 vs 588; the cluster-bootstrap docstring states its justification backwards.

**Rule: an untested agent claim must not be asserted in the PDF.** They pose no correctness risk while
unmentioned. If a Limitations paragraph is to cite one, **verify it first.** The agents' hit rate on
the tested subset was high, so do not dismiss them — but do not print them unverified either.

---

## 6. STANDING CONSTRAINTS

- **`uv` for all Python.** Venv in-repo; deps in `requirements.lock.txt`.
- **Do not redesign the thesis or broaden the paper.** The "Study A / Study B" split has been proposed
  by three reviewers and refused three times.
- `workflow.md` and `runs/experiment_tracker.md` are **append-only**. **Never edit a D-block.**
- **`KE_sentience_16.csv` must never be committed** (no upstream licence). Enforced in `.gitignore`.
- **Verify every citation against its primary source.** Six errors caught, all by fetching.
- **Pre-register any new arm in its own commit before running it.** D7's falsification is meaningful
  only because of this, and D10's result is trustworthy for the same reason.

---

## 7. HOW BUGS GET CAUGHT HERE

**Every real bug was caught by comparing against a value known in advance, never by reading code.**
The tokenizer collapse: two models returned identical numbers. The coherence bug: a uniform responder
scored 0.91 against a 0.667 floor. The D8 chat path: it had to reproduce the stored plain-arm mass,
and did, to **1.11e-16**. **My own D10 error: the first adversarial null used a constant `mu`, which
under reverse-scoring can never raise the scored mean — it would have licensed a false all-clear, and
was caught only because the printed scored mean didn't match its target.** When you add an analysis,
add the check that would fail loudly if it were wrong.

Reviewer responses: https://claude.ai/code/artifact/c00a5182-e0cc-49ff-9e46-69ab13d1b86f ·
https://claude.ai/code/artifact/456e8b9a-035e-48b1-a196-737c20cdbaf6
