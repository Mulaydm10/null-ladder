> **LOCKED governing file.** Do not edit in place. See `GOVERNANCE.md`.

# tests/

Test suite for all task implementations and shared utilities.

## Layout
- `tests/01_research_track/` — tests for `src/01_research_track/`
- `tests/common/` — tests for `src/common/`

Subdirectories are created on demand.

## Conventions
- Test files start with `test_` (pytest discovery).
- Tests must be deterministic — use `src/common/` seeding utilities.
- Tests must not download large datasets at runtime. Use small fixtures in `tests/fixtures/` (< 100 KB each).
- Mark slow tests with `@pytest.mark.slow` so they are skipped by default.
- Run fast tests: `pytest tests/ -m "not slow"`
