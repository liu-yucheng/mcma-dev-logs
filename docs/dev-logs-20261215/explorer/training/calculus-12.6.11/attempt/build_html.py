"""Build the self-contained solution page from the figure data and local KaTeX files."""

from pathlib import Path
import base64
import re


ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
VENDOR = ATTEMPT / "katex-vendor"


def inline_katex_css() -> str:
    """Replace every KaTeX font URL with an embedded WOFF2 data URI."""
    css = (VENDOR / "katex.min.css").read_text(encoding="utf-8")

    def replace_font_face(match: re.Match[str]) -> str:
        """Inline the WOFF2 font of one at-rule and remove other font formats."""
        block = match.group(0)
        font_match = re.search(r"url\(fonts/([^)]+\.woff2)\)", block)
        if font_match is None:
            return block
        font_path = VENDOR / "fonts" / font_match.group(1)
        encoded = base64.b64encode(font_path.read_bytes()).decode("ascii")
        replacement = (
            'src:url(data:font/woff2;base64,'
            + encoded
            + ') format("woff2")}'
        )
        return re.sub(r"src:[^}]+\}$", replacement, block)

    css = re.sub(r"@font-face\{[^}]*\}", replace_font_face, css)
    assert "url(fonts/" not in css
    assert ".woff)" not in css
    assert ".ttf)" not in css
    return css


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Elliptic Paraboloid: x = y^2 + 4z^2</title>
<style>
%%KATEX_CSS%%

html {
  background: #ffffff;
}
body {
  margin: 0;
  background: #ffffff;
  color: #111111;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h1 {
  margin: 1.1em 0 0.35em;
  font-size: 1.5rem;
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: 0.01em;
}
h1:first-child {
  margin-top: 0;
}
p {
  margin: 0.65em 0;
}
strong {
  font-weight: 700;
}
.katex {
  font-family: "KaTeX_Main", "XITS Math", "STIX Two Math", Cambria, "Times New Roman", serif;
}
.katex-display {
  margin: 0.85em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 1px 0;
}
figure {
  margin: 10px 0 18px;
  text-align: center;
}
.surface-figure {
  display: block;
  width: 360px;
  max-width: 100%;
  height: auto;
  margin: 8px auto 10px auto;
}
figcaption {
  max-width: 640px;
  margin: 0 auto;
  color: #333333;
  font-size: 14px;
  line-height: 1.45;
}
@media (max-width: 600px) {
  main {
    padding: 20px 18px;
  }
  body {
    font-size: 15.5px;
  }
  .surface-figure {
    width: 330px;
  }
}
</style>
</head>
<body>
<main>
<h1>Problem</h1>
<p>Use traces to sketch and identify the surface.</p>
\[
x=y^2+4z^2.
\]

<h1>Solution</h1>
<p>A trace is the intersection of the surface with a plane. To find a trace, set one coordinate equal to a constant in the equation $x=y^2+4z^2$. The traces in the coordinate planes show two parabolic directions. The traces in the planes $x=k$ show the transverse ellipses.</p>

<p><strong>Traces in the coordinate planes.</strong> Setting one coordinate to zero gives three trace families:</p>
\[
\begin{aligned}
z=0 &: \quad x=y^2 &&\text{(a parabola in the $xy$-plane)},\\
y=0 &: \quad x=4z^2 &&\text{(a parabola in the $xz$-plane)},\\
x=k &: \quad y^2+4z^2=k &&\text{(a trace in the plane $x=k$)}.
\end{aligned}
\]
<p>For $k>0$, rewrite the third equation as</p>
\[
\frac{y^2}{k}+\frac{z^2}{k/4}=1.
\]
<p>This is an ellipse with semiaxis $\sqrt{k}$ in the $y$-direction and semiaxis $\sqrt{k}/2$ in the $z$-direction. At $x=4$, the semiaxes are $2$ and $1$. At $x=0$, the trace is the single point $(0,0,0)$. For $x<0$, the trace is empty because $y^2+4z^2\ge 0$. Therefore, the surface lies in the half-space $x\ge 0$.</p>

<p><strong>Traces in parallel planes.</strong> Setting $y=b$ gives $x-b^2=4z^2$. This is a parabola in the plane $y=b$ with vertex $(b^2,b,0)$, and it opens toward increasing $x$. Setting $z=c$ gives $x-4c^2=y^2$. This is a parabola in the plane $z=c$ with vertex $(4c^2,0,c)$, and it also opens toward increasing $x$. Every nonempty trace is a parabola that opens toward increasing $x$ or an ellipse centered on the $x$-axis.</p>

<p><strong>Sketch.</strong> The figure uses these three trace families. The red curve is the trace in $z=0$, $x=y^2$. The blue curve is the trace in $y=0$, $x=4z^2$. The teal curve is the trace in $x=4$, $y^2+4z^2=4$. The red and blue parabolas meet at the origin and open toward increasing $x$. The teal ellipse has semiaxis $2$ along $y$ and semiaxis $1$ along $z$.</p>

<figure>
<img class="surface-figure" src="data:image/png;base64,%%FIGURE_B64%%" alt="Trace sketch of the elliptic paraboloid x = y squared plus 4 z squared. The pale wireframe opens toward positive x. A red parabola and a blue parabola meet at the origin, and a teal ellipse at x = 4 closes the sketch.">
<figcaption>Figure 1. Trace sketch of $x=y^2+4z^2$. Red: the trace in $z=0$. Blue: the trace in $y=0$. Teal: the trace in $x=4$.</figcaption>
</figure>

<p><strong>Identification.</strong> The equation has no linear terms in $y$ or $z$, so its center is at $(0,0,0)$. Rewrite the equation in standard form:</p>
\[
x-0=\frac{(y-0)^2}{1^2}+\frac{(z-0)^2}{(1/2)^2}.
\]
<p>The transverse quadratic form $y^2+4z^2$ has eigenvalues $1$ and $4$. Both eigenvalues are positive, so every level $x=k>0$ is an ellipse. The linear variable $x$ occurs alone with a positive coefficient. These two facts identify the surface as an elliptic paraboloid. Its axis is the $x$-axis. The surface opens in the positive $x$-direction, and its vertex is the origin.</p>

\[
\boxed{
\begin{gathered}
\text{Elliptic paraboloid}\\
\text{vertex }(0,0,0),\quad \text{axis }x,\quad \text{opening toward }+x
\end{gathered}}
\]

</main>
<script>
%%KATEX_JS%%
</script>
<script>
%%AUTO_RENDER_JS%%
</script>
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "\\[", right: "\\]", display: true},
      {left: "$", right: "$", display: false},
      {left: "\\(", right: "\\)", display: false}
    ],
    throwOnError: false
  });
});
</script>
</body>
</html>
"""


def main() -> None:
    """Insert the embedded CSS, scripts, and figure into the final page."""
    figure_b64 = (ATTEMPT / "part1_figure1.b64.txt").read_text(encoding="utf-8").strip()
    katex_css = inline_katex_css()
    katex_js = (VENDOR / "katex.min.js").read_text(encoding="utf-8")
    auto_render_js = (VENDOR / "auto-render.min.js").read_text(encoding="utf-8")

    page = HTML_TEMPLATE
    page = page.replace("%%KATEX_CSS%%", katex_css)
    page = page.replace("%%KATEX_JS%%", katex_js)
    page = page.replace("%%AUTO_RENDER_JS%%", auto_render_js)
    page = page.replace("%%FIGURE_B64%%", figure_b64)
    page = page.replace("\r\n", "\n").replace("\r", "\n")

    output = ROOT / "attempt.html"
    output.write_text(page, encoding="utf-8", newline="\n")
    print("wrote", output)
    print("bytes:", output.stat().st_size)


if __name__ == "__main__":
    main()
