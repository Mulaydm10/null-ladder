> **LOCKED governing file.** Do not edit in place. See `GOVERNANCE.md`.

# runs/

Experiment artifacts: configs, metrics, and the run record.

## Layout
```
runs/
├── experiment_tracker.md      ← append-only log of every run
└── <task_slug>/
    └── <YYYY-MM-DD>_<slug>/
        ├── config.yml         ← exact config (may be committed)
        ├── metrics.json       ← final metrics (may be committed)
        └── checkpoints/       ← gitignored
```

## Rules
- Every artifact type except `config.yml` and `metrics.json` is gitignored.
- Never edit existing rows in `experiment_tracker.md`. Append only.
- To share a large artifact, link external storage from a note in `notes/`.
