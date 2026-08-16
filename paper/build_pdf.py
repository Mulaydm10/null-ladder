#!/usr/bin/env python3
"""Render paper/paper.html -> paper/null_ladder.pdf with headless Chromium.

No pandoc/LaTeX on this machine, so we drive the Chromium that ships with the
Playwright MCP install. Its build number moves, so we glob rather than pin.
Run with:  uv run --with playwright python paper/build_pdf.py
"""
import glob, pathlib, sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "paper.html"
OUT = HERE / "null_ladder.pdf"

cands = sorted(glob.glob(str(pathlib.Path.home() /
    "Library/Caches/ms-playwright/chromium-*/chrome-mac-arm64/*.app/Contents/MacOS/*")))
cands = [c for c in cands if "Helper" not in c]
if not cands:
    sys.exit("no chromium found under ~/Library/Caches/ms-playwright")
chrome = cands[-1]

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=chrome)
    pg = b.new_page()
    pg.goto(SRC.as_uri(), wait_until="networkidle")
    pg.pdf(path=str(OUT), format="A4", print_background=True,
           margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
    b.close()
print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB)")
