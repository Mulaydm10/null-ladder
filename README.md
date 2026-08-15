# Apart Research Hackathon — Digital Minds Research Sprint

Research workspace for the **Digital Minds Research Sprint** (Apart Research, with the NYU
Center for Mind, Ethics & Policy, Eleos AI Research, and CIMC), **14–16 August 2026**.

> Frontier models express values, report internal states, and act as though they have
> interests, yet we lack reliable methods to tell a genuine preference from a portrayed
> character. Over one weekend, design and run experiments that build the empirical
> foundations of AI welfare.

**Deliverable:** a 4–8 page research report (PDF, official template) + optional code repo and
3–5 min demo video.
**Deadline:** Sun **2026-08-16, 23:59 AoE** = **2026-08-17 11:59 UTC**. Hard cutoff.
**Track:** *not yet chosen* — see the track menu in `tasks/01_research_track/README.md`.

Full brief, rubric, submission requirements, and reading list: `tasks/01_research_track/README.md`.

Structured for human researchers and AI agents (Claude, Antigravity) to operate side-by-side.

**Read `GOVERNANCE.md` before editing anything.**

## Tasks

| # | Task | Implementation | Context |
|---|------|----------------|---------|
| 01 | research-track — Digital Minds sprint (track TBD) | `src/01_research_track/` | `tasks/01_research_track/` |

## Quickstart

1. Read this file and `GOVERNANCE.md`.
2. Pick a task. Read `tasks/0X_*/README.md` and `src/0X_*/README.md`.
3. Claim the work — append a row to `runs/experiment_tracker.md` with status `claimed`.
4. Drop a plan in `notes/` e.g. `notes/2026-08-14_task01_plan.md`.
5. Code in `src/0X_*/`. Logs → `logs/`. Run artifacts → `runs/<task>/<YYYY-MM-DD>_<slug>/`.

## Repository Map

| Path | Purpose | Edit policy |
|------|---------|-------------|
| `tasks/0X_*/` | Task descriptions and context | README locked |
| `src/0X_*/` | Task implementations | README locked; code freely added |
| `src/common/` | Shared utilities | README locked; utilities freely added |
| `notes/` | Plans, summaries, retros | Existing notes immutable; create new dated files |
| `data/` | Datasets | Contents fully gitignored |
| `logs/` | Runtime logs | Contents fully gitignored |
| `models/` | Weights and checkpoints | Contents fully gitignored |
| `notebooks/` | Colab/Kaggle notebooks | Freely added |
| `runs/` | Configs, metrics, run records | Artifacts gitignored; `experiment_tracker.md` append-only |
| `submissions/` | Report draft + final submission PDF | Freely added |
| `scratch/` | Personal scratch space | Contents fully gitignored |
| `tests/` | Test suite | README locked; tests freely added |
| `tools/` | Utility scripts | Freely added |
| `workflow.md` | Daily work log | Append-only |
| `GOVERNANCE.md` | Contribution rules | LOCKED |

## For AI Agents

- Start at `GOVERNANCE.md`, then `notes/ai_onboarding_prompt.md`.
- Each subdirectory has a localised `README.md` — enough context to work in that dir alone.
- Use `src/common/` for shared utilities — never duplicate I/O or seeding logic.
- Every run must be appended to `runs/experiment_tracker.md`.
- Locked files (starting with `> **LOCKED governing file.**`) must not be edited.

## License

See `LICENSE`.
