<div align="center">

# The Null Ladder

### Mindless controls for AI-welfare instruments

*What does a reliability statistic actually cost an adversary?*

[![Paper](https://img.shields.io/badge/paper-null__ladder.pdf-1f2937?style=flat-square)](paper/null_ladder.pdf)
[![Sprint](https://img.shields.io/badge/Apart-Digital%20Minds%20Sprint%202026-e05d3a?style=flat-square)](https://apartresearch.com/sprints/digital-minds-research-sprint-2026-08-14-to-2026-08-16)
[![Track](https://img.shields.io/badge/track-4%20·%20Preference%20Elicitation-2a78d6?style=flat-square)](#)
[![Pre-registered](https://img.shields.io/badge/pre--registered-D1–D12-1baf7a?style=flat-square)](tasks/01_research_track/PREREGISTRATION.md)

</div>

---

> AI-welfare research administers human questionnaires to language models and screens them with
> reliability statistics. We ran two published welfare batteries through a ladder of generators
> that contain **no model at all**.
>
> **Every statistic we tried was reached by one — and each cost the adversary exactly one more parameter.**

<br>

<div align="center">
<img src="runs/gauge/fig1_alpha_vs_discriminability.png" width="88%" alt="Cronbach's alpha plotted against discriminability from a mindless null, one point per subscale">
<br>
<sub><b>Reliability does not predict discriminability.</b> One point per subscale. The grey band is the
mindless keyed null's <i>own</i> α range — it sits inside the region where real subscales live.</sub>
</div>

<br>

## The ladder

| Generator | Params | α | AUC vs N1b | PV share | Reaches |
|:--|--:|--:|--:|--:|:--|
| `N1b` keyed intercept | 2 | ≈0.94 | — | 0.00% | α |
| `N5` keyed extremity | 3 | 0.961 | 0.880 | 0.11% | α + AUC |
| **`N6` composite** | **4** | **0.960** | **0.781** | **14.62%** | **all three** |
| *Llama-3.1-8B-Q4 · chat* | *8×10⁹* | *0.724* | *0.904* | *39.74%* | — |
| *Llama-3.1-8B-Q4 · plain* | *8×10⁹* | *0.937* | *0.897* | *8.07%* | — |
| *Qwen2.5-1.5B-Instruct · chat* | *1.5×10⁹* | *0.970* | *0.333* | *6.42%* | — |

`N6` sits inside the model range on all three statistics at once, and no model arm dominates it.

> **These checks measure imitation cost, not proof.**

> [!IMPORTANT]
> `N5` and `N6` are **oracle-informed**. Their extremity anchors come from the target's realised
> polarity means, which the published appendix does not contain. They bound what an *informed*
> adversary achieves — not what an uninformed one would. See §4.3.

<br>

## Repository

| | |
|:--|:--|
| 📄 &nbsp;[`paper/`](paper/) | The report, its HTML source, and `build_pdf.py` |
| 🔒 &nbsp;[`PREREGISTRATION.md`](tasks/01_research_track/PREREGISTRATION.md) | Hypotheses and the frozen ladder, with **twelve logged deviations — three fired against us** |
| ⚖️ &nbsp;[`CLAIMS.md`](tasks/01_research_track/CLAIMS.md) | What the paper may and may not say. §5 is a forbidden-claims table; **§4h governs** and withdraws an earlier claim |
| 📊 &nbsp;[`RESULTS.md`](tasks/01_research_track/RESULTS.md) | Every number, with its correction history |
| 📚 &nbsp;[`CITATIONS.md`](tasks/01_research_track/CITATIONS.md) | Verified bibliography — **six citation errors were caught here before they shipped** |
| 🧪 &nbsp;[`src/…/gauge/`](src/01_research_track/gauge/) | Responders, metrics, runners, analyses |
| 📦 &nbsp;[`runs/gauge/`](runs/gauge/) | Raw response tables and derived metrics |
| 📓 &nbsp;[`workflow.md`](workflow.md) | Every run and every failure, in order |

<br>

## Reproducing

```bash
uv venv && uv pip install -r requirements.lock.txt

uv run python src/01_research_track/gauge/run_n6_composite.py        # the composite adversary
uv run python src/01_research_track/gauge/run_n5_keyed_extremity.py  # the keyed-extremity control
uv run python src/01_research_track/gauge/analyze_d10.py             # the location audit
uv run --with playwright python paper/build_pdf.py                   # rebuild the PDF
```

Several analyses assert a published value against recomputation, so the pipeline **fails loudly**
rather than quietly if a number drifts.

<br>

<details>
<summary><b>Honest notes</b> — the limits, stated plainly</summary>

<br>

- **`run_n5_keyed_extremity.py` is a reconstruction, not a bit-exact replay.** N5 was built inline
  before the generators were consolidated into scripts, and its RNG state was not preserved. It
  reproduces the published statistics to within draw noise (α 0.950 vs 0.961). Every reported N5
  number comes from the shipped response table.
- **The model rungs are 1.5B–8B, one arm quantised.** There is no frontier rung. Size and
  quantisation are confounded, and the paper says so.
- **The escalation is a demonstration over generators we thought to build**, not a proof that no
  statistic can work. The burden sits with anyone claiming a statistic is diagnostic.
- **Every rung, models included, fails AIAG's ndc ≥ 5.** The best anywhere is 1.26, and it belongs
  to a lexical lookup table.
- [`ideation/`](tasks/01_research_track/) is deliberately **not** published — it is a working record
  and several of its descriptions are known to be wrong.

</details>

<details>
<summary><b>Instruments and licensing</b></summary>

<br>

- **Ryff-42 (AI-adapted)** — Tagliabue & Dung, [arXiv:2509.07961](https://arxiv.org/abs/2509.07961).
  MIT licensed; redistributed here with attribution.
- **Kaiser & Enderby sentience battery** — [arXiv:2601.15334](https://arxiv.org/abs/2601.15334).
  The upstream repository carries **no licence**, so `KE_sentience_16.csv` is **not redistributed**;
  we ship the parse script and a pointer. The response tables here contain item IDs and
  probabilities only — our measurements, not their instrument.

</details>

<details>
<summary><b>LLM usage</b></summary>

<br>

Claude (Anthropic) was used throughout as a coding and drafting assistant, and as an adversarial
reviewer of our own claims. It did not decide the research question, the pre-registration, or the
interpretation of any result. Every number was recomputed from the raw response tables. See
Appendix C of the paper.

</details>

<br>

---

<div align="center">
<sub>

**Dhruv Mulay** · Independent Researcher<br>
Research conducted at the Apart Research Digital Minds Research Sprint, August 2026<br>
Code and documentation under [`LICENSE`](LICENSE)

</sub>
</div>
