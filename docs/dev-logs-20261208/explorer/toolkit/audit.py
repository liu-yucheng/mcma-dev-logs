"""Audit every built page against the mechanical rules."""
import pathlib
import re

for page in sorted(pathlib.Path(".").glob("calculus-*/attempt.html")):
    text = page.read_text(encoding="utf-8")
    issues = []
    if "data:image/png;base64," not in text:
        issues.append("no figure")
    if "katex" not in text:
        issues.append("no katex")
    if "\x0c" in text:
        issues.append("form feed")
    if "{{FIGURE}}" in text:
        issues.append("marker left")
    if re.search(r"<script[^>]+src=", text):
        issues.append("script src")
    if text.count("<p>") < 2:
        issues.append("few paragraphs")
    displays = text.count('class="display"')
    print("%-22s %6d KB  fig=%d  display=%2d  %s" % (
        page.parent.name.replace("calculus-", ""), len(text) // 1024,
        text.count("data:image/png;base64,"), displays,
        ",".join(issues) if issues else "ok"))
