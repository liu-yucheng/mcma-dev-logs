"""Build the standalone attempt.html for problem 15.7.29.

Reads the pre-downloaded KaTeX 0.16.9 assets (CSS with embedded woff2 fonts,
katex.min.js, auto-render.min.js) from the shared read-only cache and the
base64 figure files under attempt/, and assembles ONE self-contained HTML
file. Assembly is single-pass: the template carries unique long placeholder
tokens and each token is swapped by a split/join (never a chain of short
str.replace calls, which the minified KaTeX JS would corrupt).
"""

import base64
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.path.dirname(os.path.dirname(HERE)), ".katex-cache")

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stewart 15.7 Exercise 29 - Six Iterated Integrals over a Paraboloid</title>
<style>
%%KATEX_CSS%%
:root { color-scheme: light; }
html { background: #f3f2ee; }
body {
  margin: 0; padding: 0;
  font-family: Georgia, "Times New Roman", serif;
  color: #22262e; font-size: 16.5px; line-height: 1.65;
}
main { max-width: 880px; margin: 0 auto; padding: 28px 30px 64px; }
h1 { font-size: 25px; line-height: 1.25; margin: 8px 0 2px; color: #161a22; }
h2 { font-size: 19.5px; margin: 40px 0 10px; color: #161a22;
     border-bottom: 2px solid #d8d4ca; padding-bottom: 5px; }
h3 { font-size: 17px; margin: 26px 0 8px; color: #242a35; }
p { margin: 9px 0; }
.subtitle { color: #5c6068; font-size: 15px; margin: 2px 0 22px; }
.problem {
  background: #fbfaf6; border: 1.5px solid #d8d4ca; border-radius: 8px;
  padding: 14px 20px; margin: 18px 0 8px;
}
.problem .label { font-size: 12.5px; letter-spacing: 1.6px; text-transform: uppercase;
                  color: #8a7a55; font-weight: bold; }
ul { margin: 8px 0 12px 26px; padding: 0; }
li { margin: 5px 0; }
.result {
  background: #f2f7ee; border: 1.6px solid #7a9b6a; border-radius: 8px;
  padding: 10px 16px; margin: 14px 0 6px; overflow-x: auto;
}
.result .tag {
  display: inline-block; font-size: 11.5px; letter-spacing: 1.4px;
  text-transform: uppercase; color: #476b3b; font-weight: bold;
  margin-bottom: 2px; font-family: Georgia, serif;
}
.checks {
  font-size: 13.5px; color: #555b64; background: #f7f6f1;
  border-left: 3px solid #b9b2a0; padding: 7px 12px; margin: 8px 0 4px;
  border-radius: 0 6px 6px 0;
}
.checks code, .mono { font-family: Consolas, "Courier New", monospace; font-size: 12.8px; }
figure { margin: 22px 0; text-align: center; }
figure img { max-width: 100%; height: auto; border: 1px solid #dddbd4;
             border-radius: 6px; background: #fff; }
figcaption { font-size: 13.5px; color: #5c6068; margin-top: 8px;
             max-width: 640px; margin-left: auto; margin-right: auto; text-align: center; }
table { border-collapse: collapse; margin: 14px auto; font-size: 15px; }
th, td { border: 1px solid #c9c4b8; padding: 6px 14px; text-align: center; }
th { background: #efece3; font-weight: bold; }
.order-table td:first-child { text-align: left; }
footer { margin-top: 48px; font-size: 13px; color: #7c7f86;
         border-top: 1px solid #d8d4ca; padding-top: 12px; }
.katex-display { margin: 0.6em 0; }
</style>
<script>%%KATEX_JS%%</script>
<script>%%AUTORENDER_JS%%</script>
<script>
document.addEventListener("DOMContentLoaded", function() {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
</script>
</head>
<body>
<main>

<h1>Triple Integrals over a Paraboloid Solid</h1>
<div class="subtitle">Stewart, <i>Calculus: Early Transcendentals</i> &mdash; &sect;15.7 Triple Integrals, Exercise 29</div>

<div class="problem">
  <div class="label">Problem</div>
  <p>Express the integral $\iiint_E f(x,y,z)\,dV$ as an iterated integral in
  six different ways, where $E$ is the solid bounded by the given surfaces:
  $$y = 4 - x^2 - 4z^2, \qquad y = 0.$$</p>
</div>

<h2>1&nbsp;&middot;&nbsp;The solid and its projections</h2>

<p>$E$ is the region under the elliptic paraboloid $y = 4 - x^2 - 4z^2$ and
above the plane $y = 0$. Setting $y = 0$ in the paraboloid equation gives the
footprint $x^2 + 4z^2 = 4$: an ellipse in the $xz$-plane with semi-axis
$2$ along $x$ and semi-axis $1$ along $z$. The paraboloid closes to a point at
the vertex $(0, 4, 0)$. A plane $y = c$ (with $0 \le c \le 4$) cuts the solid
in the ellipse $x^2 + 4z^2 \le 4 - c$, whose semi-axes are $\sqrt{4-c}$ and
$\tfrac12\sqrt{4-c}$, so the cross-section area at height $y$ is
$A(y) = \pi\sqrt{4-y} \cdot \tfrac12\sqrt{4-y} = \tfrac{\pi}{2}(4-y)$.</p>

<figure>
<img alt="The solid E with projection rays, and its three coordinate-plane projections"
     src="data:image/png;base64,%%FIGURE1_B64%%">
<figcaption><b>Figure 1.</b> Top: the solid $E$ between $y=0$ and the
paraboloid $y = 4 - x^2 - 4z^2$; the dashed segments show vertical projection
rays dropping points of $E$ onto the $xz$-plane. Bottom: the three
coordinate-plane projections used to set up the six orders &mdash;
$D_1 = \{x^2 + 4z^2 \le 4\}$ in the $xz$-plane,
$D_2 = \{0 \le y \le 4 - x^2\}$ in the $xy$-plane, and
$D_3 = \{0 \le y \le 4 - 4z^2\}$ in the $yz$-plane.</figcaption>
</figure>

<p>$E$ is simple in every coordinate, so each of the six variable orders is
available. The key is to know which plane region the outer two variables
project onto, and to solve the bounding surface for the inner variable:</p>

<ul>
  <li><b>$z$ inner</b> &mdash; project onto $D_2$ in the $xy$-plane; solving
  $y \le 4 - x^2 - 4z^2$ for $z$ gives
  $-\tfrac12\sqrt{4 - x^2 - y} \le z \le \tfrac12\sqrt{4 - x^2 - y}$
  (Parts 1, 2).</li>
  <li><b>$y$ inner</b> &mdash; project onto $D_1$ in the $xz$-plane; for
  $(x,z) \in D_1$ the solid runs from the plane up to the paraboloid,
  $0 \le y \le 4 - x^2 - 4z^2$ (Parts 3, 4).</li>
  <li><b>$x$ inner</b> &mdash; project onto $D_3$ in the $yz$-plane; solving
  $y \le 4 - x^2 - 4z^2$ for $x$ gives
  $-\sqrt{4 - y - 4z^2} \le x \le \sqrt{4 - y - 4z^2}$ (Parts 5, 6).</li>
</ul>

<h2>2&nbsp;&middot;&nbsp;The six iterated integrals</h2>

<h3>Part 1 &mdash; $dz\,dy\,dx$ (project onto $D_2$, slice by $x$ first)</h3>
<p>Fix $x \in [-2, 2]$, the $x$-range of $D_2$. Over that slice the projection
is bounded below by $y = 0$ and above by the parabola $y = 4 - x^2$, so
$0 \le y \le 4 - x^2$. Through the point $(x, y)$ the solid extends in $z$
exactly where $y \le 4 - x^2 - 4z^2$, that is,
$|z| \le \tfrac12\sqrt{4 - x^2 - y}$.</p>
<div class="result"><span class="tag">Answer, Part 1</span>
$$\int_{-2}^{2}\int_{0}^{4-x^{2}}\int_{-\frac{1}{2}\sqrt{4-x^{2}-y}}^{\frac{1}{2}\sqrt{4-x^{2}-y}} f(x,y,z)\,dz\,dy\,dx$$
</div>
<div class="checks">Verified: symbolic $f \equiv 1$ (SymPy) $\to 4\pi$ exactly;
nested adaptive quadrature (SciPy) $\to 12.566370614$; the nested inequalities
select exactly the points of $E$.</div>

<h3>Part 2 &mdash; $dz\,dx\,dy$ (project onto $D_2$, slice by $y$ first)</h3>
<p>Fix $y \in [0, 4]$. The slice of $D_2$ at height $y$ is where
$y \le 4 - x^2$, that is, $-\sqrt{4 - y} \le x \le \sqrt{4 - y}$; the $z$
bounds are the same as in Part 1.</p>
<div class="result"><span class="tag">Answer, Part 2</span>
$$\int_{0}^{4}\int_{-\sqrt{4-y}}^{\sqrt{4-y}}\int_{-\frac{1}{2}\sqrt{4-x^{2}-y}}^{\frac{1}{2}\sqrt{4-x^{2}-y}} f(x,y,z)\,dz\,dx\,dy$$
</div>
<div class="checks">Verified: symbolic $f \equiv 1 \to 4\pi$ exactly; numerical
$12.566370614$; membership equivalent to Part 1's description.</div>

<h3>Part 3 &mdash; $dy\,dz\,dx$ (project onto $D_1$, slice by $x$ first)</h3>
<p>Fix $x \in [-2, 2]$. The slice of the footprint ellipse
$x^2 + 4z^2 \le 4$ at that $x$ is $-\tfrac12\sqrt{4 - x^2} \le z \le
\tfrac12\sqrt{4 - x^2}$. For each $(x, z)$ in the footprint, $y$ runs from the
plane $y = 0$ up to the paraboloid $y = 4 - x^2 - 4z^2$.</p>
<div class="result"><span class="tag">Answer, Part 3</span>
$$\int_{-2}^{2}\int_{-\frac{1}{2}\sqrt{4-x^{2}}}^{\frac{1}{2}\sqrt{4-x^{2}}}\int_{0}^{4-x^{2}-4z^{2}} f(x,y,z)\,dy\,dz\,dx$$
</div>
<div class="checks">Verified: symbolic $f \equiv 1 \to 4\pi$ exactly; numerical
$12.566370614$; the $z$-limits here coincide with Part 1's on the shared
boundary (checked symbolically).</div>

<h3>Part 4 &mdash; $dy\,dx\,dz$ (project onto $D_1$, slice by $z$ first)</h3>
<p>Fix $z \in [-1, 1]$, the $z$-range of $D_1$. The slice of the ellipse at
that $z$ is $x^2 \le 4 - 4z^2$, i.e. $-2\sqrt{1 - z^2} \le x \le
2\sqrt{1 - z^2}$; the $y$ bounds are as in Part 3.</p>
<div class="result"><span class="tag">Answer, Part 4</span>
$$\int_{-1}^{1}\int_{-2\sqrt{1-z^{2}}}^{2\sqrt{1-z^{2}}}\int_{0}^{4-x^{2}-4z^{2}} f(x,y,z)\,dy\,dx\,dz$$
</div>
<div class="checks">Verified: symbolic $f \equiv 1 \to 4\pi$ exactly; numerical
$12.566370614$; the $x$-limits coincide with Part 3's at $y = 0$ and with
Part 6's inner limits.</div>

<h3>Part 5 &mdash; $dx\,dz\,dy$ (project onto $D_3$, slice by $y$ first)</h3>
<p>Fix $y \in [0, 4]$. The slice of $D_3 = \{0 \le y \le 4 - 4z^2\}$ at height
$y$ is where $4 - 4z^2 \ge y$, i.e. $-\tfrac12\sqrt{4 - y} \le z \le
\tfrac12\sqrt{4 - y}$. Solving the paraboloid for $x$ gives
$x^2 \le 4 - y - 4z^2$.</p>
<div class="result"><span class="tag">Answer, Part 5</span>
$$\int_{0}^{4}\int_{-\frac{1}{2}\sqrt{4-y}}^{\frac{1}{2}\sqrt{4-y}}\int_{-\sqrt{4-y-4z^{2}}}^{\sqrt{4-y-4z^{2}}} f(x,y,z)\,dx\,dz\,dy$$
</div>
<div class="checks">Verified: symbolic $f \equiv 1 \to 4\pi$ exactly; numerical
$12.566370614$; the $z$-limits coincide with Part 6's middle limits on the
shared boundary.</div>

<h3>Part 6 &mdash; $dx\,dy\,dz$ (project onto $D_3$, slice by $z$ first)</h3>
<p>Fix $z \in [-1, 1]$. The parabolic arch of $D_3$ gives
$0 \le y \le 4 - 4z^2$; for each $(y, z)$ the solid spans
$-\sqrt{4 - y - 4z^2} \le x \le \sqrt{4 - y - 4z^2}$.</p>
<div class="result"><span class="tag">Answer, Part 6</span>
$$\int_{-1}^{1}\int_{0}^{4-4z^{2}}\int_{-\sqrt{4-y-4z^{2}}}^{\sqrt{4-y-4z^{2}}} f(x,y,z)\,dx\,dy\,dz$$
</div>
<div class="checks">Verified: symbolic $f \equiv 1 \to 4\pi$ exactly; numerical
$12.566370614$; the $x$-limits coincide with Part 5's inner limits.</div>

<h2>3&nbsp;&middot;&nbsp;Cross-checks that all six orders agree</h2>

<h3>3.1&nbsp;Slice method (exact)</h3>
<p>The cross-section at height $y$ is the ellipse $x^2 + 4z^2 \le 4 - y$ with
semi-axes $a = \sqrt{4-y}$ and $b = \tfrac12\sqrt{4-y}$, so $A(y) = \pi a b =
\tfrac{\pi}{2}(4-y)$, and</p>
$$V \;=\; \int_{0}^{4} \frac{\pi}{2}\,(4 - y)\,dy
\;=\; \frac{\pi}{2}\Bigl[\,4y - \tfrac{1}{2}y^{2}\Bigr]_{0}^{4} \;=\; 4\pi.$$
<p>SymPy confirms $A(y) = \tfrac{\pi}{2}(4-y)$ exactly at
$y \in \{0, \tfrac12, 1, \tfrac74, \tfrac{15}4\}$, and
$\texttt{dblquad}$ reproduces $V$ to $4 \times 10^{-9}$.</p>

<h3>3.2&nbsp;All six orders, evaluated with $f \equiv 1$</h3>
<table class="order-table">
<tr><th>Order</th><th>SymPy (exact)</th><th>SciPy nested quadrature</th></tr>
<tr><td>$dz\,dy\,dx$ (Part 1)</td><td>$4\pi$</td><td>12.5663706142</td></tr>
<tr><td>$dz\,dx\,dy$ (Part 2)</td><td>$4\pi$</td><td>12.5663706144</td></tr>
<tr><td>$dy\,dz\,dx$ (Part 3)</td><td>$4\pi$</td><td>12.5663706142</td></tr>
<tr><td>$dy\,dx\,dz$ (Part 4)</td><td>$4\pi$</td><td>12.5663706142</td></tr>
<tr><td>$dx\,dz\,dy$ (Part 5)</td><td>$4\pi$</td><td>12.5663706144</td></tr>
<tr><td>$dx\,dy\,dz$ (Part 6)</td><td>$4\pi$</td><td>12.5663706142</td></tr>
</table>
<p>against $4\pi = 12.566370614359\ldots$ (largest estimated quadrature
error $1.8 \times 10^{-7}$). A $600{,}000$-draw Monte Carlo estimate over the box
$[-2.6, 2.6] \times [-0.5, 4.5] \times [-1.4, 1.4]$ gives
$V = 12.5794 \pm 0.0202$, consistent with $4\pi$.</p>

<h3>3.3&nbsp;The six bound sets describe the same region</h3>
<p>$40{,}000$ uniform samples of the bounding box were classified by direct
test ($y \ge 0$ and $y \le 4 - x^2 - 4z^2$) and by each of the six nested
inequality descriptions: the fraction inside is $0.170075$ and all six orders
agree with the direct test on <b>every</b> sample (zero mismatches). Eight
boundary and interior probes &mdash; the vertex $(0, 4, 0)$, the rim ends
$(\pm 2, 0, 0)$ and $(0, 0, \pm 1)$, and three interior points &mdash; lie in
$E$ under every order.</p>

<h3>3.4&nbsp;Moment cross-checks (exact)</h3>
<table>
<tr><th>Integral</th><th>Slice computation</th><th>Exact value</th></tr>
<tr><td>$\iiint_E x\,dV$</td><td>odd in $x$, $E$ symmetric under $x \to -x$</td><td>$0$</td></tr>
<tr><td>$\iiint_E z\,dV$</td><td>odd in $z$, $E$ symmetric under $z \to -z$</td><td>$0$</td></tr>
<tr><td>$\iiint_E x^2\,dV$</td><td>$\int_0^4 \tfrac{\pi}{8}(4-y)^2\,dy$</td><td>$\tfrac{8\pi}{3}$</td></tr>
<tr><td>$\iiint_E z^2\,dV$</td><td>$\int_0^4 \tfrac{\pi}{32}(4-y)^2\,dy$</td><td>$\tfrac{2\pi}{3}$</td></tr>
<tr><td>$\iiint_E y\,dV$</td><td>$\int_0^4 y\,\tfrac{\pi}{2}(4-y)\,dy$</td><td>$\tfrac{16\pi}{3}$</td></tr>
</table>
<p>Here $\iint_{x^2+4z^2 \le 4-y} x^2\,dA = \tfrac{\pi}{4}a^3 b =
\tfrac{\pi}{8}(4-y)^2$ and $\iint z^2\,dA = \tfrac{\pi}{4}a b^3 =
\tfrac{\pi}{32}(4-y)^2$ for an ellipse with semi-axes $a, b$. SymPy evaluates
each moment through at least two of the six orders and obtains the same exact
values (for instance $\iiint x^2\,dV = \tfrac{8\pi}{3}$ through both
$dz\,dy\,dx$ and $dx\,dy\,dz$).</p>

<h2>4&nbsp;&middot;&nbsp;Verification scripts</h2>
<ul>
  <li><span class="mono">attempt/part1_step1.py</span> &mdash; SymPy exact
  evaluation: slice volume; $f \equiv 1$ through all six orders; the five
  moment integrals through two orders each.</li>
  <li><span class="mono">attempt/part1_step2.py</span> &mdash; SciPy nested
  adaptive quadrature through all six orders; membership equivalence of the
  six bound sets on $40{,}000$ samples; boundary probes; Monte Carlo volume
  and moments.</li>
  <li><span class="mono">attempt/part1_step3.py</span> &mdash; boundary and
  slice identities: algebraic identity of the rim equation, parametric rim
  residual, vertex maximum, exact slice areas, shared-limit coincidences
  between orders.</li>
  <li><span class="mono">attempt/part1_figure1.py</span> &mdash; builds Figure
  1 from equations that are checked before plotting (surface, rim, and ray
  residuals below $10^{-10}$), using the shared module
  <span class="mono">attempt/plot_style.py</span>.</li>
</ul>

<footer>
Solution page for Stewart &sect;15.7 Exercise 29 &middot; six iterated
integrals over $E = \{0 \le y \le 4 - x^2 - 4z^2\}$ &middot; every result
verified symbolically (SymPy) and numerically (SciPy quadrature, Monte Carlo,
membership tests).
</footer>

</main>
</body>
</html>
"""


def read_b64(name):
    """Read a base64 figure file produced next to this script."""
    path = os.path.join(HERE, name)
    with open(path, "r", encoding="ascii") as handle:
        return handle.read().strip()


def main():
    """Assemble attempt.html from the template, cache files, and figure."""
    with open(os.path.join(CACHE, "katex.min.js"), "r", encoding="utf-8") as h:
        katex_js = h.read().strip()
    with open(os.path.join(CACHE, "auto-render.min.js"), "r",
              encoding="utf-8") as h:
        autorender_js = h.read().strip()
    with open(os.path.join(CACHE, "katex-inline.css"), "r",
              encoding="utf-8") as h:
        katex_css = h.read().strip()
    figure1 = read_b64("part1_figure1.png.b64.txt")

    swaps = [
        ("%%KATEX_JS%%", katex_js),
        ("%%AUTORENDER_JS%%", autorender_js),
        ("%%FIGURE1_B64%%", figure1),
        ("%%KATEX_CSS%%", katex_css),
    ]
    html = TEMPLATE
    for token, value in swaps:
        assert html.count(token) == 1, (token, html.count(token))
        html = value.join(html.split(token))

    # Standalone-HTML contract checks.
    assert "<link" not in html.lower(), "external link found"
    assert "<script src=" not in html.lower(), "external script found"
    assert 'src="./' not in html, "relative src found"
    for match in re.finditer(r"https?://[^\s\"'<>]*", html):
        text = match.group(0)
        assert "w3.org" in text or "mathjax.org" in text, "external url: %s" % text

    out = os.path.join(os.path.dirname(HERE), "attempt.html")
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(html)
    print("wrote %s (%d bytes)" % (out, len(html.encode("utf-8"))))
    print("css inlined:", "@font-face" in html,
          "| js inlined:", "renderMathInElement" in html)


if __name__ == "__main__":
    main()
