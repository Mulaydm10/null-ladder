> **LOCKED governing file.** Do not edit in place. See `GOVERNANCE.md`.

# src/common

Shared utilities used across all task implementations.
Anything that more than one `src/0X_*/` would otherwise duplicate belongs here.

## What lives here
- Dataset / dataloader helpers
- Seeding and determinism utilities (`set_seed(n)`)
- Logging and metric helpers
- Model loading wrappers
- Config parsing helpers

## What does NOT live here
- Task-specific algorithms → `src/0X_*/`
- Configs or run artifacts → `runs/`
- Notes or design docs → `notes/`

## Conventions
- Public functions and classes only.
- No I/O on import. No global state.
- One short docstring per public symbol.
