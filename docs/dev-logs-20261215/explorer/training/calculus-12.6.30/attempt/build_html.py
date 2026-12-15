"""Build the standalone solution page from the figure and the inlined KaTeX assets."""

import base64
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX = ROOT / ".tmp" / "katex"
DISPLAY_WIDTH = 840

BODY = r"""
<p class="problem"><span class="problem-label">Problem.</span>
Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>

$$4x^2-y+2z^2=0$$

<h2>(a) Standard form</h2>

<p>Isolate the linear term. Add $y$ to both sides of the equation:</p>

$$4x^2+2z^2=y.$$

<p>For an elliptic paraboloid whose axis is the $y$-axis, the standard form is</p>

$$\frac{y}{c}=\frac{x^2}{a^2}+\frac{z^2}{b^2},
\qquad a>0,\quad b>0,\quad c>0.$$

<p>The two quadratic coefficients are positive, so each coefficient is the reciprocal of a square:</p>

$$4x^2=\frac{x^2}{(1/2)^2}, \qquad 2z^2=\frac{z^2}{(1/\sqrt{2})^2}.$$

<p>Substitution gives the standard form below. The semi-axis parameters are $a=1/2$
in the $x$-direction, $b=1/\sqrt{2}$ in the $z$-direction, and $c=1$ in the $y$-direction.</p>

$$\frac{y}{1}=\frac{x^2}{(1/2)^2}
+\frac{z^2}{(1/\sqrt{2})^2}.$$

$$\boxed{\frac{y}{1}=\frac{x^2}{(1/2)^2}
+\frac{z^2}{(1/\sqrt{2})^2}, \qquad
a=\frac{1}{2},\quad b=\frac{1}{\sqrt{2}},\quad c=1.}$$

<h2>(b) Classification</h2>

<p>The trace in a horizontal plane $y=k$ is</p>

$$4x^2+2z^2=k.$$

<p>The left side is a sum of two nonnegative terms.
Thus a trace with $k<0$ has no real points.
At $k=0$, the only solution is $x=z=0$, which gives the point $(0,0,0)$.
For $k>0$, division by $k$ gives an ellipse:</p>

$$\frac{x^2}{k/4}+\frac{z^2}{k/2}=1, \qquad
\frac{x^2}{\left(\sqrt{k}/2\right)^2}
+\frac{z^2}{\left(\sqrt{k/2}\right)^2}=1.$$

<p>Its semiaxes are $\sqrt{k}/2$ along the $x$-direction and $\sqrt{k/2}$ along the $z$-direction.
Both grow as $k$ grows, and their ratio is</p>

$$\frac{\sqrt{k/2}}{\sqrt{k}/2}=\sqrt{2}>1.$$

<p>Therefore each horizontal cross-section is an ellipse that is longer in the $z$-direction
than in the $x$-direction. The coordinate-plane traces confirm the opening direction.
Setting $z=0$ gives the parabola $y=4x^2$ in the $xy$-plane.
Setting $x=0$ gives the parabola $y=2z^2$ in the $yz$-plane.
Both parabolas open toward positive $y$, and both share the $y$-axis as their axis.</p>

<p>These traces give exactly an elliptic paraboloid. Its unique lowest point is the vertex $(0,0,0)$.
It opens without bound toward positive $y$, and it has no points with $y<0$.</p>

$$\boxed{\text{Elliptic paraboloid; vertex }(0,0,0),\quad
\text{axis }y,\quad \text{opening toward }y>0.}$$

<h2>(c) Sketch</h2>

<p>The composite figure develops the sketch in four panels.
Panel (a) shows a representative part of the surface, which meets the plane $y=0$ only at the vertex.
As $y$ increases, the horizontal elliptical sections grow, and each section is elongated along the $z$-axis.
The drawn portion stops at $y=1.85$; the actual paraboloid continues beyond that rim as $y$ increases.</p>

<img class="plot"
     src="data:image/png;base64,__FIGURE_B64__"
     alt="Four-panel figure for 4 x squared minus y plus 2 z squared equals 0.
          (a) Translucent elliptic paraboloid opening along positive y.
          (b) Horizontal trace ellipses at y = 1, 2, and 4, with colored level lines.
          (c) Section z = 0 is the parabola y = 4 x squared.
          (d) Section x = 0 is the parabola y = 2 z squared."
     width="__FIGURE_WIDTH__" height="__FIGURE_HEIGHT__">

<p class="figure-key"><strong>(a)</strong> The canonical translucent surface, with the $y$-axis as its axis of symmetry and the vertex at $(0,0,0)$.
<strong>(b)</strong> Horizontal traces at $y=1,2,4$, drawn at their true heights.
Each is an ellipse with semiaxes $a=\sqrt{k}/2$ along $x$ and $b=\sqrt{k/2}$ along $z$.
The legend gives both semiaxes for each level, and the trace colors are reused below.
<strong>(c)</strong> The section $z=0$ is the parabola $y=4x^2$.
<strong>(d)</strong> The section $x=0$ is the parabola $y=2z^2$.
Both parabolas open toward increasing $y$, and the colored dots mark where they meet the three trace levels.</p>

$$\boxed{\text{Sketch: an elliptic bowl with vertex }(0,0,0)
\text{, axis }y\text{, opening toward }y>0.}$$
"""


def count_equations(body: str) -> tuple[int, int]:
    """Count display and inline dollar-delimited equations in the body markup."""
    display_count = body.count("$$") // 2
    without_display = re.sub(r"\$\$.*?\$\$", "", body, flags=re.DOTALL)
    inline_dollars = without_display.count("$")
    assert inline_dollars % 2 == 0
    return display_count, inline_dollars // 2


def build_page() -> str:
    """Read all embedded assets and return the complete standalone HTML document."""
    figure_path = ATTEMPT / "part1_figure1.png"
    encoded_path = ATTEMPT / "part1_figure1.b64.txt"
    with Image.open(figure_path) as image:
        figure_size = image.size
    encoded = encoded_path.read_text(encoding="ascii").strip()
    assert encoded == base64.b64encode(figure_path.read_bytes()).decode("ascii")

    katex_css = (KATEX / "katex.min.css").read_text(encoding="utf-8").strip()
    katex_js = (KATEX / "katex.min.js").read_text(encoding="utf-8").strip()
    auto_render_js = (KATEX / "auto-render.min.js").read_text(encoding="utf-8").strip()
    assert "</script" not in katex_js.lower()
    assert "</script" not in auto_render_js.lower()
    assert "fonts/" not in katex_css

    display_width = DISPLAY_WIDTH
    display_height = round(display_width * figure_size[1] / figure_size[0])
    body = (
        BODY.replace("__FIGURE_B64__", encoded)
        .replace("__FIGURE_WIDTH__", str(display_width))
        .replace("__FIGURE_HEIGHT__", str(display_height))
    )
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Solution: Elliptic Paraboloid</title>
<style>
{katex_css}
</style>
<style>
:root {{
  color-scheme: light;
}}
html {{
  background: #ffffff;
}}
body {{
  margin: 0;
  background: #ffffff;
  color: #111111;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}}
main {{
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}}
p {{
  margin: 0 0 1em 0;
}}
h2 {{
  margin: 1.55em 0 0.55em 0;
  font-size: 1.16rem;
  line-height: 1.35;
  font-weight: 700;
}}
.problem {{
  margin-bottom: 0.45em;
}}
.problem-label {{
  font-variant: small-caps;
  font-weight: 700;
  letter-spacing: 0.02em;
}}
.katex {{
  font-size: 1.04em;
  font-family: "STIX Two Text", "XITS Math", Cambria, "Times New Roman", serif;
}}
.katex-display {{
  margin: 0.9em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 1px 0;
}}
.plot {{
  display: block;
  margin: 10px auto 10px auto;
  width: 840px;
  max-width: 100%;
  height: auto;
}}
.figure-key {{
  font-size: 0.95rem;
  line-height: 1.55;
  margin: 0 0 1em 0;
}}
@media (max-width: 560px) {{
  main {{
    padding: 20px 18px;
  }}
  .figure-key {{
    font-size: 0.9rem;
  }}
}}
</style>
</head>
<body>
<main>
{body}
</main>
<script>
{katex_js}
</script>
<script>
{auto_render_js}
</script>
<script>
window.addEventListener("DOMContentLoaded", function () {{
  renderMathInElement(document.body, {{
    delimiters: [
      {{left: "$$", right: "$$", display: true}},
      {{left: "$", right: "$", display: false}}
    ],
    throwOnError: false
  }});
}});
</script>
</body>
</html>
"""
    return page


def verify_page(page: str, figure_size: tuple[int, int]) -> dict[str, object]:
    """Check the standalone constraints and return counts for the build report."""
    lower = page.lower()
    main_match = re.search(r"<main>(.*?)</main>", page, flags=re.DOTALL)
    assert main_match is not None
    main_html = main_match.group(1)
    assert "<link" not in lower
    assert not re.search(r"<script[^>]+src=", lower)
    assert not re.search(r"<img[^>]+src=\"(?!data:)", main_html.lower())
    assert "src=\"./" not in page and "src='./" not in page
    assert "url(fonts/" not in page
    assert "renderMathInElement(document.body" in page
    assert "DOMContentLoaded" in page
    assert page.count("data:image/png;base64,") == 1
    assert main_html.count("<img") == 1
    assert "__FIGURE_" not in page
    image_match = re.search(r"<img[^>]*width=\"(\d+)\" height=\"(\d+)\"", main_html)
    assert image_match is not None
    display_width, display_height = int(image_match.group(1)), int(image_match.group(2))
    assert display_width == DISPLAY_WIDTH
    expected_height = round(display_width * figure_size[1] / figure_size[0])
    assert display_height == expected_height
    assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\r]", page)

    urls = sorted(set(re.findall(r"https?://[^\s\"'<>]+", page)))
    external_urls = [url for url in urls if not url.startswith("http://www.w3.org/")]
    assert not external_urls, external_urls
    display_count, inline_count = count_equations(BODY)
    return {
        "bytes": len(page.encode("utf-8")),
        "figure_size": figure_size,
        "display_size": (display_width, display_height),
        "display_equations": display_count,
        "inline_equations": inline_count,
        "urls": urls,
    }


def main() -> None:
    """Build attempt.html, verify it, and print the evidence report."""
    page = build_page()
    figure_path = ATTEMPT / "part1_figure1.png"
    with Image.open(figure_path) as image:
        figure_size = image.size
    report = verify_page(page, figure_size)
    destination = ROOT / "attempt.html"
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(page)
    print(f"wrote {destination.name}: {report['bytes']} bytes")
    print(f"figure: {report['figure_size'][0]} x {report['figure_size'][1]} px")
    print(
        f"equations: {report['display_equations']} display, "
        f"{report['inline_equations']} inline"
    )
    print("embedded figures: 1")
    print("URLs retained from inlined scripts:", report["urls"])
    print("status: all static HTML checks passed")


if __name__ == "__main__":
    main()
