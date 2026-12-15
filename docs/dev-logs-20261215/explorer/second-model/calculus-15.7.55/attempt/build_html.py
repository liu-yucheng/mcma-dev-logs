"""Build the standalone solution page attempt.html at the problem directory root.

The page inlines KaTeX (CSS with the twenty embedded woff2 fonts, katex.min.js,
auto-render.min.js) and the base64-encoded figure PNG, so the file opens offline
with fully rendered mathematics. Assembly uses one single-pass token substitution
(never successive short-string replaces, which the minified KaTeX payload would
corrupt).
"""

import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KATEX = HERE.parent.parent / ".katex-cache"
ROOT = HERE.parent

CSS = (KATEX / "katex-inline.css").read_text(encoding="utf-8")
JS_KATEX = (KATEX / "katex.min.js").read_text(encoding="utf-8")
JS_AUTORENDER = (KATEX / "auto-render.min.js").read_text(encoding="utf-8")
FIG_B64 = base64.b64encode((HERE / "part1_figure1.png").read_bytes()).decode("ascii")

BODY = r"""
<h1>Maximizing a Triple Integral over a Region</h1>
<p class="src">Stewart, <em>Calculus: Early Transcendentals</em>, Section 15.7, Exercise 55.</p>

<h2>Problem</h2>
<p><strong>(a)</strong> Find the region $E$ for which the triple integral
$$\iiint_E \left(1 - x^2 - 2y^2 - 3z^2\right) dV$$
is a maximum.</p>
<p><strong>(b)</strong> Use a computer algebra system to calculate the exact maximum value
of the triple integral in part (a).</p>

<h2>Part (a): the maximizing region</h2>
<p><strong>Sign structure of the integrand.</strong> Let
$f(x,y,z) = 1 - x^2 - 2y^2 - 3z^2$. This quadratic is positive exactly where
$x^2 + 2y^2 + 3z^2 &lt; 1$, zero on the ellipsoid $x^2 + 2y^2 + 3z^2 = 1$, and negative
outside it. The level set $f = 0$ is the ellipsoid centered at the origin with semiaxes
$1$, $1/\sqrt{2}$, and $1/\sqrt{3}$ along the $x$, $y$, and $z$ axes.</p>
<p><strong>Why the positive set is optimal.</strong> For any solid region $R$, write
$\int_R f\,dV$ as the integral over the part $R \cap P$ where $f &gt; 0$ plus the part
$R \setminus P$ where $f \le 0$. The second summand is never positive, so dropping it can
only increase the integral, and including any missing piece of $P$ adds a positive amount.
Hence for every region $R$,
$$\iiint_R f\,dV \;\le\; \iiint_{P} f\,dV, \qquad P = \{(x,y,z) : f(x,y,z) &gt; 0\},$$
with equality exactly for $R = P$ up to a set of measure zero. The maximizing region is
therefore the set where the integrand is positive, its boundary contributing nothing.</p>
<p><strong>Result.</strong> The maximum is attained on the solid ellipsoid
$$\boxed{\,E = \left\{(x,y,z) : x^2 + 2y^2 + 3z^2 \le 1\right\}\,}$$
centered at the origin, with semiaxes $1$ along $x$, $1/\sqrt{2}$ along $y$, and
$1/\sqrt{3}$ along $z$.</p>
<img class="fig" width="640" alt="Two-panel figure: the elliptical projection of E onto the xy-plane, and the ellipsoid E with its z-bounds and projection drops" src="data:image/png;base64,@@FIG_B64@@">
<p class="figcap">Figure 1 &mdash; Left: the projection of $E$ onto the $xy$-plane is the filled
ellipse $x^2 + 2y^2 \le 1$. Right: the solid $E$; the orange arc is the near half of the
equator (the rim of that projection), and dashed drops are parallel to the $z$-axis.</p>
<p><strong>Reading the figure.</strong> Each point $(x, y)$ of the projection admits
$-\frac{1}{\sqrt{3}}\sqrt{1 - x^2 - 2y^2} \;\le\; z \;\le\; +\frac{1}{\sqrt{3}}\sqrt{1 - x^2 - 2y^2}$,
so the integral can be evaluated as
$\int_{-1}^{1}\!\!\int_{-\sqrt{(1-x^2)/2}}^{+\sqrt{(1-x^2)/2}}\!\!\int_{-\sqrt{(1-x^2-2y^2)/3}}^{+\sqrt{(1-x^2-2y^2)/3}} f\;dz\,dy\,dx$.
The vertical extent is largest at the center, where $z$ runs from $-1/\sqrt{3}$ to
$+1/\sqrt{3}$, and shrinks to zero on the elliptical rim.</p>

<h2>Part (b): the exact maximum value</h2>
<p><strong>CAS command.</strong> Stretch $E$ to the unit ball with
$x = u$, $y = v/\sqrt{2}$, $z = w/\sqrt{3}$, whose Jacobian is
$\dfrac{\partial(x,y,z)}{\partial(u,v,w)} = \dfrac{1}{\sqrt{6}}$, then integrate
$1 - \rho^2$ over that ball in spherical coordinates and divide by $\sqrt{6}$:</p>
<pre><code>from sympy import symbols, sin, pi, sqrt, simplify, integrate
rho, phi = symbols("rho phi", positive=True)
I_ball = 4 * pi * integrate((1 - rho**2) * rho**2 * sin(phi), (rho, 0, 1))
# I_ball = 8*pi/15
M = simplify(I_ball / sqrt(6))
# M = 4*sqrt(6)*pi/45</code></pre>
<p><strong>Exact value.</strong> In spherical coordinates
$\int_0^{2\pi}\!\!\int_0^{\pi}\!\!\int_0^1 (1-\rho^2)\,\rho^2 \sin\varphi \,d\rho\,d\varphi\,d\theta
= 4\pi\left(\tfrac{1}{3} - \tfrac{1}{5}\right) = \dfrac{8\pi}{15}$, so
$$\boxed{\,\max_E \iiint_E \left(1 - x^2 - 2y^2 - 3z^2\right) dV
= \frac{8\pi}{15\sqrt{6}} = \frac{4\sqrt{6}\,\pi}{45} \approx 0.684026576086\,}$$</p>
<p><strong>Cross-check by moments.</strong> For an ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$
the second moments are $\iiint x^2\,dV = a^2 V/5$, $\iiint y^2\,dV = b^2 V/5$, and
$\iiint z^2\,dV = c^2 V/5$, where $V = \frac{4\pi}{3}abc$. With $a = 1$, $b = 1/\sqrt{2}$,
$c = 1/\sqrt{3}$:
$$\iiint_E \left(1 - x^2 - 2y^2 - 3z^2\right) dV
= V\left(1 - \frac{a^2 + 2b^2 + 3c^2}{5}\right)
= V\left(1 - \frac{1 + 1 + 1}{5}\right) = \frac{2}{5}V = \frac{8\pi}{15\sqrt{6}},$$
the same value by a second symbolic route.</p>

<h2>Verification</h2>
<p><strong>Symbolic.</strong> <code>part2_step1.py</code> evaluates the integral over $E$
with SymPy along the two independent routes above (stretch to the unit ball; volume and
second moments of the parametrized ellipsoid) and asserts both simplify to
$4\sqrt{6}\,\pi/45$. <code>part1_step1.py</code> verifies the sign structure of $f$ on
$400{,}000$ sample points and maximizes the scaled family
$I(s) = \iiint_{sE} f\,dV = \frac{4\pi}{\sqrt{6}}\left(\frac{s^3}{3} - \frac{s^5}{5}\right)$
over $s &gt; 0$: $I'(s) \propto s^2(1 - s^2)$ has its only positive critical point at
$s = 1$, confirming the region itself.</p>
<p><strong>Numerical.</strong> <code>part2_step2.py</code> computes the integral over $E$
three ways: <code>scipy.integrate.tplquad</code> in the order $z$, then $y$, then $x$ gives
$0.684026576086$ (absolute error $6.8\times10^{-13}$ against the exact value); a masked
midpoint rule on a $420 \times 320 \times 260$ grid gives $0.684026569280$
(deviation $6.8\times10^{-9}$); Monte Carlo integration with $4{,}000{,}000$
common-random-number samples gives $0.683953$ (deviation $7.3\times10^{-5}$).
Monte Carlo over $E$ in <code>part1_step1.py</code> ($3{,}000{,}000$ samples) gives
$0.682094$, within sampling error of $0.684027$, while the same integrand over the unit
ball gives $-0.838182$ against the exact $-4\pi/15 = -0.837758$.</p>
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Stewart 15.7 Exercise 55 &mdash; Maximizing a Triple Integral</title>
<style>
@@KATEX_CSS@@
body { font-family: Georgia, 'Times New Roman', serif; font-size: 15.5px;
       line-height: 1.55; color: #1a1a1a; margin: 0; background: #ffffff; }
main { max-width: 900px; margin: 0 auto; padding: 24px 28px 40px 28px; }
h1 { font-size: 24px; line-height: 1.25; margin: 8px 0 4px 0; }
h2 { font-size: 19px; margin: 26px 0 8px 0; border-bottom: 1px solid #ddd;
     padding-bottom: 4px; }
p { margin: 10px 0; text-align: justify; }
p.src { color: #555; font-size: 14px; margin-top: 0; }
pre { background: #f5f6f8; border: 1px solid #e2e4ea; border-radius: 6px;
      padding: 10px 14px; font-size: 13.5px; line-height: 1.45; overflow-x: auto; }
code { font-family: Consolas, Menlo, 'DejaVu Sans Mono', monospace; font-size: 0.92em; }
p code, li code { background: #f5f6f8; padding: 1px 4px; border-radius: 3px; }
img.fig { display: block; margin: 8px auto 14px auto; height: auto; }
.figcap { text-align: center; font-size: 13px; color: #555; margin: -6px auto 16px auto;
          max-width: 640px; text-align: center; }
.katex-display { margin: 12px 0; }
.katex { font-size: 1.06em; }
</style>
</head>
<body>
<main>
@@BODY@@
</main>
<script>@@KATEX_JS@@</script>
<script>@@KATEX_AUTORENDER@@</script>
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      { left: "$$", right: "$$", display: true },
      { left: "$", right: "$", display: false }
    ],
    throwOnError: false
  });
});
</script>
</body>
</html>
"""

TOKENS = {
    "KATEX_CSS": CSS,
    "KATEX_JS": JS_KATEX,
    "KATEX_AUTORENDER": JS_AUTORENDER,
    "FIG_B64": FIG_B64,
    "BODY": BODY.replace("@@FIG_B64@@", FIG_B64),
}


def main() -> None:
    """Assemble attempt.html in a single substitution pass and sanity-check it."""
    pattern = re.compile(r"@@([A-Z0-9_]+)@@")
    missing = set(pattern.findall(TEMPLATE)) - set(TOKENS)
    assert not missing, f"template tokens without values: {sorted(missing)}"
    html = pattern.sub(lambda m: TOKENS[m.group(1)], TEMPLATE)
    out = ROOT / "attempt.html"
    out.write_text(html, encoding="utf-8")
    # Standalone checks.
    low = out.read_text(encoding="utf-8")
    assert "@@" not in low, "unresolved token left in the output"
    for banned in ("<link", "<script src=", 'src="./', "http://", "https://"):
        hits = [m.start() for m in re.finditer(re.escape(banned), low)]
        if banned in ("http://", "https://"):
            hits = [h for h in hits
                    if "www.w3.org" not in low[h:h + 40]]
        assert not hits, f"standalone violation {banned!r} at {hits[:3]}"
    print(f"[ok] wrote {out} ({out.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
