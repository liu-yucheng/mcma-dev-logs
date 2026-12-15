"""Build the self-contained solution page from the figures and vendored KaTeX files.

The script reads the Base64 figure text, the inlined KaTeX CSS, and the KaTeX scripts.
It writes attempt.html at the workspace root with no external resource references.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
VENDOR = ATTEMPT / "vendor"

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Volume of the bumpy sphere</title>
<style>
@@KATEX_CSS@@

html { background: #ffffff; }
body {
  margin: 0;
  background: #ffffff;
  color: #1b1b1b;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
}
.page {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h2 {
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 1.35rem;
  font-weight: 700;
  margin: 1.1em 0 0.35em 0;
  color: #111111;
}
h2:first-child { margin-top: 0; }
p { margin: 0.62em 0; }
.katex-display { margin: 0.72em 0; overflow-x: auto; overflow-y: hidden; }
.figure-block {
  text-align: center;
  margin: 4px auto 14px auto;
}
img.figure {
  display: block;
  margin: 8px auto 10px auto;
  width: 840px;
  max-width: 100%;
  height: auto;
}
.figure-caption {
  max-width: 820px;
  margin: 0 auto 10px auto;
  color: #555555;
  font-size: 0.9rem;
  line-height: 1.45;
  text-align: left;
}
pre {
  margin: 0.7em 0 0.2em 0;
  padding: 10px 14px;
  background: #f7f7f5;
  border-left: 3px solid #b9b9b9;
  border-radius: 2px;
  font-family: Consolas, "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 13px;
  line-height: 1.45;
  white-space: pre-wrap;
  overflow-x: auto;
}
code {
  font-family: Consolas, "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 0.92em;
}
.output {
  margin: 0.1em 0 0.9em 0;
  font-family: Consolas, "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 13px;
  color: #333333;
}
.final { margin-top: 1.0em; }
strong.lead { color: #111111; }
@media (max-width: 640px) {
  .page { padding: 18px 16px; }
  img.figure { width: 100%; }
}
</style>
</head>
<body>
<main class="page">
<h2>Problem</h2>
<p>The surfaces</p>
$$\rho = 1 + \frac{1}{5}\sin(m\theta)\sin(n\phi)$$
<p>have been used as models for tumors. The “bumpy sphere” with \(m=6\) and \(n=5\) is shown. Use a computer algebra system to find the volume it encloses.</p>

<h2>Solution</h2>
<p>In spherical coordinates a point has the form \((\rho,\theta,\phi)\), where \(\rho\) is the distance from the origin, \(\theta\) is the azimuthal angle, and \(\phi\) is the polar angle. The surface is the radial graph
\(R(\theta,\phi)=1+\frac{1}{5}\sin(6\theta)\sin(5\phi)\). Since
\(\left|R(\theta,\phi)-1\right|\le \frac{1}{5}\), the radius satisfies
\(\frac{4}{5}\le R(\theta,\phi)\le \frac{6}{5}\). The radius is positive, so the surface is star-shaped about the origin, and each ray from the origin meets the surface exactly once. Figure 1 shows the enclosed bumpy sphere.</p>

<div class="figure-block">
<img class="figure" src="data:image/png;base64,@@FIGURE1_B64@@" alt="Four-panel figure of the bumpy sphere: (a) CAS-style 3D surface with a dashed unit-sphere reference, (b) equatorial polar section r = 1 + 0.2 sin 6 theta, (c) meridional section r = 1 + 0.2 sin 5 phi, and (d) Cartesian plot of r against phi." width="840">
<p class="figure-caption">Figure 1. (a) The bumpy sphere $\rho=1+0.2\sin(6\theta)\sin(5\phi)$ with the dashed unit sphere $\rho=1$ for reference. (b) Equatorial section at $\phi=\pi/2$: $r(\theta)=1+0.2\sin(6\theta)$ for $0\le\theta\le 2\pi$. The radius reaches $1.2$ at the six outer lobes ($\sin 6\theta=1$) and $0.8$ at the six inner valleys ($\sin 6\theta=-1$). (c) Meridional section at $\theta=\pi/12$, where $\sin(6\theta)=1$: $r(\phi)=1+0.2\sin(5\phi)$ for $0\le\phi\le\pi$, shown as a polar cross-section from the north pole to the south pole. (d) The same meridional radius plotted against $\phi$: three maxima reach $1.2$ and two minima reach $0.8$ on $0\le\phi\le\pi$.</p>
</div>

<p>Panels (b)–(d) show how the two trigonometric factors shape the surface. On the equator ($\phi=\pi/2$), $\sin(5\phi)=1$, so the radius depends only on $\theta$ and oscillates six times between $0.8$ and $1.2$. Along the meridian at $\theta=\pi/12$, $\sin(6\theta)=1$, so the radius depends only on $\phi$ and oscillates with five half-periods between the poles; its maxima occur at $\phi=\pi/10,\ \pi/2,\ 9\pi/10$ and its minima at $\phi=3\pi/10,\ 7\pi/10$. These two profiles are the slices that generate the lobes and valleys visible in the three-dimensional graph.</p>

<p>The enclosed solid is therefore</p>
$$E=\left\{(\rho,\theta,\phi): 0\le \theta\le 2\pi,\quad 0\le \phi\le \pi,\quad 0\le \rho\le R(\theta,\phi)\right\}.$$

<p><strong class="lead">1. Set up the volume integral.</strong> The spherical-coordinate volume element is
\(dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta\). Thus</p>
$$V=\iiint_E dV
=\int_0^{2\pi}\int_0^\pi\int_0^{R(\theta,\phi)}\rho^2\sin\phi\,d\rho\,d\phi\,d\theta.$$
<p>Integrating first in \(\rho\) gives</p>
$$V=\frac{1}{3}\int_0^{2\pi}\int_0^\pi R(\theta,\phi)^3\sin\phi\,d\phi\,d\theta.$$

<p><strong class="lead">2. Remove the azimuthal dependence.</strong> Put \(c=\frac{1}{5}\) and
\(s=\sin(6\theta)\sin(5\phi)\). Then</p>
$$R^3=(1+cs)^3=1+3cs+3c^2s^2+c^3s^3.$$
<p>Over one full period \(0\le\theta\le 2\pi\), the odd powers of \(\sin(6\theta)\) have zero integral:</p>
$$\int_0^{2\pi}\sin(6\theta)\,d\theta=0,\qquad
\int_0^{2\pi}\sin^3(6\theta)\,d\theta=0,\qquad
\int_0^{2\pi}\sin^2(6\theta)\,d\theta=\pi.$$
<p>The first two identities follow from the oddness of the sine about \(\theta=\pi\). The third is the standard half-period average. Hence the terms that contain \(s\) and \(s^3\) vanish after integration in \(\theta\), and</p>
$$\int_0^{2\pi}R(\theta,\phi)^3\,d\theta
=2\pi+3c^2\pi\sin^2(5\phi)
=2\pi+\frac{3\pi}{25}\sin^2(5\phi).$$

<p><strong class="lead">3. Integrate in the polar angle.</strong> Substitution of this result gives</p>
$$V=\frac{1}{3}\int_0^\pi\left(2\pi+\frac{3\pi}{25}\sin^2(5\phi)\right)\sin\phi\,d\phi
=\frac{2\pi}{3}\int_0^\pi\sin\phi\,d\phi
+\frac{\pi}{25}\int_0^\pi\sin^2(5\phi)\sin\phi\,d\phi.$$
<p>The first integral is \(\int_0^\pi\sin\phi\,d\phi=2\), so its contribution is \(4\pi/3\). For the second integral, set \(I=\int_0^\pi\sin^2(5\phi)\sin\phi\,d\phi\) and use the identity</p>
$$\sin^2(5\phi)=\frac{1-\cos(10\phi)}{2}.$$
<p>Then</p>
$$I=\frac{1}{2}\int_0^\pi\sin\phi\,d\phi-\frac{1}{2}\int_0^\pi\cos(10\phi)\sin\phi\,d\phi
=1-\frac{1}{2}J,$$
<p>where the product-to-sum identity \(\cos(10\phi)\sin\phi=\frac{1}{2}\left(\sin(11\phi)-\sin(9\phi)\right)\) gives</p>
$$J=\int_0^\pi\cos(10\phi)\sin\phi\,d\phi
=\frac{1}{2}\int_0^\pi\left(\sin(11\phi)-\sin(9\phi)\right)d\phi
=\frac{1}{2}\left(\frac{2}{11}-\frac{2}{9}\right)=-\frac{2}{99}.$$
<p>Thus</p>
$$I=1-\frac{1}{2}\left(-\frac{2}{99}\right)=1+\frac{1}{99}=\frac{100}{99}.$$
<p>Substitution of both contributions yields</p>
$$V=\frac{4\pi}{3}+\frac{\pi}{25}\cdot\frac{100}{99}
=\frac{4\pi}{3}+\frac{4\pi}{99}
=\frac{132\pi+4\pi}{99}
=\frac{136\pi}{99}.$$

<p><strong class="lead">4. Computer algebra system check.</strong> The problem asks for a CAS evaluation. The following Mathematica input evaluates the integral directly, before the symmetry reduction above:</p>
<pre>rho[theta_, phi_] := 1 + (1/5) Sin[6 theta] Sin[5 phi];
Integrate[(1/3) rho[theta, phi]^3 Sin[phi], {theta, 0, 2 Pi}, {phi, 0, Pi}]</pre>
<p class="output">Output: 136 Pi/99</p>
<p>The same integral in SymPy is</p>
<pre>import sympy as sp
theta, phi = sp.symbols("theta phi")
rho = 1 + sp.Rational(1, 5) * sp.sin(6 * theta) * sp.sin(5 * phi)
sp.integrate(sp.Rational(1, 3) * rho**3 * sp.sin(phi),
             (theta, 0, 2 * sp.pi), (phi, 0, sp.pi))</pre>
<p class="output">Output: 136*pi/99</p>
<p>An adaptive numerical quadrature of the reduced double integral gives \(4.315723241295069\). An independent Monte Carlo rejection estimate with \(4{,}000{,}000\) points in the bounding cube gives \(4.3153\pm 0.0032\). Both agree with \(136\pi/99\approx 4.3157232413\).</p>

$$ \boxed{\,V=\frac{136\pi}{99}\ \text{cubic units}\approx 4.3157\,} $$
</main>
<script>
@@KATEX_JS@@
</script>
<script>
@@AUTORENDER_JS@@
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
"""


def read_text(path: Path) -> str:
    """Read a UTF-8 text file and return its contents."""
    return path.read_text(encoding="utf-8")


def main() -> None:
    """Assemble the standalone page and write it to attempt.html."""
    katex_css = read_text(VENDOR / "katex.inlined.css")
    katex_js = read_text(VENDOR / "katex.min.js")
    auto_render_js = read_text(VENDOR / "auto-render.min.js")
    figure_base64 = read_text(ATTEMPT / "part1_figure1.b64.txt").strip()

    page = PAGE_TEMPLATE
    page = page.replace("\\(", "$").replace("\\)", "$")
    page = page.replace("@@KATEX_CSS@@", katex_css)
    page = page.replace("@@FIGURE1_B64@@", figure_base64)
    page = page.replace("@@KATEX_JS@@", katex_js)
    page = page.replace("@@AUTORENDER_JS@@", auto_render_js)
    (ROOT / "attempt.html").write_text(page, encoding="utf-8", newline="\n")
    print(f"Wrote {ROOT / 'attempt.html'} ({len(page.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
