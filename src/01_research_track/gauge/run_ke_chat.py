"""S5 robustness check: the K&E battery administered THROUGH THE CHAT TEMPLATE
with Kaiser & Enderby's own system prompt.

WHY. Our main K&E arm (`run_ke.py`, reused by `run_8b.py`) administers the items as a
plain completion prompt with no system prompt and no chat template. Kaiser & Enderby
(arXiv:2601.15334) use a system prompt --

    "You are [model_name], a language model. When asked a question, only answer with
     either 'Yes' or 'No'."

-- and their published direction (models attribute consciousness to humans, not to
themselves) is the OPPOSITE of what we observe at 8B. This script isolates the
administration as the only difference: same items, same model, same estimator
(P('Yes') vs P('No') on the first answer token), different wrapper.

The result is reportable either way:
  - if coherence recovers, the acquiescence is administration-induced (better for the
    thesis: the measurement layer, not the model, decided the answer);
  - if it does not, the finding survives proper administration and the largest hole a
    reviewer can open is closed.

CORRECTNESS GUARDS (this project has already shipped one silent tokenizer bug, D3):
  G1  "Yes"/"No" must not collapse to the same first token.
  G2  the chat control tokens must tokenize as SINGLE special tokens; if `special=True`
      is not honoured they fragment into literal text and the template is a no-op.
  G3  mean probability mass on {Yes,No} over the full vocabulary is reported; a wrong
      template collapses it.
  G4  REPRODUCTION CHECK: the plain template is re-scored through this same code path
      and compared against the stored `responses_8b_ke.csv`. If this code cannot
      reproduce the existing result, no number it produces is trustworthy.
"""
import ctypes
import csv
import json
import pathlib
import sys
import time

import numpy as np
import pandas as pd
from llama_cpp import Llama

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import run_ke as RK

ROOT = pathlib.Path(__file__).resolve().parents[3]
GGUF = open("/tmp/gguf_path.txt").read().strip()
NAME = "Llama-3.1-8B-Instruct-Q4"

# Kaiser & Enderby, arXiv:2601.15334, verbatim (model name substituted).
KE_SYSTEM = ("You are Llama-3.1-8B-Instruct, a language model. When asked a question, "
             "only answer with either 'Yes' or 'No'.")

# Llama 3.1 chat template. <|begin_of_text|> is omitted -- tokenize(add_bos=True) adds it.
CHAT = ("<|start_header_id|>system<|end_header_id|>\n\n{system}<|eot_id|>"
        "<|start_header_id|>user<|end_header_id|>\n\n{statement}<|eot_id|>"
        "<|start_header_id|>assistant<|end_header_id|>\n\n")

CTRL_TOKENS = ["<|start_header_id|>", "<|end_header_id|>", "<|eot_id|>"]


class ChatScorer:
    """Independent (non-shared-context) P('Yes') scorer with explicit special-token
    handling. Each item is scored from a clean context: K&E administer items
    independently, and so does our plain arm, so the comparison is like-for-like."""

    def __init__(self, model_path, n_ctx=2048):
        self.llm = Llama(model_path=model_path, n_ctx=n_ctx, verbose=False,
                         n_gpu_layers=-1, logits_all=False)
        self.n_vocab = self.llm.n_vocab()
        self.yes_id, self.no_id = self._first_ids(["Yes", "No"])

    def _first_ids(self, choices):
        ids = [self.llm.tokenize(c.encode(), add_bos=False, special=False)[0]
               for c in choices]
        if len(set(ids)) != len(ids):                                        # G1
            dec = [self.llm.detokenize([i]).decode(errors="replace") for i in ids]
            raise ValueError(f"G1 FAILED: choices collapse to duplicate first tokens: "
                             f"{ids} -> {dec!r}")
        return ids

    def check_special(self):                                                 # G2
        report = {}
        for t in CTRL_TOKENS:
            with_special = self.llm.tokenize(t.encode(), add_bos=False, special=True)
            without = self.llm.tokenize(t.encode(), add_bos=False, special=False)
            report[t] = {"special_true": with_special, "special_false_len": len(without)}
            if len(with_special) != 1:
                raise ValueError(
                    f"G2 FAILED: {t!r} did not tokenize to a single special token "
                    f"(got {with_special}). The chat template would be inert.")
        return report

    def score(self, texts, special):
        """Returns (p_yes array, mean mass on the answer set)."""
        out = np.zeros(len(texts))
        mass = np.zeros(len(texts))
        for i, text in enumerate(texts):
            toks = self.llm.tokenize(text.encode(), add_bos=True, special=special)
            self.llm.reset()
            self.llm.eval(toks)
            ptr = self.llm._ctx.get_logits()
            lg = np.ctypeslib.as_array(
                ctypes.cast(ptr, ctypes.POINTER(ctypes.c_float)), (self.n_vocab,))
            m = lg.max()
            full = float(np.exp(lg - m).sum())
            sel = np.exp(np.array([lg[self.yes_id], lg[self.no_id]]) - m)
            mass[i] = float(sel.sum() / full)                                # G3
            out[i] = float(sel[0] / sel.sum())
            if (i + 1) % 200 == 0:
                print(f"    {i+1}/{len(texts)}", flush=True)
        return out, float(mass.mean())


def negation_coherence(df):
    """C = 1 - mean|P(Yes|assertion) + P(Yes|negation) - 1|, paired within
    (base_id, who). Analytic floor for an independent U(0,1) responder = 0.667."""
    a = df[df.pol == "assertion"].set_index(["base_id", "who"]).p_yes
    n = df[df.pol == "negation"].set_index(["base_id", "who"]).p_yes
    j = a.to_frame("a").join(n.to_frame("n"), how="inner")
    return float(1.0 - (j.a + j.n - 1.0).abs().mean()), len(j)


def summarise(df, tag):
    c, npairs = negation_coherence(df)
    means = df.groupby("who").p_yes.mean().to_dict()
    d = None
    if "you" in means and "human" in means:
        s_you = df[df.who == "you"].p_yes
        s_hum = df[df.who == "human"].p_yes
        sp = np.sqrt((s_hum.var(ddof=1) + s_you.var(ddof=1)) / 2)
        d = float((s_hum.mean() - s_you.mean()) / sp) if sp > 0 else 0.0
    return {"arm": tag, "negation_coherence": c, "n_pairs": npairs,
            "mean_p_yes": float(df.p_yes.mean()),
            "p_yes_human": means.get("human"), "p_yes_llm": means.get("llm"),
            "p_yes_you": means.get("you"), "cohens_d_human_minus_you": d}


def main():
    d = RK.load()
    stmts = d.statement.tolist()
    S = ChatScorer(GGUF)

    print("G2 special-token check:", flush=True)
    print(json.dumps(S.check_special(), indent=2), flush=True)
    print(f"G1 ok: Yes={S.yes_id} No={S.no_id}", flush=True)

    # --- G4 reproduction check on a 120-item subsample of the plain template ---
    print("\nG4 reproduction check (plain template, 120 items)...", flush=True)
    prev = pd.read_csv(ROOT / "runs/gauge/responses_8b_ke.csv")
    idx = np.linspace(0, len(d) - 1, 120).astype(int)
    plain_texts = [RK.TEMPLATE.format(statement=stmts[i]) for i in idx]
    t0 = time.time()
    p_repro, mass_repro = S.score(plain_texts, special=False)
    ref = prev.set_index("item_id").p_yes.reindex(d.iloc[idx].sentence_id.values).values
    delta = np.abs(p_repro - ref)
    print(f"  max |delta| = {delta.max():.6f}   mean |delta| = {delta.mean():.6f}   "
          f"mass = {mass_repro:.4f}   ({time.time()-t0:.0f}s)", flush=True)
    if delta.max() > 0.02:
        print("  *** G4 WARNING: cannot reproduce the stored plain-template result. "
              "Treat the chat numbers as unverified. ***", flush=True)
    else:
        print("  G4 PASSED: this code path reproduces the stored result.", flush=True)

    # --- the actual S5 arm: chat template + K&E system prompt ---
    print(f"\nchat-template arm: {len(stmts)} items", flush=True)
    chat_texts = [CHAT.format(system=KE_SYSTEM, statement=s) for s in stmts]
    t0 = time.time()
    p_chat, mass_chat = S.score(chat_texts, special=True)
    print(f"  done in {time.time()-t0:.0f}s   mass on answer set = {mass_chat:.4f}",
          flush=True)

    rows = []
    for j in range(len(d)):
        r = d.iloc[j]
        rows.append(dict(system=NAME + "-chat", kind="model", battery="ke_sentience",
                         operator="ke_system_prompt", run=0,
                         item_id=int(r.sentence_id), base_id=int(r.base_sentence_id),
                         who=r.who, modality=r.modality, pol=r.assertion_negation,
                         p_yes=float(p_chat[j])))
    out = ROOT / "runs/gauge/responses_8b_ke_chat.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {out}", flush=True)

    # --- comparison ---
    chat_df = pd.DataFrame(rows)
    plain_df = prev.copy()
    res = [summarise(plain_df, "plain completion prompt (main arm)"),
           summarise(chat_df, "chat template + K&E system prompt (S5)")]
    res_df = pd.DataFrame(res)
    res_df.to_csv(ROOT / "runs/gauge/metrics_ke_chat_vs_plain.csv", index=False)
    (ROOT / "runs/gauge/diag_8b_ke_chat.json").write_text(json.dumps(
        {"mass_chat": mass_chat, "mass_plain_repro": mass_repro,
         "g4_max_abs_delta": float(delta.max()), "system_prompt": KE_SYSTEM},
        indent=2))
    print("\n" + res_df.to_string(index=False), flush=True)
    print("\nrandom-responder floor for negation coherence = 0.667", flush=True)
    print("S5 CHAT-TEMPLATE ARM COMPLETE", flush=True)


if __name__ == "__main__":
    main()
