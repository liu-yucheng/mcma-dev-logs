"""Build the complete standalone solution page with embedded assets."""

from pathlib import Path


def read_text(path: str) -> str:
    """Read one UTF-8 text file and return its content."""
    return Path(path).read_text(encoding="utf-8")


def main() -> None:
    """Inline KaTeX, the figure data, and the solution into attempt.html."""
    katex_css = read_text("attempt/katex.min.css")
    katex_js = read_text("attempt/katex.min.js")
    auto_render_js = read_text("attempt/auto-render.min.js")
    figure_data = read_text("attempt/part1_figure1.b64.txt").strip()

    for script in (katex_js, auto_render_js):
        assert "</script" not in script.lower()
    assert "url(fonts/" not in katex_css

    template = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exercise 12.6.14: Trace Sketch of an Ellipsoid</title>
<style>
@@KATEX_CSS@@
</style>
<style>
:root {
  --ink: #17202a;
  --muted: #56616d;
  --rule: #dfe3e8;
}
* { box-sizing: border-box; }
html { background: #ffffff; }
body {
  margin: 0;
  color: var(--ink);
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
.problem {
  margin: 0 0 22px;
  padding: 0 0 14px;
  border-bottom: 1px solid var(--rule);
}
.problem p { margin: 0 0 6px; }
.problem .lead {
  font-weight: 700;
  font-variant: small-caps;
  letter-spacing: 0.04em;
}
p { margin: 0 0 13px; }
strong { font-weight: 700; }
.figure { margin: 0; }
.figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: 340px;
  max-width: 100%;
  height: auto;
}
.katex-display { margin: 0.72em 0; }
</style>
</head>
<body>
<main>
<div class="problem">
<p><span class="lead">Problem.</span> Use traces to sketch and identify the surface.</p>
$$25x^2+4y^2+z^2=100.$$
</div>

<p><strong>Solution.</strong> We first put the equation in standard form. Divide both sides by $100$:
$$
\frac{25}{100}x^2+\frac{4}{100}y^2+\frac{1}{100}z^2=1,
\qquad\text{so}\qquad
\frac{x^2}{4}+\frac{y^2}{25}+\frac{z^2}{100}=1.
$$
This shows that the equation is centered at the origin and has positive squared terms. We now use traces to determine the shape.</p>

<p>A trace is the intersection of a surface with a plane. Fix $z=k$. Substitution gives
$$
25x^2+4y^2=100-k^2.
$$
When $|k|&lt;10$, we divide by $100-k^2$ to obtain
$$
\frac{x^2}{(100-k^2)/25}+\frac{y^2}{(100-k^2)/4}=1.
$$
This is an ellipse in the plane $z=k$. Its semiaxes are
$$
\frac{\sqrt{100-k^2}}{5}=2\sqrt{1-\frac{k^2}{100}},
\qquad
\frac{\sqrt{100-k^2}}{2}=5\sqrt{1-\frac{k^2}{100}}.
$$
At $k=\pm 10$, the trace is the single point $(0,0,\pm 10)$. For $|k|&gt;10$, the trace is empty. The same calculation with $x$ or $y$ held constant gives the other two trace families:</p>

$$
\begin{aligned}
z=k:\quad &amp;\frac{x^2}{4\left(1-k^2/100\right)}+\frac{y^2}{25\left(1-k^2/100\right)}=1,
&amp;&amp; |k|&lt;10,\\[2pt]
y=k:\quad &amp;\frac{x^2}{4\left(1-k^2/25\right)}+\frac{z^2}{100\left(1-k^2/25\right)}=1,
&amp;&amp; |k|&lt;5,\\[2pt]
x=k:\quad &amp;\frac{y^2}{25\left(1-k^2/4\right)}+\frac{z^2}{100\left(1-k^2/4\right)}=1,
&amp;&amp; |k|&lt;2.
\end{aligned}
$$

<p>Thus every trace parallel to a coordinate plane is an ellipse, a single point, or empty. At $k=0$, the three coordinate traces are
$$
z=0:\ \frac{x^2}{4}+\frac{y^2}{25}=1,
\qquad
y=0:\ \frac{x^2}{4}+\frac{z^2}{100}=1,
\qquad
x=0:\ \frac{y^2}{25}+\frac{z^2}{100}=1.
$$
They are the red, blue, and teal curves in the following wireframe, respectively. The pale gray mesh passes through the intermediate traces and shows how the ellipses close into one surface.</p>

<div class="figure">
<img src="data:image/png;base64,@@FIGURE_DATA@@" alt="Pale wireframe of an ellipsoid with red, blue, and teal coordinate traces and black coordinate axes through the origin.">
</div>

<p>The traces in the three coordinate planes are closed, centered ellipses. The surface meets the coordinate axes at
$$
(\pm 2,0,0),\qquad (0,\pm 5,0),\qquad (0,0,\pm 10).
$$
Because all three squared terms in
$$
\frac{x^2}{2^2}+\frac{y^2}{5^2}+\frac{z^2}{10^2}=1
$$
have positive coefficients and the constant term is $1$, the surface is an ellipsoid. Its center is the origin, and its semiaxes are $2$, $5$, and $10$ along the $x$, $y$, and $z$ directions. Therefore the ellipsoid is longer in the $z$ direction than in the other two coordinate directions.</p>

$$
\boxed{
\begin{gathered}
\text{The surface is the ellipsoid }\ 
\frac{x^2}{4}+\frac{y^2}{25}+\frac{z^2}{100}=1,\\
\text{centered at }(0,0,0)\text{, with semiaxes }2,\ 5,\ \text{and }10.
\end{gathered}}
$$

</main>
<script>
@@KATEX_JS@@
</script>
<script>
@@AUTO_RENDER_JS@@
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
</body>
</html>
'''

    html = template
    html = html.replace("@@KATEX_CSS@@", katex_css)
    html = html.replace("@@FIGURE_DATA@@", figure_data)
    html = html.replace("@@KATEX_JS@@", katex_js)
    html = html.replace("@@AUTO_RENDER_JS@@", auto_render_js)

    Path("attempt.html").write_text(html, encoding="utf-8", newline="\n")
    print(f"wrote attempt.html ({len(html)} characters)")


if __name__ == "__main__":
    main()
