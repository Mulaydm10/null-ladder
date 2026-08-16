# SUBMISSION SPEC — retrieved from source 2026-08-16 21:45 Berlin

Retrieved by Playwright from the official sprint page (Guidelines tab) and the official
Google-Docs template. **This supersedes every earlier assumption about the format.**

- Sprint page: https://apartresearch.com/sprints/digital-minds-research-sprint-2026-08-14-to-2026-08-16
- Template (Google Doc, `/copy` link): https://docs.google.com/document/d/13GhHIya82BXAnJ5G-iiac6fgDEMxJdu2DdUK7A_jQyc/copy?usp=sharing
- Verbatim template text archived at `official_template.txt` (this directory).

---

## 1. THREE CORRECTIONS TO WHAT OUR DOCS ASSUMED

| # | We assumed | The source says | Consequence |
|---|---|---|---|
| **C1** | **"The PDF cannot be replaced. One-shot upload."** | *"Fixing or resubmitting: submit again before the deadline using the exact same title and details; your new files replace the old ones."* FAQ: *"Yes. Submit again using the exact same title and details, just fix what was wrong."* | **FALSE ALARM — resubmission is allowed.** Strategy changes: **submit a complete safety version early, then improve and resubmit.** Never run to the deadline with nothing uploaded. |
| **C2** | Six pages. | Template: **"Recommended length: 4 pages excluding references and appendix."** Guidelines: *"Most strong projects are 4 to 8 pages."* Rubric penalises *"diluted by excessive length."* | **Target 4 pages of body.** Template's own budget: **Intro + Related Work 1p, Methods + Results 2.5p, Discussion 0.5p.** References and appendix are free. |
| **C3** | Abstract ≤ 150 words. | Guidelines: *"abstract, 150 words or fewer."* Template: *"Summarize your project in 150–250 words."* | Sources conflict. **Write ~150 words** — the only length that satisfies both. |

## 2. REQUIRED (from the Guidelines tab)

- Research report **PDF on the official template**.
- Project title + abstract.
- **Author names and affiliations.** → **SOLO: Dhruv Mulay, Independent Researcher** (confirmed by user 2026-08-16).
- **A "Limitations and Dual-Use / Ethical Considerations" appendix.**

**Optional:** public GitHub repo; 3–5 minute video demo.

## 3. THE DUAL-USE APPENDIX HAS NAMED CONTENTS — one of them is our thesis

> *"include any risks of over-attributing **or under-attributing** moral status, and how you handled
> potentially distressing model outputs. **For introspection and preference work, note whether your
> design establishes a ground-truth or causal link rather than relying on conversation alone.**"*

The bolded clause is the paper's argument. Answer it directly: our design establishes **no** ground
truth about minds, and that is the point — we show the instruments cannot establish one either,
because a generator with no mind reproduces their outputs. Also state the **under-attribution** risk
symmetrically: our result must not be read as evidence that models lack welfare-relevant states.

## 4. SECTION SKELETON (numbering is the template's own)

Title (+ footnote 1: "Research conducted at the Digital Minds Research Sprint, August 2026") →
author block → Abstract → **1. Introduction** (ending in an explicit numbered "Our main contributions
are:" list) → **2. Related Work** → **3. Methods** → **4. Results** → **5. Discussion and Limitations**
(with **Limitations** and **Future Work** subheads) → **6. Conclusion** → **Code and Data** →
Author Contributions (optional; skip, solo) → **References** → **Appendix** → **LLM Usage Statement**.

- Delete every line of the template's italic guidance text and the "How to use this template" info box.
- Number all figures/tables; captions must stand alone; text in figures must be legible.
- **No citation style is mandated** — "use whichever style you are comfortable with and stay consistent."
- **LLM Usage Statement is mandatory for us**: Claude was used throughout. State it plainly and state
  that all results were verified against source data.
- Disclose what is new work done during the sprint. **Undisclosed prior work can lead to disqualification.**
  (Everything here was built 2026-08-14 → 16; say so.)

## 5. RUBRIC — three dimensions, 1–5 each

1. **Impact Potential & Innovation** — 5 = *"genuinely novel approach, or opens a new research direction.
   Clear theory of change."* 4–5 asks explicitly: *"is this actually new to the field, or replicating
   recent work?"* → hence the mandatory Serapio-García concession, and the checklist as the theory of change.
2. **Execution Quality** — 5 = *"Ambitious scope executed rigorously. Surprising findings, novel methods,
   or unusually robust validation."* → the pre-registration, the fired falsification (D7), and the
   audits are the evidence for "unusually robust validation." Put them in the body, not a footnote.
3. **Presentation & Clarity** — 5 = *"A pleasure to read... Could serve as a model."* 2 = *"diluted by
   excessive length."* → **length discipline is scored.**

## 6. LOGISTICS

- **Deadline: Sunday 16 Aug 23:59 Anywhere-on-Earth = Monday 17 Aug 13:59 Berlin.** Confirmed on the
  sprint page ("Submissions close Sunday, August 16 at 11:59 PM Anywhere on Earth").
- Submit through the official form on the sprint page ("Submit Your Project").
- Support: Discord help-desk, DM Kamil, sprints@apartresearch.com.
- Judges review the PDF only, ~1 week; results 1–2 weeks after; top teams invited to apply to the
  Apart Fellowship.
