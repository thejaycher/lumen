"""Derive the Artifact-ready fragment from index.html.

The Artifact host supplies its own <!doctype>/<html>/<head>/<body> skeleton, so the
published file must be page *content* only. index.html stays the single source of
truth and remains directly openable in a browser.
"""
import re
import pathlib

SRC = pathlib.Path(__file__).parent / "index.html"
OUT = pathlib.Path(__file__).parent / "artifact.html"

# head/document scaffolding the Artifact wrapper provides itself. The favicon link
# goes too: the Artifact host sets its own, and a stray one here would fight it.
DROP = re.compile(r"^\s*(<!doctype|</?html|</?head>|</?body>|<meta\s|<link rel=\"icon\")", re.I)

lines = [ln for ln in SRC.read_text(encoding="utf-8").splitlines() if not DROP.match(ln)]
text = "\n".join(lines).strip() + "\n"

assert "<title>" in text[:8192], "title must land in the first 8KB for the gallery to find it"
assert "<script>" in text and "</script>" in text, "game script missing"
OUT.write_text(text, encoding="utf-8")
print(f"{OUT.name}: {len(text):,} bytes, {text.count(chr(10)) + 1} lines")
