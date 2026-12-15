"""Build the standalone attempt.html for Exercise 12.6.34.

The script inlines the local KaTeX 0.16.9 assets (katex-inline.css with the
embedded woff2 fonts, katex.min.js, auto-render.min.js) and the figure PNG as
base64. The document is assembled by joining segments, so no placeholder
replacement can corrupt the minified JavaScript or the font blobs.
"""

import base64
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # calculus-12.6.34
WSROOT = os.path.dirname(ROOT)                     # dsh-glm-workspace-20261215-3
CACHE = os.path.join(WSROOT, ".katex-cache")
FIG_PNG = os.path.join(HERE, "part1_figure1.png")
FIG_B64 = os.path.join(HERE, "part1_figure1.b64.txt")
OUT = os.path.join(ROOT, "attempt.html")


def read(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def read_bytes(path):
    with open(path, "rb") as handle:
        return handle.read()


css = read(os.path.join(CACHE, "katex-inline.css"))
katex_js = read(os.path.join(CACHE, "katex.min.js"))
autorender_js = read(os.path.join(CACHE, "auto-render.min.js"))

# Embedding hazards: a closing tag inside an asset would end the container
# element early and corrupt the document.
assert "</script>" not in katex_js and "</script>" not in autorender_js
assert "</style>" not in css

png_bytes = read_bytes(FIG_PNG)
fig_b64 = base64.b64encode(png_bytes).decode("ascii")
with open(FIG_B64, "w", encoding="ascii") as handle:
    handle.write(fig_b64)

shell_css = r"""
body { font-family: Cambria, "STIX Two Text", "Times New Roman", serif;
       font-size: 15.5px; line-height: 1.55; color: #111; margin: 0;
       background: #fff; }
main { max-width: 900px; margin: 0 auto; padding: 24px 28px 44px 28px; }
h2 { font-size: 19px; margin: 26px 0 10px 0; }
p { margin: 8px 0; }
ul { margin: 8px 0 8px 24px; }
li { margin: 5px 0; }
figure { margin: 10px 0 14px 0; text-align: center; }
figure img { display: block; width: 780px; max-width: 100%;
             margin: 8px auto 14px auto; }
figcaption { font-size: 13.5px; color: #333; text-align: left; margin: 0 8px;
             line-height: 1.45; }
.katex { font-size: 1.05em; }
"""

body_html = r"""
<h2>Statement</h2>
<p>Reduce the equation to one of the standard forms, classify the surface, and
sketch it.</p>
$$4y^2 + z^2 - x - 16y - 4z + 20 = 0$$

<h2>Part 1 &mdash; Reduce to a standard form</h2>
<p>Move the linear $x$ term to the right side and group the $y$ and $z$ terms:</p>
$$4y^2 - 16y + z^2 - 4z = x - 20$$
<p>Complete each square; the factor $4$ scales the constant added in the $y$
group:</p>
$$4\,(y^2 - 4y + 4) - 16 \;+\; (z^2 - 4z + 4) - 4 \;=\; x - 20$$
$$4(y-2)^2 + (z-2)^2 - 20 = x - 20$$
<p>The constants $-20$ cancel, and the standard form is</p>
$$\boxed{\;4(y-2)^2 + (z-2)^2 = x\;}$$
<p>Dividing by the squares of the semiaxes gives the equivalent scaled form</p>
$$\boxed{\;\frac{(y-2)^2}{(1/2)^2} \, + \, \frac{(z-2)^2}{1^2} \, = \, \frac{x}{1}\;}$$

<h2>Part 2 &mdash; Classify the surface and describe its traces</h2>
<p>One coordinate, $x$, appears to the first power, and the quadratic part in
$y$ and $z$ is positive definite (eigenvalues $4$ and $1$). A sum of two squares
equals $x$, so the surface exists only for $x \ge 0$ and is an
<strong>elliptic paraboloid</strong>:</p>
$$\boxed{\;\text{elliptic paraboloid with vertex } (0,\,2,\,2),\ \text{axis the
line } y = 2,\ z = 2,\ \text{opening toward } +x\;}$$
<p>The vertex comes from setting both squares to zero: $y = 2$, $z = 2$, and
then $x = 4\cdot 0 + 0 = 0$. The axis is the line $y = 2$, $z = 2$, parallel to
the $x$-axis.</p>
<p><strong>Horizontal traces.</strong> A plane $x = k$ gives
$4(y-2)^2 + (z-2)^2 = k$:</p>
<ul>
<li>$k > 0$: an ellipse centered at $(k,\,2,\,2)$ with semiaxis $\sqrt{k}/2$ in
the $y$ direction and $\sqrt{k}$ in the $z$ direction &mdash; the axis ratio is
always $1:2$, and the ellipses grow like $\sqrt{k}$.</li>
<li>$k = 0$: the single point $(0,\,2,\,2)$, the vertex.</li>
<li>$k < 0$: no points &mdash; a sum of squares cannot be negative.</li>
</ul>
<p><strong>Vertical traces.</strong> A plane $y = c$ gives
$x = (z-2)^2 + 4(c-2)^2$ and a plane $z = c$ gives
$x = 4(y-2)^2 + (c-2)^2$ &mdash; both are parabolas opening toward $+x$.</p>
$$\boxed{\;x = k > 0:\ \text{ellipses};\quad x = 0:\ \text{the vertex};\quad
x = k < 0:\ \text{empty};\quad y = c,\ z = c:\ \text{parabolas toward } +x\;}$$

<h2>Part 3 &mdash; Sketch</h2>
<figure>
<img src="data:image/png;base64,__FIG_B64__" alt="Composite sketch of the
elliptic paraboloid 4(y-2)^2 + (z-2)^2 = x">
<figcaption><strong>Figure 1.</strong> (a) The elliptic paraboloid
$4(y-2)^2 + (z-2)^2 = x$ sketched from the vertex $(0,2,2)$ along its axis
(dashed) toward $+x$. (b) The horizontal trace family in the $yz$-view: at
level $x = k$ the section is the ellipse
$\frac{(y-2)^2}{(\sqrt{k}/2)^2} + \frac{(z-2)^2}{(\sqrt{k})^2} = 1$ centered on
the axis, with the semiaxes $\sqrt{k}/2$ and $\sqrt{k}$ marked on the outer
ellipse. (c) The parallel elliptical slices $x = 1$, $x = 4$, $x = 9$ stacked
along the axis. (d) The vertical sections $z = 2$ (red, $x = 4(y-2)^2$) and
$y = 2$ (blue, $x = (z-2)^2$), with the axis ray and arrow showing the opening
toward $+x$.</figcaption>
</figure>

<h2>Verification</h2>
<ul>
<li><strong>SymPy, exact</strong> (<code>part1_step1.py</code>): expanding the
completed-square form reproduces the original left-hand side identically; the
eigenvalues of the quadratic part are $4$ and $1$ with no mixed terms; the
first-order conditions give the vertex $(0,2,2)$ and the original equation
vanishes there.</li>
<li><strong>SymPy, exact</strong> (<code>part1_step3.py</code>): the three
trace families and their types, the semiaxis ratio $\sqrt{k} : (\sqrt{k}/2) =
2$, the degenerate trace at $x = 0$, the empty trace for $k < 0$ (minimum value
$1$ of the $k = -1$ expression at $(2,2)$), and seven exact surface points
including $(4,3,2)$, $(4,2,4)$, $(8,1,0)$, $(9,2,-1)$.</li>
<li><strong>NumPy, numerical</strong> (<code>part1_step2.py</code>): $100{,}000$
parametrized surface points $x = t^2$, $y = 2 + (t/2)\cos\theta$,
$z = 2 + t\sin\theta$ satisfy the original equation with maximum residual
$1.4\times 10^{-14}$; the measured trace semiaxes at $x = 1, 4, 9$ equal
$\sqrt{k}/2$ and $\sqrt{k}$ with ratio exactly $2$; the half-space $x < 0$
contains no surface points and the plane $x = 0$ touches the surface only at
the vertex.</li>
<li><strong>Figure curves</strong> (<code>part1_figure1.py</code>): every curve
drawn in Figure 1 lies on the surface, with residuals below $10^{-9}$.</li>
</ul>
"""

# Unique long token for the figure payload, replaced in ONE pass on a string
# that contains no other occurrence of the token.
assert body_html.count("__FIG_B64__") == 1
body_html = body_html.replace("__FIG_B64__", fig_b64)

render_js = r"""
var render = function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
};
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", render);
} else {
  render();
}
"""

html = "".join([
    "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"utf-8\">\n",
    "<title>Exercise 12.6.34 &mdash; Elliptic Paraboloid</title>\n",
    "<style>\n", css, "\n", shell_css, "\n</style>\n</head>\n<body>\n<main>\n",
    body_html, "\n</main>\n",
    "<script>\n", katex_js, "\n</script>\n",
    "<script>\n", autorender_js, "\n</script>\n",
    "<script>\n", render_js, "\n</script>\n",
    "</body>\n</html>\n",
])

with open(OUT, "w", encoding="utf-8") as handle:
    handle.write(html)

# ------------------------------------------------------------------ checks
final = read(OUT)
low = final.lower()
assert "<link" not in low, "found a <link> tag"
assert "<script src=" not in low, "found a script src attribute"
assert 'src="./' not in low, "found a relative src attribute"
urls = re.findall(r"https?://[^\s\"'<>)]+", final)
bad = [u for u in urls if not u.startswith("http://www.w3.org/")]
assert not bad, "unexpected external URL: %r" % bad
print("external URLs (all XML namespaces):", sorted(set(urls)))

match = re.search(r"data:image/png;base64,([A-Za-z0-9+/=]+)", final)
assert match, "figure payload missing"
decoded = base64.b64decode(match.group(1))
assert decoded == png_bytes, "embedded PNG does not byte-match the file"
print("embedded PNG byte-matches attempt/part1_figure1.png "
      "(%d bytes)" % len(png_bytes))

count_display = final.count("$$")
print("display-math delimiter pairs: %d; size: %d bytes"
      % (count_display // 2, len(final)))
print("BUILT:", OUT)
