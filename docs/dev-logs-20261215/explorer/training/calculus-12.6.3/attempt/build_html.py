"""Build the standalone solution page with inlined KaTeX and embedded figures.

The script reads the PNG file and its Base64 text file, downloads KaTeX into a
temporary cache when the cache is empty, embeds the KaTeX fonts as data URIs,
and writes attempt.html at the workspace root.
"""

from __future__ import annotations

import base64
import re
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image

KATEX_VERSION = "0.16.9"
KATEX_BASE = f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/"
KATEX_FILES = ("katex.min.css", "katex.min.js", "contrib/auto-render.min.js")
ALLOWED_NAMESPACES = (
    "http://www.w3.org/1998/Math/MathML",
    "http://www.w3.org/2000/svg",
)


def download_text(url: str) -> str:
    """Return the decoded text at one URL. Retry one time on failure."""
    last_error: Exception | None = None
    for _ in range(2):
        try:
            request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8")
        except Exception as error:  # noqa: BLE001 - report the download error after the retry.
            last_error = error
    raise RuntimeError(f"Download failed: {url}") from last_error


def download_bytes(url: str) -> bytes:
    """Return the bytes at one URL. Retry one time on failure."""
    last_error: Exception | None = None
    for _ in range(2):
        try:
            request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(request, timeout=60) as response:
                return response.read()
        except Exception as error:  # noqa: BLE001 - report the download error after the retry.
            last_error = error
    raise RuntimeError(f"Download failed: {url}") from last_error


def ensure_katex(cache: Path) -> tuple[str, str, str]:
    """Return the KaTeX CSS and the two JavaScript files."""
    for relative in KATEX_FILES:
        target = cache / relative
        if not target.exists() or target.stat().st_size == 0:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(download_text(KATEX_BASE + relative), encoding="utf-8", newline="\n")
    return tuple((cache / relative).read_text(encoding="utf-8") for relative in KATEX_FILES)


def inline_katex_css(css: str, cache: Path) -> str:
    """Replace each woff2 font URL with a data URI and drop woff and ttf fallbacks."""
    font_pattern = re.compile(r"fonts/([A-Za-z0-9_-]+\.woff2)")

    def replace_face(match: re.Match[str]) -> str:
        """Return one font-face block with only the woff2 source."""
        block = match.group(0)
        source = re.search(r"src:([^}]+)\}", block)
        if source is None:
            return block
        file_name = font_pattern.search(source.group(1)).group(1)
        font_path = cache / "fonts" / file_name
        if not font_path.exists() or font_path.stat().st_size == 0:
            font_path.parent.mkdir(parents=True, exist_ok=True)
            font_path.write_bytes(download_bytes(KATEX_BASE + "fonts/" + file_name))
        encoded = base64.b64encode(font_path.read_bytes()).decode("ascii")
        data_source = f'src:url(data:font/woff2;base64,{encoded}) format("woff2")'
        return block.replace(source.group(0), data_source + "}")

    faces = re.findall(r"@font-face\{[^}]*\}", css)
    assert len(faces) == 20, f"Expected 20 KaTeX font faces, found {len(faces)}."
    embedded = re.sub(r"@font-face\{[^}]*\}", replace_face, css)
    assert "url(fonts/" not in embedded
    assert embedded.count("data:font/woff2;base64,") == 20
    assert "format(\"woff\")" not in embedded
    assert "format(\"truetype\")" not in embedded
    return embedded


def protect_script_text(text: str) -> str:
    """Prevent an inline script from ending at a literal closing script tag."""
    return text.replace("</script", "<\\/script")


def count_equations(html: str) -> tuple[int, int]:
    """Return the number of display equations and inline equations."""
    display_count = html.count("$$") // 2
    without_display = re.sub(r"\$\$.*?\$\$", "", html, flags=re.DOTALL)
    inline_math = re.findall(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", without_display, flags=re.DOTALL)
    return display_count, len(inline_math)


def check_html(html: str) -> dict[str, int]:
    """Run the standalone-page checks and return the counts."""
    stripped = html
    for namespace in ALLOWED_NAMESPACES:
        stripped = stripped.replace(namespace, "NAMESPACE")
    assert "http://" not in stripped, "An external http URL remains in the page."
    assert "https://" not in stripped, "An external https URL remains in the page."
    assert "<link" not in html.lower(), "A link element remains in the page."
    assert "script src" not in html.lower(), "An external script remains in the page."
    assert 'src="./' not in html, "A relative image source remains in the page."
    assert "\r" not in html and "\f" not in html, "A control character remains in the page."
    assert "renderMathInElement" in html
    assert "katex.min.css" not in html
    assert "\x00" not in html

    display_count, inline_count = count_equations(html)
    figure_count = html.count('<img src="data:image/png;base64,')
    assert figure_count == 1, f"Expected one embedded PNG figure, found {figure_count}."
    assert html.count("data:image/png;base64,") == 1
    return {
        "display_equations": display_count,
        "inline_equations": inline_count,
        "figures": figure_count,
        "html_bytes": len(html.encode("utf-8")),
    }


def main() -> None:
    """Assemble attempt.html from the template, the figure, and the KaTeX files."""
    attempt_dir = Path(__file__).resolve().parent
    workspace = attempt_dir.parent
    cache = workspace / ".tmp" / "katex"

    css, katex_js, auto_render_js = ensure_katex(cache)
    css = inline_katex_css(css, cache)

    for name, script in (("katex.min.js", katex_js), ("auto-render.min.js", auto_render_js)):
        urls = set(re.findall(r"https?://[^\s\"'<>)]+", script))
        assert urls <= set(ALLOWED_NAMESPACES), f"Unexpected URL in {name}: {urls - set(ALLOWED_NAMESPACES)}"

    figure_path = attempt_dir / "part1_figure1.png"
    figure_text_path = attempt_dir / "part1_figure1.b64.txt"
    figure_bytes = figure_path.read_bytes()
    figure_b64 = figure_text_path.read_text(encoding="utf-8").strip()
    assert base64.b64decode(figure_b64) == figure_bytes, "The Base64 text does not match the PNG file."
    with Image.open(figure_path) as image:
        figure_width, figure_height = image.size

    template = (attempt_dir / "template.html").read_text(encoding="utf-8")
    html = (
        template.replace("@@KATEX_CSS@@", css)
        .replace("@@KATEX_JS@@", protect_script_text(katex_js))
        .replace("@@AUTORENDER_JS@@", protect_script_text(auto_render_js))
        .replace("@@FIGURE1_B64@@", figure_b64)
        .replace("@@FIGURE1_WIDTH@@", str(figure_width))
        .replace("@@FIGURE1_HEIGHT@@", str(figure_height))
    )
    html = html.replace("\r\n", "\n").replace("\r", "\n")
    if not html.endswith("\n"):
        html += "\n"

    stats = check_html(html)
    output_path = workspace / "attempt.html"
    output_path.write_text(html, encoding="utf-8", newline="\n")
    print(f"Wrote {output_path} ({stats['html_bytes']} bytes)")
    print(f"Display equations: {stats['display_equations']}")
    print(f"Inline equations: {stats['inline_equations']}")
    print(f"Embedded figures: {stats['figures']}")


if __name__ == "__main__":
    main()
