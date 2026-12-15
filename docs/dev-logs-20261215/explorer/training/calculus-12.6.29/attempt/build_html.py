"""Build the standalone solution page attempt.html.

The script inserts the inlined KaTeX stylesheet, the KaTeX scripts, and the
Base64 figure into the HTML template. It checks that the Base64 text matches
the PNG file before it writes the page.
"""

from pathlib import Path
import base64

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"


def read_text(name: str) -> str:
    """Read one UTF-8 text file from the attempt directory."""
    return (ATTEMPT / name).read_text(encoding="utf-8")


def main() -> None:
    """Insert the inlined resources into the template and write attempt.html."""
    figure_png = (ATTEMPT / "part1_figure1.png").read_bytes()
    figure_base64 = read_text("part1_figure1.b64.txt").strip()
    if base64.b64decode(figure_base64) != figure_png:
        raise ValueError("part1_figure1.b64.txt does not match part1_figure1.png")

    replacements = {
        "{{KATEX_CSS}}": read_text("katex.min.css"),
        "{{KATEX_JS}}": read_text("katex.min.js"),
        "{{AUTORENDER_JS}}": read_text("auto-render.min.js"),
        "{{FIGURE1_SRC}}": "data:image/png;base64," + figure_base64,
    }

    page = read_text("template.html")
    for marker, value in replacements.items():
        if marker not in page:
            raise ValueError("missing template marker: %s" % marker)
        page = page.replace(marker, value)

    output = ROOT / "attempt.html"
    output.write_text(page, encoding="utf-8", newline="\n")
    print("wrote %s (%d bytes)" % (output, output.stat().st_size))


if __name__ == "__main__":
    main()
