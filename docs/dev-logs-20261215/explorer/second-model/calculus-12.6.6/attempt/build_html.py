"""Build the standalone attempt.html for Stewart 12.6, Exercise 6 (surface y = z^2).

Assembly is plain string concatenation only: no successive short-placeholder
str.replace passes, so the minified KaTeX JS and the base64 font blobs can
never corrupt each other. The three KaTeX assets come from the shared
read-only cache and are inlined; the figure PNG is embedded as a data URI.
"""
import base64
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ATT = ROOT / "attempt"
KCACHE = ROOT.parent / ".katex-cache"


def clean(text):
    """Strip carriage returns and form feeds from one asset.

    Replacing unique control characters inside a single asset is safe; the
    forbidden pattern is template-level replaces with short placeholders.
    """
    return text.replace("\r", "").replace("\x0c", "")


css = clean((KCACHE / "katex-inline.css").read_text(encoding="utf-8"))
js_katex = clean((KCACHE / "katex.min.js").read_text(encoding="utf-8"))
js_auto = clean((KCACHE / "auto-render.min.js").read_text(encoding="utf-8"))

png_bytes = (ATT / "part1_figure1.png").read_bytes()
b64_stored = (ATT / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()
b64_fresh = base64.b64encode(png_bytes).decode("ascii")
assert b64_stored == b64_fresh, "b64.txt does not match part1_figure1.png bytes"
img_src = "data:image/png;base64," + b64_fresh

katex_style_block = "<style>\n" + css + "\n</style>\n"

page_style_block = (
    "<style>\n"
    "body {\n"
    "  font-family: Cambria, 'Times New Roman', Georgia, serif;\n"
    "  font-size: 16px;\n"
    "  line-height: 1.55;\n"
    "  color: #1a1a1a;\n"
    "  background: #ffffff;\n"
    "  margin: 0;\n"
    "}\n"
    ".page {\n"
    "  max-width: 900px;\n"
    "  margin: 0 auto;\n"
    "  padding: 24px 28px;\n"
    "}\n"
    "h1 { font-size: 1.45em; margin: 0.2em 0 0.6em 0; }\n"
    "h2 { font-size: 1.15em; margin: 1.4em 0 0.4em 0; border-bottom: 1px solid #ddd;\n"
    "     padding-bottom: 2px; }\n"
    "p { margin: 0.6em 0; }\n"
    "ul { margin: 0.4em 0 0.6em 0; padding-left: 1.5em; }\n"
    "li { margin: 0.3em 0; }\n"
    "img.figure {\n"
    "  display: block;\n"
    "  margin: 8px auto 14px auto;\n"
    "}\n"
    "img.fig-3d { width: 340px; }\n"
    "p.caption {\n"
    "  text-align: center;\n"
    "  font-size: 0.92em;\n"
    "  color: #444444;\n"
    "  margin-top: 0;\n"
    "}\n"
    ".boxed {\n"
    "  border: 1.4px solid #333333;\n"
    "  padding: 10px 14px;\n"
    "  margin: 0.8em 0;\n"
    "}\n"
    "code { font-family: Consolas, 'Courier New', monospace; font-size: 0.9em;\n"
    "       background: #f4f4f4; padding: 1px 4px; }\n"
    "</style>\n"
)

body_pre = """<div class="page">
<h1>Stewart Calculus, Section 12.6 &mdash; Exercise 6</h1>
<p class="statement"><strong>Problem.</strong> Describe and sketch the surface $y = z^{2}$.</p>

<h2>Solution</h2>

<p><strong>Step 1 &mdash; Classify the surface.</strong> The equation $y = z^{2}$ contains no $x$, so it constrains only $y$ and $z$ and leaves $x$ completely free. A surface defined by an equation in $y$ and $z$ alone is a cylinder whose rulings are parallel to the $x$-axis: whenever a point $(x_{0}, y_{0}, z_{0})$ satisfies the equation, the whole line $y = y_{0}$, $z = z_{0}$ with arbitrary $x$ satisfies it too. The generating cross-section is the parabola $y = z^{2}$ in the $yz$-plane (the plane $x = 0$), and a parametric description of the surface is</p>

$$x = s, \\qquad y = t^{2}, \\qquad z = t, \\qquad s, t \\in \\mathbb{R}.$$

<p><strong>Step 2 &mdash; Traces.</strong> Slicing the surface with planes of each family:</p>

<ul>
<li>Plane $z = c$ (horizontal): substituting gives $y = c^{2}$, so the trace is the line $y = c^{2}$, $z = c$ parallel to the $x$-axis. For $c = 0$ this line is the $x$-axis itself, the vertex line of the cylinder.</li>
<li>Plane $x = k$ (parallel to the $yz$-plane): the trace is $y = z^{2}$ in that plane, an exact copy of the generating parabola for every $k$.</li>
<li>Plane $y = c$ with $c &gt; 0$ (parallel to the $xz$-plane): the trace is the pair of lines $z = \\pm\\sqrt{c}$, $y = c$ parallel to the $x$-axis. For $c = 0$ the two lines merge into the single line $z = 0$, and for $c &lt; 0$ there is no trace at all, since $y = z^{2} \\ge 0$: the surface lies entirely in the half-space $y \\ge 0$.</li>
</ul>

<p><strong>Step 3 &mdash; Sketch.</strong> Start from the parabola $y = z^{2}$ in the $yz$-plane (vertex at the origin, opening in the $+y$ direction) and translate it in both directions along the $x$-axis. The result is a curved curtain, a <em>parabolic cylinder</em>, that opens toward $+y$ and extends indefinitely in the $x$ direction. In the figure below the generating parabola is drawn in red in the plane $x = 0$, and four rulings (teal) show how the curtain slides along $x$.</p>
"""

img_tag = (
    '<img class="figure fig-3d" src="' + img_src + '" '
    'alt="Parabolic cylinder y = z squared: translucent curtain with the red '
    'generating parabola in the plane x = 0 and teal rulings parallel to the x-axis">'
)

body_post = """
<p class="caption"><strong>Figure 1.</strong> What the surface $y = z^{2}$ looks like and how it is generated: the red parabola $y = z^{2}$ in the plane $x = 0$ sweeps along rulings (teal) parallel to the $x$-axis, producing the translucent curtain that opens toward $+y$.</p>

<p><strong>Conclusion.</strong></p>
<div class="boxed">The surface $y = z^{2}$ is a <strong>parabolic cylinder</strong> with rulings parallel to the $x$-axis, generated by the parabola $y = z^{2}$ in the $yz$-plane; it lies in the half-space $y \\ge 0$ and opens in the $+y$ direction.</div>

<h2>Verification</h2>
<p>Two independent checks confirm the description. A <strong>SymPy</strong> script (<code>attempt/part1_step1.py</code>) verified symbolically that the parametrization $(s, t^{2}, t)$ satisfies $y - z^{2} = 0$ identically and is invariant under $x$-translations, that its ruling direction $\\partial \\mathbf{r}/\\partial s = (1, 0, 0)$ is constant, that the three trace families above agree with the surface equation, and that the first and second fundamental forms give Gaussian curvature $K = 0$ (the cylinder signature) with nonzero mean curvature, so the surface is a non-planar cylinder. A <strong>numerical</strong> script (<code>attempt/part1_step2.py</code>, NumPy/SciPy, seed 20261215) drew $200{,}000$ random points on the parametrized surface and found $\\max |y - z^{2}| = 0$; a constrained SLSQP minimization of height $y$ over the surface returned a minimum of $9.84 \\times 10^{-17}$ (the vertex line $y = 0$) with a feasible minimizer in all 40 restarts; the distance from the plane $y = -1$ to the surface was $1$; and fixed-$x$ cross-sections at $x = -1, 0, 1$ all matched the parabola $y = z^{2}$ to within $0$.</p>
</div>
"""

render_call = """document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      { left: "$$", right: "$$", display: true },
      { left: "$", right: "$", display: false }
    ],
    throwOnError: false
  });
});"""

body = body_pre + img_tag + "\n" + body_post

html = (
    "<!DOCTYPE html>\n"
    '<html lang="en">\n'
    "<head>\n"
    '<meta charset="utf-8">\n'
    "<title>Stewart Calculus 12.6 Exercise 6: the surface y = z^2</title>\n"
    + katex_style_block
    + page_style_block
    + "</head>\n"
    "<body>\n"
    + body
    + "\n<script>\n"
    + js_katex
    + "\n</script>\n<script>\n"
    + js_auto
    + "\n</script>\n<script>\n"
    + render_call
    + "\n</script>\n</body>\n</html>\n"
)

# ---- hygiene checks on the assembled document -----------------------------
allowed_ns = {
    "http://www.w3.org/1998/Math/MathML",
    "http://www.w3.org/2000/svg",
}
urls = set(re.findall(r"https?://[A-Za-z0-9./#?=&_%+-]*", html))
stray = urls - allowed_ns
assert not stray, "stray external URLs: " + repr(sorted(stray))
assert "<link" not in html, "external stylesheet link found"
assert "<script src=" not in html, "external script found"
assert 'src="./' not in html, "relative src found"
assert "\r" not in html and "\x0c" not in html, "control characters present"
assert js_katex and js_auto and css, "empty KaTeX asset"

out = ROOT / "attempt.html"
out.write_text(html, encoding="utf-8", newline="\n")
print(f"wrote {out} ({out.stat().st_size} bytes); urls={sorted(urls)}")
