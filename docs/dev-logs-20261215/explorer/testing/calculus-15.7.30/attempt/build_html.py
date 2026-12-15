"""Build one standalone solution page from local fragments and image files."""

import base64
import re
from pathlib import Path


def main() -> None:
    """Inline KaTeX, replace figure tokens, and write the final page."""
    attempt = Path(__file__).resolve().parent
    task = attempt.parent
    body = (attempt / "solution_body.html").read_text(encoding="utf-8")
    pattern = re.compile(r"\{\{FIG:([A-Za-z0-9_]+)\}\}")

    def replace(match: re.Match[str]) -> str:
        """Return one embedded image element for a figure token."""
        name = match.group(1)
        png = attempt / (name + ".png")
        data = base64.b64encode(png.read_bytes()).decode("ascii")
        css_class = "fig-wide" if (attempt / (name + ".wide")).exists() else "fig"
        return f'<img class="{css_class}" src="data:image/png;base64,{data}" alt="{name}">'

    body = pattern.sub(replace, body)
    if "{{FIG:" in body:
        raise RuntimeError("An unresolved figure token remains in the body.")
    css = (attempt / "katex" / "katex.inline.css").read_text(encoding="utf-8")
    katex = (attempt / "katex" / "katex.min.js").read_text(encoding="utf-8")
    auto = (attempt / "katex" / "auto-render.min.js").read_text(encoding="utf-8")
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Calculus Solution</title>
<style>
{css}
</style>
<style>
html {{ background: #ffffff; }}
body {{ margin: 0; background: #ffffff; color: #111111;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px; line-height: 1.55; }}
main {{ max-width: 900px; margin: 0 auto; padding: 24px 28px; }}
h1 {{ font-size: 1.55rem; line-height: 1.25; margin: 0 0 14px 0; font-weight: 700; }}
h2 {{ font-size: 1.22rem; margin: 26px 0 8px 0; }}
p {{ margin: 0 0 10px 0; }}
.display {{ margin: 12px 0 14px 0; overflow-x: auto; }}
figure {{ margin: 8px auto 16px auto; text-align: center; }}
img.fig {{ display: block; max-width: 360px; width: 100%; height: auto; margin: 8px auto 8px auto; }}
img.fig-wide {{ display: block; max-width: 760px; width: 100%; height: auto; margin: 8px auto 8px auto; }}
figcaption {{ font-size: 0.94rem; color: #333333; margin: 0 auto 4px auto; max-width: 760px; }}
.box {{ border: 0; background: transparent; padding: 0; }}
.answer {{ margin: 14px 0 16px 0; padding: 10px 14px; border-left: 3px solid #4650ff;
  background: #f7f7ff; }}
.small {{ font-size: 0.93rem; color: #333333; }}
table.orders {{ border-collapse: collapse; width: 100%; margin: 8px 0 14px 0; }}
table.orders td {{ padding: 7px 8px; border-bottom: 1px solid #e5e5e5; vertical-align: middle; }}
table.orders td.n {{ width: 24px; color: #555555; }}
.maxw {{ overflow-x: auto; }}
</style>
</head>
<body>
<main>
{body}
</main>
<script>
{katex}
</script>
<script>
{auto}
</script>
<script>
window.addEventListener("load", function () {{
  if (window.renderMathInElement) {{
    renderMathInElement(document.body, {{
      delimiters: [
        {{left: "$$", right: "$$", display: true}},
        {{left: "$", right: "$", display: false}}
      ],
      throwOnError: false
    }});
  }}
}});
</script>
</body>
</html>
"""
    target = task / "attempt.html"
    target.write_text(page, encoding="utf-8", newline="\n")
    text = target.read_text(encoding="utf-8")
    bad = re.findall(r"https?://(?!www\.w3\.org/(?:1998/Math/MathML|2000/svg))[^\s\"'<>]+", text)
    if bad:
        raise RuntimeError("External URL found: " + bad[0])
    if "<link" in text or "script src" in text or "src=\"./" in text:
        raise RuntimeError("An external resource reference remains.")
    imgs = re.findall(r"<img [^>]*src=\"data:image/png;base64,([^\"]+)\"", text)
    files = sorted(attempt.glob("part*_figure*.png"))
    if len(imgs) != len(files):
        raise RuntimeError("Embedded image count does not match the PNG count.")
    for encoded, png in zip(imgs, files):
        if encoded != base64.b64encode(png.read_bytes()).decode("ascii"):
            raise RuntimeError("Embedded image bytes do not match " + png.name)
    print("Wrote", target, "with", len(imgs), "embedded figures.")


if __name__ == "__main__":
    main()
