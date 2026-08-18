# PROJECT STATE — CLOSED

> Written 2026-08-17. **The Null Ladder is submitted. The research is closed.**
> Nothing here needs continuing. This file exists so a later reader knows where things landed.

## Status

| | |
|---|---|
| **Submitted** | Yes — Apart Research Digital Minds Research Sprint, Track 4, solo (Dhruv Mulay) |
| **Deadline** | Mon 2026-08-17 13:59 Berlin (= Sun 23:59 AoE). Met. |
| **Paper** | `paper/null_ladder.pdf` — 12pp (9 body, refs + 3 appendices) |
| **Repo** | https://github.com/Mulaydm10/null-ladder — public |
| **Resubmission** | Was allowed before the deadline; that window has closed |

## The finding, as finally stated

Three generators of two, three and four structural parameters reach one, two and all three of the
checks: Cronbach's α, AUC against a declared null, and the AIAG gauge study's part-to-part variance
share. **Each statistic cost the adversary exactly one more parameter.** The four-parameter
generator (N6) lands inside the model range on all three at once and no model arm dominates it.
*These checks measure imitation cost, not proof.*

## What governs any future writing about this

1. **`tasks/01_research_track/CLAIMS.md` §4h governs** and supersedes §4g and CORRECTION C1. It
   lists six now-forbidden claims. §5 is the standing forbidden-claims table.
2. **`CITATIONS.md`** — nothing about anyone else's work ships without a VERIFIED row. Six citation
   errors were caught this way; Dorner and Xie remain unverified and must not be cited directly.
3. **`PREREGISTRATION.md`** D1–D12 — never edit a D-block; append. D7, D10 and D12 all fired
   against us.
4. **`RESULTS.md`** — every number, with its correction history (CORRECTION C1, audits A1/A2/B1, D12
   and its correction).

## Known limitations, all disclosed in the paper

- Models are 1.5B–8B with one arm quantised; size and quantisation are confounded; no frontier rung.
- N5 and N6 are **oracle-informed** — their anchors come from the target's realised polarity means.
- `run_n5_keyed_extremity.py` is a **reconstruction**, not a bit-exact replay (α 0.950 vs the
  published 0.961). Every reported N5 number comes from the shipped response table.
- Every rung, models included, fails AIAG's ndc ≥ 5. Best anywhere is 1.26, a lexical lookup table.
- The escalation is a demonstration over generators we thought to build, not a proof.

## Things deliberately left undone

- The body is 9 pages against a 4-page template recommendation (guidelines allowed 4–8).
- Figure 1 illustrates the α-vs-AUC relation, which §4.4 later shows is largely a location contrast;
  the escalation result has no figure.
- References [12] Braun and [13] AIAG are in the bibliography but not cited in the body.
- N4 is skipped in the ladder numbering with no explanation in the paper (it was a mis-built control,
  superseded by N5; recorded in PREREGISTRATION D10).
- A long prior-art list from a review agent (Hewitt & Liang, Perez & Long, Peereboom, Loevinger and
  others) was **never verified** and deliberately not cited. If this work is ever extended, fetch
  those primary sources first — **Perez & Long (2023)** is the most likely genuine omission.

## Lessons worth carrying forward

- **Verify every agent claim against source before acting on it.** The verified findings were
  devastating and correct; the unverified ones would have introduced errors.
- **A large restructure can silently revert a logged fix.** It happened three times. After any
  structural edit, diff the *rendered* artifact against the source and re-grep every cross-reference
  — do not trust the log or a grep-based sweep of the source alone.
