"""Build attempt.html: the standalone solution page for Exercise 12.6.16.

Assembly is plain string concatenation only. The inlined KaTeX files and
the LaTeX math bodies contain braces, dollar signs, and arbitrary
substrings, so neither str.format/replace nor f-strings touch any payload
segment; every segment is a literal and the only dynamic part (the base64
figure) is inserted by concatenation of unique long prefixes.
"""

import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent            # attempt/
ROOT = HERE.parent                                # calculus-12.6.16/
KATEX = ROOT.parent / ".katex-cache"              # shared, read-only

katex_css = (KATEX / "katex-inline.css").read_text(encoding="utf-8")
katex_js = (KATEX / "katex.min.js").read_text(encoding="utf-8")
auto_js = (KATEX / "auto-render.min.js").read_text(encoding="utf-8")

# ------------------------------------------------------------ figure data
png_bytes = (HERE / "part1_figure1.png").read_bytes()
png_b64 = base64.b64encode(png_bytes).decode("ascii")
(HERE / "part1_figure1.b64.txt").write_text(png_b64, encoding="ascii")

img_tag = (
    '<img src="data:image/png;base64,' + png_b64 + '" '
    'alt="Wireframe of the elliptic paraboloid 4x^2 + 9y^2 + z = 0 with '
    'the traces z = -1 (red ellipse), y = 0 (blue parabola), x = 0 '
    '(teal parabola)" style="width:340px">\n'
)

# ------------------------------------------------------------ page text
head_open = (
    '<!DOCTYPE html>\n<html>\n<head>\n<meta charset="utf-8">\n'
    '<title>Exercise 12.6.16 &mdash; traces and identification</title>\n'
    '<style>\n' + katex_css + '\n'
    'html { background: #ffffff; }\n'
    'body { margin: 0; font-family: Georgia, "Times New Roman", serif; '
    'font-size: 16px; line-height: 1.55; color: #1a1a1a; }\n'
    'main { max-width: 900px; margin: 0 auto; padding: 24px 28px 44px; }\n'
    'h2 { font-size: 21px; line-height: 1.3; margin: 26px 0 10px; }\n'
    'img { display: block; margin: 8px auto 14px auto; }\n'
    '</style>\n</head>\n<body>\n<main>\n'
)

body_before_fig = r'''
<h2>Problem</h2>
<p>Use traces to sketch and identify the surface</p>
<p>$$4x^2 + 9y^2 + z = 0.$$</p>

<h2>Part 1 &mdash; The surface and its traces</h2>

<p><strong>Solving for $z$.</strong> Isolating the linear term gives</p>
<p>$$z = -(4x^2 + 9y^2) = -\frac{x^2}{(1/2)^2} - \frac{y^2}{(1/3)^2}.$$</p>
<p>Because $4x^2 + 9y^2 \ge 0$, every point of the surface satisfies $z \le 0$,
with equality only at $(x, y) = (0, 0)$: the origin is the highest point of the
surface, so the surface opens downward along the negative $z$-axis. In the
standard form</p>
<p>$$\frac{x^2}{(1/2)^2} + \frac{y^2}{(1/3)^2} = -z,$$</p>
<p>the left side has positive denominators $a = \tfrac12$ (in $x$) and
$b = \tfrac13$ (in $y$) and the right side is the single linear term $-z$.
This is the signature of an <em>elliptic paraboloid</em>.</p>
<p>$$\boxed{\begin{aligned}
&\ \frac{x^2}{(1/2)^2} + \frac{y^2}{(1/3)^2} = -z,\\[2pt]
&\ \text{an elliptic paraboloid:}\\
&\ \text{vertex } (0,0,0),\ \text{axis the } z\text{-axis, opening downward.}
\end{aligned}}$$</p>

<p><strong>Traces in the planes $z = k$.</strong> Substituting $z = k$ gives
$4x^2 + 9y^2 = -k$. For $k &lt; 0$ this is the ellipse</p>
<p>$$\frac{x^2}{-k/4} + \frac{y^2}{-k/9} = 1,$$</p>
<p>with semiaxis $\sqrt{-k}/2$ in the $x$ direction and $\sqrt{-k}/3$ in the
$y$ direction. The $x$-semiaxis is always $\tfrac32$ times the $y$-semiaxis,
so every horizontal trace has the same $3{:}2$ elliptical shape. For example,
in the plane $z = -1$ the trace is $4x^2 + 9y^2 = 1$, the ellipse with
semiaxes $\tfrac12$ and $\tfrac13$, meeting the $x$-axis at
$(\pm\tfrac12, 0, -1)$ and the $y$-axis at $(0, \pm\tfrac13, -1)$. As $k$
increases toward $0$ these ellipses shrink to the single point $(0, 0, 0)$,
the vertex of the surface, and for $k &gt; 0$ the plane $z = k$ contains no
point of the surface at all: the surface lies entirely at or below $z = 0$.</p>

<p><strong>Traces in the vertical coordinate planes.</strong> Setting $y = 0$
gives the parabola</p>
<p>$$z = -4x^2 = -\frac{x^2}{(1/2)^2},$$</p>
<p>which opens downward from the vertex and passes through
$(\pm\tfrac12, 0, -1)$. Setting $x = 0$ gives the narrower parabola</p>
<p>$$z = -9y^2 = -\frac{y^2}{(1/3)^2},$$</p>
<p>which opens downward and passes through $(0, \pm\tfrac13, -1)$. The two
parabolas share the vertex $(0, 0, 0)$ and bend in the $-z$ direction, in
agreement with the shrinking elliptical slices. Replacing $x$ by $-x$ or $y$
by $-y$ leaves the equation unchanged, so the surface is symmetric about the
$xz$- and $yz$-planes (and about the $z$-axis itself).</p>

<p>The figure draws the surface as a pale wireframe with the three traces
highlighted: the red ellipse in the plane $z = -1$ (laid along one level of
the mesh), the blue parabola in the plane $y = 0$, and the teal parabola in
the plane $x = 0$. The horizontal slices are ellipses shrinking toward the
origin while the two vertical slices are downward parabolas through that same
origin &mdash; together they sweep out an inverted bowl, the elliptic
paraboloid boxed above.</p>
'''

body_after_fig = r'''
<p>Collecting the trace families:</p>
<p>$$\boxed{\begin{aligned}
z = k &lt; 0:\ &\ \text{ellipse } \tfrac{x^2}{-k/4} + \tfrac{y^2}{-k/9} = 1,\ 
\text{semiaxes } \tfrac{\sqrt{-k}}{2} \text{ and } \tfrac{\sqrt{-k}}{3};\\[2pt]
z = 0:\ &\ \text{the single point } (0,0,0);\qquad
z = k &gt; 0:\ \text{no trace};\\[2pt]
y = 0:\ &\ \text{parabola } z = -4x^2;\qquad
x = 0:\ \text{parabola } z = -9y^2.
\end{aligned}}$$</p>

<p><strong>Checks.</strong> Both boxed results were verified twice.
Symbolically, SymPy confirms the semiaxis formulas $\sqrt{-k}/2$ and
$\sqrt{-k}/3$, that the level set is one point at $k = 0$ and empty for
$k &gt; 0$, that the vertical traces are exactly the two parabolas
$z = -4x^2$ and $z = -9y^2$, and that the quadratic form of the equation has
eigenvalues $4$ and $9$ with its null direction along the $z$-axis and a
nonzero linear term along that same axis &mdash; the algebraic signature of a
paraboloid. Numerically, dense point samples on the surface and on every
drawn trace satisfy $4x^2 + 9y^2 + z = 0$ to machine precision, a root finder
reproduces the ellipse intercepts $\tfrac12$ and $\tfrac13$, and no sampled
point with $z &gt; 0$ lies on the surface.</p>
'''

render_script = (
    '<script>\n' + katex_js + '\n</script>\n'
    '<script>\n' + auto_js + '\n</script>\n'
    '<script>\n'
    'renderMathInElement(document.body, {\n'
    '  delimiters: [\n'
    '    {left: "$$", right: "$$", display: true},\n'
    '    {left: "$", right: "$", display: false}\n'
    '  ],\n'
    '  throwOnError: false\n'
    '});\n'
    '</script>\n'
    '</main>\n</body>\n</html>\n'
)

page = head_open + body_before_fig + img_tag + body_after_fig + render_script

out = ROOT / "attempt.html"
out.write_text(page, encoding="utf-8")

# ------------------------------------------------------------ integrity
assert "</style" not in katex_css, "CSS payload would close its own tag"
assert "</script" not in katex_js and "</script" not in auto_js, \
    "JS payload would close its own tag"
low = page.lower()
assert "<link" not in low, "external stylesheet reference found"
assert "<script src=" not in low, "external script reference found"
assert 'src="./' not in low, "relative resource reference found"
for token in ("http://", "https://"):
    payload_count = (katex_css + katex_js + auto_js).count(token)
    assert page.count(token) == payload_count, \
        token + " appears outside the inlined KaTeX payloads"
assert katex_js in page and auto_js in page and katex_css in page, \
    "a KaTeX payload was mangled during assembly"
bad = [c for c in page if ord(c) < 32 and c not in "\n\t"]
assert not bad, "control characters in page: " + repr(bad[:5])
start = page.index('src="data:image/png;base64,') + len('src="data:image/png;base64,')
end = page.index('"', start)
import base64 as _b64
embedded = _b64.b64decode(page[start:end])
assert embedded == png_bytes, "embedded PNG differs from part1_figure1.png"

print("attempt.html written:", out, len(page), "chars")
print("integrity asserts passed; embedded PNG byte-identical")
