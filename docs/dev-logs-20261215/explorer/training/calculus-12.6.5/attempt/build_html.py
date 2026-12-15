"""Build the standalone attempt.html page from the template and figure data.

The script inlines the KaTeX style sheet, the KaTeX scripts, and the Base64
figure data. It writes no external resource reference into the final page.
"""

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX = ATTEMPT

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Parabolic cylinder z = 1 - y^2</title>
<style>
__KATEX_CSS__
</style>
<style>
html {
  background: #ffffff;
}
body {
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: #171717;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px 36px 28px;
}
h1, h2 {
  font-family: "STIX Two Text", XITS, Cambria, "Times New Roman", Georgia, serif;
  font-weight: 600;
  line-height: 1.25;
}
h2 {
  font-size: 1.2em;
  margin: 1.15em 0 0.45em 0;
}
p {
  margin: 0.55em 0;
}
.katex {
  font-size: 1.03em;
}
.katex-display {
  margin: 0.7em 0;
}
.figure-block {
  margin: 10px 0 14px 0;
  text-align: center;
}
.figure-block img {
  display: block;
  width: 620px;
  max-width: 100%;
  height: auto;
  margin: 8px auto 14px auto;
}
.figure-type {
  font-style: normal;
}
.eq-note {
  color: #333333;
}
.answer {
  margin-top: 0.7em;
}
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>Describe and sketch the surface.</p>
$$ z = 1 - y^2. $$

<h2>Solution</h2>
<p>The variable $x$ does not occur in the equation $z = 1 - y^2$.
For each fixed value $x = c$, the intersection of the surface with the plane $x = c$ is the curve
$$ z = 1 - y^2, \\qquad x = c. $$
In the plane $x = c$, this curve is a parabola in the $y$- and $z$-directions.
It opens in the negative $z$-direction because the coefficient of $y^2$ is $-1$.
Its vertex is at $y = 0$, $z = 1$.
As $c$ varies over all real numbers, these vertices form the line
$$ \\{(x, 0, 1) : x \\in \\mathbb{R}\\}. $$</p>

<p>The equation also has the standard form
$$ y^2 = -(z - 1), \\qquad \\text{that is,} \\qquad \\frac{y^2}{1^2} = -\\frac{z - 1}{1}. $$
The surface has no $x^2$ term, and the variable $x$ is absent.
The quadratic part has rank one, so the surface is a cylinder.
Each trace in a plane parallel to the $yz$-plane is a parabola.
Therefore the surface is a parabolic cylinder.
Its axis is the line $y = 0$, $z = 1$, which is parallel to the $x$-axis.</p>

<p>To confirm the shape, take traces in planes that are perpendicular to the $z$-axis.
For $z = k$, the equation gives
$$ y^2 = 1 - k. $$
If $k &lt; 1$, the trace consists of the two lines
$$ y = \\sqrt{1 - k} \\quad \\text{and} \\quad y = -\\sqrt{1 - k}, \\qquad z = k. $$
These lines are parallel to the $x$-axis.
At the level $k = 0$, the trace is the pair of lines $y = 1$ and $y = -1$.
If $k = 1$, the two lines coincide at $y = 0$.
If $k &gt; 1$, the trace is empty.
A trace in a plane $y = b$ is the line $z = 1 - b^2$, which is also parallel to the $x$-axis.</p>

<p>Thus every point of the surface has the form
$$ (x, b, 1 - b^2), \\qquad x, b \\in \\mathbb{R}. $$
Equivalently, for each fixed $b$, the line
$$ \\{(x, b, 1 - b^2) : x \\in \\mathbb{R}\\} $$
lies on the surface.
The surface is the union of all lines parallel to the $x$-axis that pass through the parabola $z = 1 - y^2$ in the plane $x = 0$.
Let $F(x, y, z) = y^2 + z - 1$.
Then $\\nabla F = (0, 2y, 1)$ is never the zero vector, and it does not depend on $x$.
So the surface is smooth, and the normal direction is the same along each ruling.</p>

<p>Figure 1 shows the surface on the window $-1 \\le x \\le 1$ and $-1.3 \\le y \\le 1.3$.
Panel (a) shows the translucent surface with the wireframe slice at $x = 0$.
Panel (b) shows the cross-section parabola $z = 1 - y^2$ in the $yz$-plane, with vertex $(0, 1)$ and intercepts $(\\pm 1, 0)$.
Panel (c) shows the parallel parabolas at $x = -1$, $x = 0$, and $x = 1$.
Each one is the same parabola translated along the $x$-axis.
Panel (d) shows straight rulings at $y = -1, -\\tfrac{1}{2}, 0, \\tfrac{1}{2}, 1$, all parallel to the $x$-axis.
The plotted height ranges from $z = 1 - 1.3^2 = -0.69$ at the two outer edges to $z = 1$ at the vertex line.
The surface continues without bound in both $x$-directions and downward in the negative $z$-direction.
It crosses the plane $z = 0$ along the two lines $y = 1$ and $y = -1$.</p>

<div class="figure-block">
<img class="figure-type" src="data:image/png;base64,__FIGURE_B64__" alt="Four-panel figure of the parabolic cylinder z = 1 - y^2: translucent surface with an x = 0 wireframe slice, the yz cross-section parabola with vertex (0, 1) and intercepts (1, 0) and (-1, 0), parallel parabolas at x = -1, 0, 1, and straight rulings parallel to the x-axis." width="620" height="582">
</div>

<p>The complete description is as follows.</p>
<p class="answer">$$ \\boxed{\\begin{aligned}
&\\text{The surface } z = 1 - y^2 \\text{ is a parabolic cylinder.}\\\\
&\\text{Its rulings are parallel to the } x\\text{-axis.}\\\\
&\\text{Its axis is the line } y = 0,\\ z = 1,\\ \\text{parallel to the } x\\text{-axis.}\\\\
&\\text{It opens downward in the negative } z\\text{-direction,}\\\\
&\\text{with vertex line } \\{(x, 0, 1) : x \\in \\mathbb{R}\\}.\\\\
&\\text{Its standard form is } y^2 = -(z - 1).
\\end{aligned}} $$
</p>

<script>
__KATEX_JS__
</script>
<script>
__AUTO_RENDER_JS__
</script>
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
</script>
</main>
</body>
</html>
"""


def main():
    """Assemble attempt.html with all assets inlined."""
    css = (KATEX / "katex.inlined.css").read_text(encoding="utf-8")
    katex_js = (KATEX / "katex.min.js").read_text(encoding="utf-8")
    auto_render_js = (KATEX / "auto-render.min.js").read_text(encoding="utf-8")
    figure = (ATTEMPT / "part1_figure1.b64.txt").read_text(encoding="utf-8").strip()
    figure_png = (ATTEMPT / "part1_figure1.png").read_bytes()
    if base64.b64decode(figure) != figure_png:
        raise ValueError("part1_figure1.b64.txt does not match part1_figure1.png")

    html = PAGE
    html = html.replace("__KATEX_CSS__", css)
    html = html.replace("__KATEX_JS__", katex_js)
    html = html.replace("__AUTO_RENDER_JS__", auto_render_js)
    html = html.replace("__FIGURE_B64__", figure)
    (ROOT / "attempt.html").write_text(html, encoding="utf-8", newline="\n")
    print("Wrote attempt.html with", len(html), "characters.")


if __name__ == "__main__":
    main()
