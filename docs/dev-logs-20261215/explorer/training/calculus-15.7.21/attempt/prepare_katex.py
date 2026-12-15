"""Download KaTeX 0.16.9 and write fully inlined assets for the page build."""

import base64
import re
import urllib.request
from pathlib import Path

BASE = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"


def fetch(relative_path: str) -> bytes:
    """Return the bytes of one KaTeX distribution file."""
    with urllib.request.urlopen(BASE + relative_path, timeout=30) as response:
        return response.read()


def main() -> None:
    """Write the stylesheet with embedded WOFF2 fonts, and both scripts."""
    output = Path("attempt")
    css = fetch("katex.min.css").decode("utf-8")
    font_names = sorted(set(re.findall(r"url\(fonts/([^)]+\.woff2)\)", css)))
    font_data = {}
    for name in font_names:
        font_data[name] = base64.b64encode(fetch("fonts/" + name)).decode("ascii")

    def replace_face(match: re.Match) -> str:
        block = match.group(0)
        name_match = re.search(r"url\(fonts/([^)]+\.woff2)\)", block)
        if not name_match:
            return block
        name = name_match.group(1)
        replacement = (
            "src:url(data:font/woff2;base64,%s) format(\"woff2\")" % font_data[name]
        )
        return re.sub(r"src:[^}]+", replacement, block)

    css = re.sub(r"@font-face\{[^}]*\}", replace_face, css)
    assert "fonts/" not in css
    assert ".woff)" not in css and ".ttf)" not in css
    (output / "katex_inline.css").write_text(css, encoding="utf-8", newline="\n")
    (output / "katex.min.js").write_bytes(fetch("katex.min.js"))
    (output / "auto-render.min.js").write_bytes(fetch("contrib/auto-render.min.js"))
    print("inlined fonts:", len(font_names))
    print("css bytes:", len(css.encode("utf-8")))


if __name__ == "__main__":
    main()
