# The Null Ladder

**Mindless controls for AI-welfare instruments, and what each reported statistic actually costs an adversary.**

Submitted to the [Apart Research Digital Minds Research Sprint](https://apartresearch.com/sprints/digital-minds-research-sprint-2026-08-14-to-2026-08-16)
(14–16 August 2026, with the NYU Center for Mind, Ethics & Policy and Eleos AI Research).
Track 4 — Preference Elicitation Methods. Solo entry: Dhruv Mulay.

📄 **[Read the paper](paper/null_ladder.pdf)**

---

## The result in one table

AI-welfare research administers human questionnaires to language models and screens them with
reliability statistics. We ran two published welfare batteries through a ladder of generators that
contain no model at all. **Every statistic we tried was reached by one, and each cost the adversary
exactly one more parameter.**

| Generator | Free params | α | AUC vs N1b | PV share | Statistics reached |
|---|---:|---:|---:|---:|---|
| N1b keyed intercept | 2 | ≈0.94 | — | 0.00% | α |
| N5 keyed extremity | 3 | 0.961 | 0.880 | 0.11% | α + AUC |
| **N6 composite** | **4** | **0.960** | **0.781** | **14.62%** | **all three** |
| *Llama-3.1-8B-Q4, chat* | *8×10⁹* | *0.724* | *0.904* | *39.74%* | — |
| *Llama-3.1-8B-Q4, plain* | *8×10⁹* | *0.937* | *0.897* | *8.07%* | — |
| *Qwen2.5-1.5B-Instruct, chat* | *1.5×10⁹* | *0.970* | *0.333* | *6.42%* | — |

N6 sits inside the model range on all three statistics at once. **These checks measure imitation
cost, not proof.**

⚠️ N5 and N6 are **oracle-informed**: their extremity anchors come from the target's realised
polarity means, which the published appendix does not contain. See §4.3 of the paper.

## What is here

| Path | |
|---|---|
| `paper/` | The report, its HTML source, and `build_pdf.py` to rebuild it |
| `tasks/01_research_track/PREREGISTRATION.md` | Hypotheses, the frozen ladder, and **twelve logged deviations (D1–D12)**, three of which fired against us |
| `tasks/01_research_track/CLAIMS.md` | What the paper may and may not say. §5 is a forbidden-claims table; **§4h governs** and withdraws an earlier claim |
| `tasks/01_research_track/RESULTS.md` | Every number, with its correction history |
| `tasks/01_research_track/CITATIONS.md` | Verified bibliography. Six citation errors were caught here before they shipped |
| `src/01_research_track/gauge/` | Responders, metrics, runners, analyses |
| `runs/gauge/` | Raw response tables and derived metrics |
| `workflow.md` | Every run and every failure, in order |

## Reproducing

```bash
uv venv && uv pip install -r requirements.lock.txt

uv run python src/01_research_track/gauge/run_n6_composite.py       # the composite adversary
uv run python src/01_research_track/gauge/run_n5_keyed_extremity.py # the keyed-extremity control
uv run python src/01_research_track/gauge/analyze_d10.py            # the location audit
uv run --with playwright python paper/build_pdf.py                  # rebuild the PDF
```

Several analyses assert a published value against recomputation, so the pipeline **fails loudly**
rather than quietly if a number drifts.

## Honest notes

- **`run_n5_keyed_extremity.py` is a reconstruction, not a bit-exact replay.** N5 was built inline
  before the generators were consolidated into scripts; its RNG state was not preserved. It
  reproduces the published statistics to within draw noise. Every reported N5 number comes from the
  shipped response table.
- **The model rungs are 1.5B–8B, one arm quantised.** No frontier rung. Size and quantisation are
  confounded, and the paper says so.
- **The escalation is a demonstration over generators we thought to build**, not a proof that no
  statistic can work.
- `tasks/01_research_track/ideation/` is deliberately **not** published — it is a working record and
  several of its descriptions are known to be wrong.

## Instruments and licensing

- **Ryff-42 (AI-adapted)** — from Tagliabue & Dung ([arXiv:2509.07961](https://arxiv.org/abs/2509.07961)),
  MIT licensed, redistributed here with attribution.
- **Kaiser & Enderby sentience battery** ([arXiv:2601.15334](https://arxiv.org/abs/2601.15334)) —
  the upstream repository carries **no licence**, so `KE_sentience_16.csv` is **not redistributed**.
  We ship the parse script and a pointer. The response tables here contain item IDs and
  probabilities only — our measurements, not their instrument.

## LLM usage

Claude (Anthropic) was used throughout as a coding and drafting assistant, and as an adversarial
reviewer of our own claims. It did not decide the research question, the pre-registration, or the
interpretation of any result. Every number was recomputed from the raw response tables. See
Appendix C of the paper.

## Licence

Code and documentation: see [`LICENSE`](LICENSE). Instruments carry their upstream licences as above.
