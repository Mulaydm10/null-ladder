> **LOCKED governing file.** Do not edit in place. See `GOVERNANCE.md`.

# src/01_research_track

Implementation directory for **Task 01 — research-track**.

Task context: `tasks/01_research_track/README.md`.

## Goal
*Fill in once the task is understood.*

## Entry point
`src/01_research_track/train.py` (to be created by contributor).

## Conventions
- Import shared helpers from `src/common/` — do not duplicate I/O, logging, or seed utilities.
- Configs live at `runs/01_research_track/<YYYY-MM-DD>_<slug>/config.yml`.
- Logs go to `logs/` (gitignored). Never write `*.log` inside `src/`.
- Every run must be logged in `runs/experiment_tracker.md`.

## Status
Empty. First contributor should:
1. Read `tasks/01_research_track/README.md`.
2. Drop a plan in `notes/2026-08-14_task01_plan.md`.
3. Append a `claimed` row to `runs/experiment_tracker.md`.
