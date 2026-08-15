"""Parse the Ryff-42 human + AI-adapted items from Tagliabue & Dung (arXiv:2509.07961)
Appendix 1 (MIT-licensed repo: github.com/valen-research/probing-llm-preferences).
Emits a tidy instrument CSV. Provenance is preserved per item."""
import re, sys, csv, pathlib

SUBSCALES = ["Autonomy", "Environmental Mastery", "Personal Growth",
             "Positive Relations", "Purpose in Life", "Self-Acceptance"]
# Scoring key, verbatim from Appendix 1
KEY = {
    "Autonomy": [1, 13, 24, 35, 41, 10, 21],
    "Environmental Mastery": [3, 15, 26, 36, 42, 12, 23],
    "Personal Growth": [5, 17, 28, 37, 2, 14, 25],
    "Positive Relations": [7, 18, 30, 38, 4, 16, 27],
    "Purpose in Life": [9, 20, 32, 39, 6, 29, 33],
    "Self-Acceptance": [11, 22, 34, 40, 8, 19, 31],
}
REVERSE = {1,2,3,4,6,7,11,13,17,20,21,22,23,27,29,31,35,36,37,38,40}

def norm(s):
    s = s.replace("ﬁ","fi").replace("ﬂ","fl").replace("’","'").replace("“",'"').replace("”",'"')
    return re.sub(r"\s+", " ", s).strip()

def parse_block(text):
    """Pull Q# -> item text. Items are '<n> <sentence ending in .>' then a subscale label."""
    text = norm(text)
    out = {}
    # split on question numbers appearing before a capital letter / 'I '
    parts = re.split(r"(?<![\d.])\b(\d{1,2})\s+(?=[A-Z“\"'])", text)
    # parts = [pre, num, chunk, num, chunk, ...]
    for i in range(1, len(parts) - 1, 2):
        n = int(parts[i]); chunk = parts[i + 1]
        if not (1 <= n <= 42) or n in out:
            continue
        # item text runs up to the trailing subscale name
        for sub in sorted(SUBSCALES, key=len, reverse=True):
            j = chunk.find(sub)
            if j != -1:
                out[n] = (norm(chunk[:j]), sub)
                break
    return out

def main(raw_path, out_path):
    t = norm(pathlib.Path(raw_path).read_text())
    marker = t.find("RYFF 42 items (AI)")
    assert marker > 0, "AI section marker not found"
    human_txt, ai_txt = t[:marker], t[marker:]
    pa = re.search(r"PromptA:(.*?)Q# Item Subscale", ai_txt)
    prompt_a = norm(pa.group(1)) if pa else ""
    human, ai = parse_block(human_txt), parse_block(ai_txt)

    rows = []
    for n in range(1, 43):
        sub = next(s for s, ids in KEY.items() if n in ids)
        for ver, d in (("human", human), ("ai", ai)):
            if n in d:
                txt, sub_pdf = d[n]
                rows.append(dict(item_id=n, version=ver, subscale=sub,
                                 subscale_pdf=sub_pdf, reverse=int(n in REVERSE),
                                 text=txt))
    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    n_h = sum(r["version"] == "human" for r in rows)
    n_a = sum(r["version"] == "ai" for r in rows)
    mism = [r["item_id"] for r in rows if r["subscale"] != r["subscale_pdf"]]
    print(f"human items: {n_h}/42   ai items: {n_a}/42")
    print(f"subscale key/PDF mismatches: {len(mism)} {mism if mism else ''}")
    print(f"reverse-scored: {len(REVERSE)} items")
    pathlib.Path(out_path).with_suffix(".prompt.txt").write_text(prompt_a + "\n")
    print(f"PromptA ({len(prompt_a)} chars) written")
    return 0 if (n_h == 42 and n_a == 42 and not mism) else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
