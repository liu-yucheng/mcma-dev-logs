"""Build the standalone solution page attempt.html for the surface xy = 1.

The page inlines KaTeX 0.16.9 (CSS with embedded woff2 fonts, katex.min.js,
auto-render.min.js) from the shared read-only cache and embeds the composite
figure as a base64 data URI, so the file opens with no network access.

The document is assembled by joining pre-built segments; the minified KaTeX
sources are never passed through str.replace, so arbitrary substrings inside
them cannot corrupt the template.
"""

import base64
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KATEX = os.path.join(ROOT, "..", ".katex-cache")
OUT = os.path.join(ROOT, "attempt.html")


def read(path):
    """Return the text content of a UTF-8 file."""
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def main():
    """Assemble attempt.html and run the standalone-HTML integrity checks."""
    css = read(os.path.join(KATEX, "katex-inline.css"))
    katex_js = read(os.path.join(KATEX, "katex.min.js"))
    autorender_js = read(os.path.join(KATEX, "auto-render.min.js"))
    with open(os.path.join(HERE, "part1_figure1.png"), "rb") as handle:
        figure_b64 = base64.b64encode(handle.read()).decode("ascii")

    page_css = """
html { background: #ffffff; }
body {
  font-family: Cambria, "STIX Two Text", Georgia, "Times New Roman", serif;
  font-size: 16px; line-height: 1.55; color: #111111;
  margin: 0; padding: 28px 16px 48px;
}
main { max-width: 900px; margin: 0 auto; }
h1 { font-size: 26px; margin: 6px 0 4px; }
h2 { font-size: 20px; margin: 26px 0 8px; }
h3 { font-size: 17px; margin: 18px 0 6px; }
p { margin: 8px 0; }
img { display: block; margin: 8px auto 14px; }
figure { margin: 14px 0 18px; }
figcaption {
  text-align: center; font-size: 14px; color: #333333;
  margin-top: 2px; line-height: 1.4;
}
.answer {
  border: 1.6px solid #111111; border-radius: 6px;
  padding: 12px 16px; margin: 16px 0;
  background: #f7f7fb;
}
.answer .tag { font-weight: bold; }
.note { font-size: 14.5px; color: #333333; }
ul { margin: 6px 0 10px 22px; padding: 0; }
li { margin: 4px 0; }
"""

    head_open = ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
                 "<meta charset=\"utf-8\">\n"
                 "<meta name=\"viewport\" content=\"width=device-width, "
                 "initial-scale=1\">\n"
                 "<title>12.6 Exercise 7 &mdash; the surface $xy = 1$</title>\n"
                 "<style>\n")
    head_mid = "\n</style>\n</head>\n<body>\n<main>\n"

    body = """
<h1>12.6 Exercise 7 &mdash; Describe and sketch the surface</h1>
<p class="note">Problem statement: describe and sketch the surface $$xy = 1.$$</p>

<h2>Step 1 &mdash; Which variable is missing?</h2>
<p>The equation $xy = 1$ involves $x$ and $y$ but it contains no $z$. In
Section&nbsp;12.6, a surface whose equation is missing one variable is a
cylinder: the equation restricts only two coordinates, so
whenever a point $(x, y, 0)$ lies on the graph, the entire line
$(x, y, z)$ parallel to the missing axis lies on the graph too. Here the
generators are the vertical lines parallel to the <span style="white-space:nowrap">$z$-axis</span> that pass through
the curve $xy = 1$ in the plane $z = 0$.</p>

<h2>Step 2 &mdash; The generating curve</h2>
<p>In the plane $z = 0$ the equation $xy = 1$ defines the hyperbola
$y = \\dfrac{1}{x}$ (with $x \\neq 0$). Its two branches open into the first
and third quadrants. Solving $x^2 + y^2$ under the condition $xy = 1$ shows
that the points closest to the origin are the vertices
$$(\\pm 1,\\ \\pm 1),$$
each at distance $\\sqrt{1^2 + 1^2} = \\sqrt{2}$ from the origin. The
coordinate axes $x = 0$ and $y = 0$ are the asymptotes: as $x \\to 0^{\\pm}$
we get $y = 1/x \\to \\pm\\infty$, and as $x \\to \\pm\\infty$ we get
$y \\to 0$. Panel (b) of the figure shows this generating hyperbola.</p>

<h2>Step 3 &mdash; Extrude along the <span style="white-space:nowrap">$z$-axis</span></h2>
<p>A horizontal plane $z = k$ cuts the surface in the curve
$$\\{(x, y, k) : xy = 1\\},$$
which is the same hyperbola at every height, translated upward or downward.
Sweeping the generating hyperbola parallel to the <span style="white-space:nowrap">$z$-axis</span> therefore produces
two symmetric sheets &mdash; one above each branch of the hyperbola. This is
exactly the construction of a cylinder with a hyperbola
as its generating curve, so the surface is called a <em>hyperbolic
cylinder</em>. Panels (c) and (d) of the figure show the horizontal traces at
three heights and six of the vertical generators.</p>

<h2>Step 4 &mdash; Confirmation by rotation</h2>
<p>Rotating coordinates by $45^\\circ$ with
$u = \\dfrac{x + y}{\\sqrt{2}}$, $v = \\dfrac{x - y}{\\sqrt{2}}$ gives
$uv = \\dfrac{x^2 - y^2}{2}$, so the trace satisfies $u^2 - v^2 = 2$: the
standard form of a hyperbola with $a = b = \\sqrt{2}$ and asymptotes
$u = \\pm v$, which are the original coordinate axes. This confirms the
classification.</p>

<figure>
<img src="data:image/png;base64,FIGURE_B64_PLACEHOLDER" width="820"
     alt="Four-panel figure of the hyperbolic cylinder xy = 1">
<figcaption>Figure&nbsp;1. (a) The filled surface $xy = 1$ with its generating
slice (red) at $z = 0$ and short generator segments (teal). (b) The generating
hyperbola in the plane $z = 0$, with vertices $(\\pm 1, \\pm 1)$ and asymptotes
$x = 0$, $y = 0$. (c) Horizontal traces at $z = -1.2, 0, 1.2$: the same
hyperbola at every height. (d) Six generators: vertical lines parallel to the
<span style="white-space:nowrap">$z$-axis</span> through points of the hyperbola.</figcaption>
</figure>

<h2>Summary of the reasoning</h2>
<ul>
<li>$z$ is missing from $xy = 1$, so the surface is a cylinder with generators
parallel to the <span style="white-space:nowrap">$z$-axis</span>.</li>
<li>The generating curve $xy = 1$ in the plane $z = 0$ is a hyperbola with
vertices $(\\pm 1, \\pm 1)$ and asymptotes $x = 0$, $y = 0$.</li>
<li>Every horizontal trace $z = k$ is that same hyperbola, so the two branches
sweep out two symmetric sheets.</li>
<li>A $45^\\circ$ rotation puts the trace in the standard form
$u^2 - v^2 = 2$.</li>
</ul>

<div class="answer">
<span class="tag">Answer.</span> The surface $xy = 1$ is a
<em>hyperbolic cylinder</em>: the hyperbola $xy = 1$ in the plane $z = 0$
(vertices $(\\pm 1, \\pm 1)$, asymptotes $x = 0$ and $y = 0$) extruded in both
directions parallel to the <span style="white-space:nowrap">$z$-axis</span>, giving two symmetric sheets whose
horizontal traces are copies of the same hyperbola.
</div>

<h2>Verification</h2>
<p class="note">Every claim above was checked twice, once exactly and once
numerically. The script <code>attempt/part1_step1.py</code> (SymPy) verifies
that the relation contains no $z$ and is invariant under $z \\to z \\pm k$;
that the rotated trace satisfies $u^2 - v^2 = 2$; that the vertices $(\\pm 1,
\\pm 1)$ are the minimizers of $x^2 + 1/x^2$ at squared distance $2$; that the
sections $x = c$ are the lines $y = 1/c$ while the planes $x = 0$ and $y = 0$
contain no surface point; and the asymptotic limits of $y = 1/x$. The script
<code>attempt/part1_step2.py</code> (NumPy/SciPy) repeats these checks with
$17816$ sampled surface points (maximum residual $|xy - 1| = 1.1\\times
10^{-16}$), rotated-coordinate residuals below $10^{-14}$, identical sections
at two different heights, generator segments exact at every sampled height,
and a bounded scalar minimization that recovers the vertex $x = 1$ and the
minimum distance $\\sqrt{2}$. The plotted geometry in
<code>attempt/part1_figure1.py</code> satisfies $|xy - 1| \\le 2.3\\times
10^{-16}$ at every drawn point.</p>
</main>
"""

    render_call = """
if (typeof renderMathInElement === "function") {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
}
"""
    segments = [
        head_open, css, page_css, head_mid, body,
        "\n<script>\n", katex_js, "\n</script>\n<script>\n", autorender_js,
        "\n</script>\n<script>\n", render_call, "\n</script>\n</html>\n",
    ]
    html = "".join(segments)
    html = html.replace("FIGURE_B64_PLACEHOLDER", figure_b64)

    # Integrity checks required by the task.
    problems = []
    for marker in ("<link", "<script src=", 'src="./'):
        if marker in html:
            problems.append(f"found forbidden marker {marker!r}")
    for match in re.finditer(r"https?://", html):
        start = html.rfind('"', 0, match.start())
        context = html[max(0, match.start() - 40):match.end() + 40]
        if "xmlns" not in context and "w3.org" not in context:
            problems.append(f"external URL near offset {match.start()}: {context!r}")
    if "katex.min.js" in html and "<script src=" in html:
        problems.append("katex referenced by src")
    if problems:
        for item in problems:
            print(f"[FAIL] {item}")
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(html)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")
    print("[PASS] no <link>, no <script src=, no src=\"./, no external http(s) URLs")


if __name__ == "__main__":
    main()
