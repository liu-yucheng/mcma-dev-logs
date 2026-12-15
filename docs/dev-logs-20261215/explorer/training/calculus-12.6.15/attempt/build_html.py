"""Build attempt.html from the solution template, figures, and local KaTeX assets.

The script inlines the KaTeX style sheet with every woff2 font encoded as a
data URI, inlines the two KaTeX scripts, embeds the figure as Base64 PNG data,
and writes the final standalone page to attempt.html.
"""

from __future__ import annotations

import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX = ATTEMPT / "katex"

FIGURE_TOKENS = {
    "@@FIGURE1_SRC@@": "part1_figure1",
}


def load_katex_css(katex_dir: Path) -> str:
    """Return the KaTeX style sheet with every woff2 font inlined as a data URI."""
    css = (katex_dir / "katex.min.css").read_text(encoding="utf-8")
    pattern = re.compile(
        r'src:url\(fonts/([^)]+)\.woff2\) format\("woff2"\)'
        r"(?:,url\([^)]*\) format\(\"[^\"]+\"\))*"
    )

    def replace(match: re.Match[str]) -> str:
        """Return one @font-face src value with the woff2 font inlined."""
        name = match.group(1) + ".woff2"
        raw = (katex_dir / "fonts" / name).read_bytes()
        encoded = base64.b64encode(raw).decode("ascii")
        return f'src:url(data:font/woff2;base64,{encoded}) format("woff2")'

    css, count = pattern.subn(replace, css)
    if count != 20:
        raise ValueError(f"expected 20 @font-face rules, replaced {count}")
    if "fonts/" in css:
        raise ValueError("the style sheet still contains a relative font path")
    return css


def figure_data_uri(attempt_dir: Path, stem: str) -> str:
    """Return the data URI of one figure and check it against the Base64 file."""
    png = (attempt_dir / f"{stem}.png").read_bytes()
    text = (attempt_dir / f"{stem}.b64.txt").read_text(encoding="utf-8").strip()
    if text != base64.b64encode(png).decode("ascii"):
        raise ValueError(f"{stem}.b64.txt does not match {stem}.png")
    return "data:image/png;base64," + text


def math_counts(template: str) -> tuple[int, int]:
    """Count display and inline math segments in the template."""
    body = template.split("</head>", 1)[1].split("<script>", 1)[0]
    display = len(re.findall(r"\$\$.+?\$\$", body, flags=re.DOTALL))
    rest = re.sub(r"\$\$.+?\$\$", "", body, flags=re.DOTALL)
    inline = len(re.findall(r"\$(?!\$)[^$]+\$", rest))
    return display, inline


def main() -> None:
    """Assemble attempt.html and report the equation and figure counts."""
    template = (ATTEMPT / "solution_template.html").read_text(encoding="utf-8")
    page = template.replace("@@KATEX_CSS@@", load_katex_css(KATEX))
    page = page.replace("@@KATEX_JS@@", (KATEX / "katex.min.js").read_text(encoding="utf-8"))
    page = page.replace(
        "@@AUTO_RENDER_JS@@", (KATEX / "auto-render.min.js").read_text(encoding="utf-8")
    )
    for token, stem in FIGURE_TOKENS.items():
        page = page.replace(token, figure_data_uri(ATTEMPT, stem))
    if "@@" in page:
        raise ValueError("an unreplaced placeholder remains in the page")
    if any(ord(ch) < 32 and ch not in "\n" for ch in page):
        raise ValueError("the page contains a control character")
    page = page.replace("\r", "")
    out = ROOT / "attempt.html"
    out.write_text(page, encoding="utf-8", newline="\n")
    display, inline = math_counts(template)
    print(f"wrote {out}")
    print(f"display equations: {display}")
    print(f"inline equations: {inline}")
    print(f"figures: {page.count('data:image/png;base64,')}")
    print(f"bytes: {out.stat().st_size}")


if __name__ == "__main__":
    main()
