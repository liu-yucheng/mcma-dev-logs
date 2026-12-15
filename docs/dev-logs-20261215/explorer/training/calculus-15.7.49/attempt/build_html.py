"""Build the standalone solution page from the template and local figure data.

The script embeds the figure from its Base64 text file and inlines KaTeX CSS,
KaTeX scripts, and all woff2 font files. The result has no external resource
references.
"""

import base64
import re
from pathlib import Path

ATTEMPT_DIRECTORY = Path(__file__).resolve().parent
PROJECT_DIRECTORY = ATTEMPT_DIRECTORY.parent
KATEX_DIRECTORY = ATTEMPT_DIRECTORY / "katex"


def inline_katex_css() -> str:
    """Return the KaTeX stylesheet with every woff2 font embedded as data."""
    css = (KATEX_DIRECTORY / "katex.min.css").read_text(encoding="utf-8")
    pattern = re.compile(
        r'src:url\(fonts/([^)]+?)\.woff2\) format\("woff2"\),'
        r'url\([^)]*?\) format\("woff"\),url\([^)]*?\) format\("truetype"\)'
    )

    def replace_font(match: re.Match[str]) -> str:
        """Replace one font source list with one embedded woff2 source."""
        font_name = f"{match.group(1)}.woff2"
        font_bytes = (KATEX_DIRECTORY / "fonts" / font_name).read_bytes()
        encoded = base64.b64encode(font_bytes).decode("ascii")
        return f'src:url(data:font/woff2;base64,{encoded}) format("woff2")'

    embedded_css, replacements = pattern.subn(replace_font, css)
    if replacements != 20:
        raise ValueError(f"Expected 20 embedded fonts, found {replacements}.")
    if "url(fonts/" in embedded_css:
        raise ValueError("A local font URL remains in the embedded stylesheet.")
    if "http://" in embedded_css or "https://" in embedded_css:
        raise ValueError("An external URL remains in the embedded stylesheet.")
    return embedded_css


def inline_javascript(filename: str) -> str:
    """Return a local KaTeX script with source map comments removed."""
    script = (KATEX_DIRECTORY / filename).read_text(encoding="utf-8")
    script = re.sub(r"//# sourceMappingURL=.*", "", script)
    if "</script" in script.lower():
        raise ValueError(f"The script {filename} contains a closing script tag.")
    return script


def main():
    """Insert the figure and KaTeX assets into the template, then write the page."""
    png_path = ATTEMPT_DIRECTORY / "part1_figure1.png"
    base64_path = ATTEMPT_DIRECTORY / "part1_figure1.b64.txt"
    template_path = ATTEMPT_DIRECTORY / "solution_template.html"
    output_path = PROJECT_DIRECTORY / "attempt.html"

    png_bytes = png_path.read_bytes()
    encoded_figure = base64_path.read_text(encoding="ascii").strip()
    if base64.b64decode(encoded_figure) != png_bytes:
        raise ValueError("The Base64 text file does not match the PNG figure.")

    page = template_path.read_text(encoding="utf-8")
    katex_css = inline_katex_css()
    katex_javascript = inline_javascript("katex.min.js")
    auto_render_javascript = inline_javascript("auto-render.min.js")

    replacements = {
        "/*__KATEX_CSS__*/": katex_css,
        "data:image/png;base64,__FIGURE1_B64__": f"data:image/png;base64,{encoded_figure}",
        "/*__KATEX_JS__*/": katex_javascript,
        "/*__AUTO_RENDER_JS__*/": auto_render_javascript,
    }
    for marker, value in replacements.items():
        if marker not in page:
            raise ValueError(f"Missing template marker: {marker}")
        page = page.replace(marker, value, 1)

    if "__" in page:
        for token in ("__KATEX_CSS__", "__FIGURE1_B64__", "__KATEX_JS__", "__AUTO_RENDER_JS__"):
            if token in page:
                raise ValueError(f"Unresolved template token: {token}")

    output_path.write_text(page, encoding="utf-8", newline="\n")
    print(f"Wrote {output_path} ({output_path.stat().st_size} bytes).")
    print(f"Embedded figure: {png_bytes.__len__()} PNG bytes from {base64_path.name}.")
    print("Embedded KaTeX fonts: 20 woff2 files.")
    print("No external stylesheet, script, or image URL is present.")


if __name__ == "__main__":
    main()
