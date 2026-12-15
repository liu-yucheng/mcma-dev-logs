"""Build the standalone solution page from the template, KaTeX assets, and figure data."""

import base64
from pathlib import Path


def main():
    """Validate the embedded figure data and write attempt.html."""
    template = Path("attempt/solution_template.html").read_text(encoding="utf-8")
    katex_css = Path("attempt/katex.min.css").read_text(encoding="utf-8")
    katex_script = Path("attempt/katex.min.js").read_text(encoding="utf-8")
    auto_render_script = Path("attempt/auto-render.min.js").read_text(encoding="utf-8")
    figure_data = Path("attempt/part1_figure1.b64.txt").read_text(encoding="ascii").strip()
    png_bytes = Path("attempt/part1_figure1.png").read_bytes()

    assert base64.b64decode(figure_data) == png_bytes
    assert "</script" not in katex_script.lower()
    assert "</script" not in auto_render_script.lower()
    assert "url(fonts/" not in katex_css

    html = (
        template.replace("@@KATEX_CSS@@", katex_css)
        .replace("@@FIGURE1_DATA@@", figure_data)
        .replace("@@KATEX_JS@@", katex_script)
        .replace("@@AUTO_RENDER_JS@@", auto_render_script)
    )
    assert "@@" not in html
    Path("attempt.html").write_text(html, encoding="utf-8", newline="\n")
    print("wrote attempt.html")
    print("characters:", len(html))
    print("embedded figure Base64 characters:", len(figure_data))


if __name__ == "__main__":
    main()
