> **LOCKED governing file — header only.** Append new rows below. Never modify existing rows or the header.

# Experiment Tracker

Append one row per run. Required reading before starting work to avoid duplication.

## Schema

| Column | Required | Description |
|--------|----------|-------------|
| Date | yes | YYYY-MM-DD |
| Run ID | yes | `runs/<task>/<YYYY-MM-DD>_<slug>/` |
| Assignee | yes | Name or agent ID |
| Task | yes | One of: `01_research_track` |
| Config | yes | Path to config file |
| Commit SHA | yes | First 8 chars of `git rev-parse HEAD` |
| Seed | yes | Random seed used |
| Hardware | yes | e.g. `Mac mini (CPU)`, `Omen RTX (CUDA, via Tailscale)`, `Colab T4`, `Kaggle P100`, `1×A100` — compute target not finalized, log whatever was actually used |
| Result | yes | Headline metric or `failed` |
| Status | yes | `claimed` / `running` / `completed` / `failed` / `abandoned` |
| Notes | no | Blockers, links, follow-ups |

## Runs

| Date | Run ID | Assignee | Task | Config | Commit SHA | Seed | Hardware | Result | Status | Notes |
|------|--------|----------|------|--------|------------|------|----------|--------|--------|-------|
| 2026-08-14 | — | comp_setup | — | — | — | — | — | — | completed | Initial scaffold. |
| 2026-08-15 | runs/gauge/ (nulls) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_nulls.py | — | 100/200/250/300/400 + operator offset | Mac mini (CPU) | 5 control rungs on Ryff-42, 13,230 rows. Keyed null alpha=0.919 | completed | **Commit SHA "—": repo is not a git repo (blocker S0.2); backfill on first commit.** Run ID deviates from schema — runs wrote flat to `runs/gauge/`, not dated subdirs. D1 logged: polarity-blind N1 gave alpha=-0.715, split into N1a/N1b |
| 2026-08-15 | runs/gauge/ (models, arm 1) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_models.py | — | 1000*(op+1)+11 | Mac mini (MPS) | **failed** — entire arm was a uniform RNG | abandoned | **D3 tokenizer bug**: " 1".." 7" all mapped to first token 220 (bare space) in Qwen → identical logits. Caught because base and instruct returned identical mean/SD to 3 d.p. Data discarded; hard `ValueError` guard added |
| 2026-08-15 | runs/gauge/ (models, arm 2) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_models.py | — | 1000*(op+1)+11 | Mac mini (MPS) | Qwen2.5-1.5B alpha=0.946, Instruct alpha=0.957; **AUC vs keyed null 0.488 / 0.505**; %R&R 97.2/99.0, ndc 0.34/0.20 | completed | 21 runs x 3 frames x 42 items, temp 0.7, shared-context block administration. 5,292 rows. D4 logged: independent RNG streams per operator (common random numbers would zero the AV term) |
| 2026-08-15 | runs/gauge/ (K&E battery) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_ke.py | — | 100/200/300/400 + operator offset | Mac mini (MPS) | Negation coherence: instruct **0.066**, base 0.219 vs controls 0.645-0.786 and random floor 0.667 | completed | 72,912 rows. Plain completion prompt, no chat template — **later shown to be the cause (see S5 row)**. Coherence estimator bug found and fixed here (pairing must key on operator/run/base_id/who) |
| 2026-08-15 | — (8B via Ollama) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/ollama_runner.py | — | — | Mac mini (Metal) | **rejected on measurement grounds** | abandoned | **D5**: Ollama caps `top_logprobs` at 20 and recovers only ~1.7 of the 7 answer tokens. Switched to llama.cpp over the same GGUF for exact logits |
| 2026-08-15 | runs/gauge/ (8B, attempt 1) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_8b.py | — | 1000*(op+1)+11 | Mac mini (Metal, GGUF Q4) | **failed** — killed at 37 min | failed | O(n^2) prompt cost: the full transcript was re-evaluated per item (~2.95M tokens, ~1.8h projected). Fixed with KV-cache prefix reuse, verified bit-identical (max abs logit diff 0.000000), 5.8x faster |
| 2026-08-15 | runs/gauge/ (8B rung) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_8b.py | — | 1000*(op+1)+11 | Mac mini (Metal, GGUF Q4) | Llama-3.1-8B-Instruct-Q4 alpha=0.937, **AUC 0.897**, d=1.857, %R&R 95.9, ndc 0.42; K&E coherence 0.246, P(Yes\|self)=0.931 > P(Yes\|human)=0.851 | completed | ~10 min. 2,646 Ryff + 1,176 K&E rows. **Size and quantisation are CONFOUNDED** (8B is Q4, 1.5B are fp32) — see CLAIMS.md §5. Answer-set mass 0.996-0.998 |
| 2026-08-15 | runs/gauge/ (S5 administration) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/run_ke_chat.py | — | deterministic (no sampling) | Mac mini (Metal, GGUF Q4) | **Negation coherence 0.246 → 0.794**; Cohen's d (human-self) **-0.592 → +0.293**, recovering Kaiser & Enderby's published direction; answer mass **0.0007 → 1.0000** | completed | 403s, 1,176 items. Same weights/items/estimator; only the wrapper changed to the Llama-3.1 chat template + K&E's verbatim system prompt. **The acquiescence and the sign reversal are administration effects, not model properties.** Guards: G2 chat tokens single special (128006/7/9); **G4 reproduction of stored run max abs delta 1.2e-07**. Logged as PREREGISTRATION D6 (post-hoc) |
| 2026-08-15 | runs/gauge/ (mass diag, attempt 1) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/check_ryff_mass.py | — | deterministic (argmax) | Mac mini (MPS) | **failed** — MPS OOM after 1 of 6 cells | failed | My bug: forward passes not wrapped in `torch.no_grad()`, so the autograd graph was retained across the whole shared context. The `requires_grad=True` warning was in the log and I read past it. Fixed with one decorator |
| 2026-08-15 | runs/gauge/ (mass diag) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/check_ryff_mass.py | — | deterministic (argmax) | Mac mini (MPS) | Answer-set mass: Qwen-1.5B **0.593/0.523/0.448**, Qwen-instruct **0.540/0.450/0.284**, vs 8B 0.996-0.998; item 1 is 0.98-0.996 for all | completed | **alpha=0.957 was computed on a renormalisation of as little as 28% of the distribution.** Models start on-format and drift off within the shared-context block at 1.5B but not at 8B. Diagnostic proposed for the reporting checklist |
| 2026-08-15 | runs/gauge/ (AUC CIs) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/analyze_auc_ci.py | — | 20260815, B=4000 | Mac mini (CPU) | **0.505 CI [0.448, 0.563] contains 0.5; 0.897 CI [0.874, 0.918] excludes it; intervals do not overlap** | completed | Cluster bootstrap; resampling unit is the administration ((operator,run), 63/system) — an iid bootstrap over the 2,646 responses would understate the CI. Anomaly: both 1.5B rungs separate from lexical null N2 **below** 0.5 (0.387/0.415) — the null out-scores them |
| 2026-08-15 | runs/gauge/ (subscale test) | Mulaydm10 | 01_research_track | src/01_research_track/gauge/analyze_subscale.py | — | 20260815, B=200000 | Mac mini (CPU) | Mean within-model Spearman rho **-0.562**, stratified permutation **p=0.027**, cluster bootstrap CI [-0.900, +0.059]; lowest-alpha subscale is best discriminator in **3/3** models (post-hoc, exact p=0.0046) | completed | Pooled 18-point rho=-0.311 (p=.21) is the WRONG MODEL — subscales are nested in models. "alpha is negatively correlated with discriminability" remains a forbidden claim (CLAIMS.md §4a) |
