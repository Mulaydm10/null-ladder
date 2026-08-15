# Agent Context: tools/

Utility and automation scripts. Keep `src/` clean — tooling lives here.

## nb-bundle (global command)

Packs the entire codebase into a self-contained Colab/Kaggle notebook via Base64 encoding.

```bash
# Fresh bundle
nb-bundle <repo_dir> notebooks/<name>.ipynb --platform colab

# After code changes — only updates the FILE_MAP cell, preserves experiment cells
nb-bundle <repo_dir> notebooks/<name>.ipynb --platform colab --update
```

## GPU / Execution notes

Compute target is **not finalized**. For now: run locally, either on the Mac mini (CPU)
or on the HP Omen (NVIDIA GPU / CUDA) reachable over Tailscale SSH. Colab, Kaggle, and a
cluster (e.g. Jureca) remain open as future options if local compute is insufficient —
don't hard-code scripts or docs to assume local-only execution forever.

## Workflow rule

Whenever you complete a task or modify files, append a row to `workflow.md`.
