> **LOCKED governing file.** Do not edit in place. See `GOVERNANCE.md`.

# GOVERNANCE — Locked Files & Contribution Protocol

This file is the source of truth for **how this repository may be modified**.
Every human and AI agent must read it before editing anything.

**Team:** Mulaydm10
**Main Agent (locked-file authority):** Mulaydm10

---

## 1. Locked files (DO NOT EDIT IN PLACE)

Every file below begins with `> **LOCKED governing file.**`

| File | What it governs |
|------|-----------------|
| `README.md` | Repository map and quickstart |
| `GOVERNANCE.md` | This file |
| `LICENSE` | Legal |
| `.gitignore` | What is allowed in the git tree |
| `.gitattributes` | Text/binary normalisation |
| `notes/README.md` | Notes directory contract |
| `notes/ai_onboarding_prompt.md` | Cold-start prompt for any new AI |
| `notes/task_summary_template.md` | Template for new task summaries |
| `src/README.md` | Source layout |
| `src/common/README.md` | Shared utilities contract |
| `src/0X_*/README.md` | Per-task implementation contracts |
| `tasks/0X_*/README.md` | Per-task context |
| `tests/README.md` | Testing contract |
| `runs/README.md` | Runs directory contract |
| `logs/README.md` | Logs directory contract |
| `runs/experiment_tracker.md` | **Header only** — rows are append-only |
| `workflow.md` | **Header only** — rows are append-only |

---

## 2. The Main Agent role

The **Main Agent** (`Mulaydm10`) is the only entity authorised to edit locked files.
If you are unsure whether you are the Main Agent, **you are not**.
Default action: create a new note in `notes/` proposing the change.

---

## 3. How to contribute

### A. Notes, plans, retros
- Create `notes/YYYY-MM-DD_<slug>.md` — never edit existing notes.

### B. Code
- Place new code in `src/0X_*/` or `src/common/`. Do not edit locked READMEs.

### C. Logging a run
- Append a new row to `runs/experiment_tracker.md`. Never modify existing rows.

### D. Tests
- Place tests in `tests/<task_dir>/test_*.py`.

### E. Proposing a change to a locked file
1. Write `notes/2026-08-14_governance_<topic>.md` describing the change.
2. Notify the Main Agent.
3. Only the Main Agent applies the change and appends to the audit log below.

---

## 4. Append-only files

| File | Rule |
|------|------|
| `runs/experiment_tracker.md` | Append rows only; never edit header or prior rows |
| `workflow.md` | Append rows only |

---

## 5. Audit log

| Date | Author | Change |
|------|--------|--------|
| 2026-08-14 | comp_setup | Initial scaffold generated. |
| 2026-08-14 | Mulaydm10 | Corrected GPU/compute wording in `notes/ai_onboarding_prompt.md` and `runs/experiment_tracker.md` (header) — compute target is not finalized; local (Mac mini / Omen CUDA via Tailscale) for now, Colab/Kaggle/cluster kept open. Initial-authorship edit, not a mid-project change. |
| 2026-08-14 | Mulaydm10 | Initial authorship into LOCKED placeholders: `tasks/01_research_track/README.md` (full Digital Minds Research Sprint brief: framing, 6-track menu, rubric, submission requirements, deadline, reading list) and `notes/ai_onboarding_prompt.md` (sprint context + binding research-ethics constraint). Placeholder fill, not a mid-project rewrite. |
