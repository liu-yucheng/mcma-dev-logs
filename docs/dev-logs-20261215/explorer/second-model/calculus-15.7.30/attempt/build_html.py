"""Build the standalone attempt.html (KaTeX inlined, no external resources)."""

import base64
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE.parent / "attempt.html"
CACHE = Path("D:/Program-Files/MCMA-Toolchain/dev-logs/.raw_data/"
             "dev-logs-20261215/dsh-glm-workspace-20261215-3/.katex-cache")

css = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
kjs = (CACHE / "katex.min.js").read_text(encoding="utf-8")
ajs = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")
for name, js in (("katex", kjs), ("auto-render", ajs)):
    n = js.count("</script")
    if n:
        js = js.replace("</script", "<\\/script")
        print(f"escaped {n} '</script' in {name}")
    if name == "katex":
        kjs = js
    else:
        ajs = js

png_bytes = (BASE / "part1_figure1.png").read_bytes()
png_b64 = base64.b64encode(png_bytes).decode("ascii")

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>15.7.30 &mdash; Six Iterated Integrals over a Cylindrical Solid</title>
<style>
@@CSS@@
body { font-family: Cambria, "STIX Two Text", Georgia, serif; font-size: 16px;
       color: #1a1a1a; max-width: 900px; margin: 0 auto;
       padding: 26px 34px 44px 34px; line-height: 1.55; background: #ffffff; }
h1 { font-size: 1.45rem; margin: 0 0 2px 0; }
.subtitle { color: #555; font-size: 0.95rem; margin: 0 0 8px 0; }
h2 { font-size: 1.22rem; border-bottom: 1px solid #c9c9c9; padding-bottom: 3px;
     margin-top: 1.7em; }
.boxed { border: 1.5px solid #2a2a2a; border-radius: 6px; background: #fcfcf6;
         padding: 6px 18px; margin: 14px auto; width: fit-content;
         max-width: 100%; }
.boxed .katex-display { margin: 8px 0; }
.ordtag { color: #555; font-size: 0.9rem; text-align: center; margin: 2px 0 0 0; }
figure { margin: 10px 0 6px 0; text-align: center; }
figure img { display: block; margin: 8px auto 14px auto; width: 720px;
             max-width: 100%; height: auto; }
figcaption { color: #444; font-size: 0.92rem; text-align: left;
             margin: 0 auto 10px auto; max-width: 720px; }
ul { margin: 6px 0 6px 22px; }
li { margin: 4px 0; }
</style>
</head>
<body>

<h1>Triple Integrals: Six Iterated Integrals over a Cylindrical Solid</h1>
<p class="subtitle">Stewart, <em>Calculus: Early Transcendentals</em>, Section 15.7 (Triple Integrals), Exercise 30</p>

<h2>Problem</h2>
<div class="boxed">
<p>Express the integral
$$\iiint_E f(x,y,z)\,dV$$
as an iterated integral in six different ways, where $E$ is the solid bounded by the
given surfaces
$$y^{2}+z^{2}=9,\qquad x=-2,\qquad x=2.$$</p>
</div>

<h2>The solid $E$</h2>
<p>The equation $y^{2}+z^{2}=9$ contains no $x$, so it is a <em>circular cylinder of
radius $3$ whose axis is the $x$-axis</em>: each cross-section by a plane $x=c$ is the
disk $y^{2}+z^{2}\le 9$ centered at $(c,0,0)$. The planes $x=-2$ and $x=2$ cap the
cylinder, so $E$ is a can of radius $3$ and length $4$ along the $x$-axis:
$$E=\bigl\{(x,y,z)\,:\ -2\le x\le 2,\ \ y^{2}+z^{2}\le 9\bigr\}.$$
</p>

<figure>
<img src="data:image/png;base64,@@PNG@@" alt="The solid E and its three coordinate-plane projections">
<figcaption><strong>Figure.</strong> Top: the solid $E$ &mdash; the cylinder
$y^{2}+z^{2}=9$ capped by the planes $x=\pm2$; the teal ring with spokes at the
mid-plane $x=0$ is the generating cross-section, and the marked rim points
$(2,0,\pm3)$ show the cap extent. Bottom: the three coordinate-plane projections
used below &mdash; $D_1$ (onto the $xy$-plane), $D_2$ (onto the $xz$-plane), both the
rectangle $[-2,2]\times[-3,3]$, and $D_3$ (onto the $yz$-plane), the disk
$y^{2}+z^{2}\le 9$.</figcaption>
</figure>

<h2>How the six orders arise</h2>
<p>An iterated integral fixes a role for each variable: inner, middle, or outer, giving
$3!=6$ orders. The circle $y^{2}+z^{2}=9$ supplies the square-root bounds
$z=\pm\sqrt{9-y^{2}}$ when $z$ is the inner variable, or $y=\pm\sqrt{9-z^{2}}$ when $y$
is inner; the cap planes supply the constant bounds $x=\pm2$; and whichever variable
pair plays the outer two determines the projection plane. The role of $x$ therefore
sorts the six orders into three groups of two, one group per projection
$D_1$, $D_2$, $D_3$.</p>

<h2>Group 1 &mdash; $x$ outer, projection $D_1$ (the $xy$-rectangle)</h2>
<p>Projecting $E$ onto the $xy$-plane collapses each disk slice to its diameter: the
shadow is the full rectangle $D_1=[-2,2]\times[-3,3].$ For a fixed $(x,y)$ in $D_1$,
$z$ sweeps the vertical slice $-\sqrt{9-y^{2}}\le z\le\sqrt{9-y^{2}}$.</p>
<div class="boxed">
$$\iiint_E f(x,y,z)\,dV=\int_{-2}^{2}\int_{-3}^{3}\int_{-\sqrt{9-y^{2}}}^{\sqrt{9-y^{2}}}f(x,y,z)\,dz\,dy\,dx$$
</div>
<p class="ordtag">(1)&nbsp; inner $z$, middle $y$, outer $x$</p>
<div class="boxed">
$$\iiint_E f(x,y,z)\,dV=\int_{-3}^{3}\int_{-2}^{2}\int_{-\sqrt{9-y^{2}}}^{\sqrt{9-y^{2}}}f(x,y,z)\,dz\,dx\,dy$$
</div>
<p class="ordtag">(2)&nbsp; inner $z$, middle $x$, outer $y$</p>

<h2>Group 2 &mdash; $x$ middle, projection $D_2$ (the $xz$-rectangle)</h2>
<p>Projecting onto the $xz$-plane collapses each disk slice to its horizontal
diameter: the shadow is again the rectangle $D_2=[-2,2]\times[-3,3].$ Now the circle
bounds the inner variable $y$, namely $-\sqrt{9-z^{2}}\le y\le\sqrt{9-z^{2}}$, while
$x$ runs between the two caps.</p>
<div class="boxed">
$$\iiint_E f(x,y,z)\,dV=\int_{-2}^{2}\int_{-3}^{3}\int_{-\sqrt{9-z^{2}}}^{\sqrt{9-z^{2}}}f(x,y,z)\,dy\,dz\,dx$$
</div>
<p class="ordtag">(3)&nbsp; inner $y$, middle $z$, outer $x$</p>
<div class="boxed">
$$\iiint_E f(x,y,z)\,dV=\int_{-3}^{3}\int_{-2}^{2}\int_{-\sqrt{9-z^{2}}}^{\sqrt{9-z^{2}}}f(x,y,z)\,dy\,dx\,dz$$
</div>
<p class="ordtag">(4)&nbsp; inner $y$, middle $x$, outer $z$</p>

<h2>Group 3 &mdash; $x$ inner, projection $D_3$ (the $yz$-disk)</h2>
<p>Projecting onto the $yz$-plane stacks all cap intervals $[-2,2]$ over the disk: the
shadow is the full disk $D_3=\{(y,z):y^{2}+z^{2}\le 9\}.$ For each point of the disk
the inner variable $x$ simply runs from one cap to the other, so the innermost bounds
are the constants $x=\pm2$.</p>
<div class="boxed">
$$\iiint_E f(x,y,z)\,dV=\int_{-3}^{3}\int_{-\sqrt{9-z^{2}}}^{\sqrt{9-z^{2}}}\int_{-2}^{2}f(x,y,z)\,dx\,dy\,dz$$
</div>
<p class="ordtag">(5)&nbsp; inner $x$, middle $y$, outer $z$</p>
<div class="boxed">
$$\iiint_E f(x,y,z)\,dV=\int_{-3}^{3}\int_{-\sqrt{9-y^{2}}}^{\sqrt{9-y^{2}}}\int_{-2}^{2}f(x,y,z)\,dx\,dz\,dy$$
</div>
<p class="ordtag">(6)&nbsp; inner $x$, middle $z$, outer $y$</p>

<h2>Consistency check</h2>
<p>With $f=1$ every order must return the volume of the can,
$$V=\pi\,(3)^{2}\,(4)=36\pi\approx113.097.$$
As a nonconstant probe, take $f(x,y,z)=y^{2}+z^{2}$, which is independent of $x$:
$$\iiint_E\bigl(y^{2}+z^{2}\bigr)\,dV=4\iint_{y^{2}+z^{2}\le 9}\bigl(y^{2}+z^{2}\bigr)\,dA
=4\int_{0}^{3}r^{2}\,(2\pi r\,dr)=8\pi\cdot\frac{3^{4}}{4}=162\pi\approx508.938.$$
Both values are confirmed below by independent symbolic and numerical computations
through the six written orders.</p>

<h2>Verification</h2>
<ul>
<li><strong>SymPy (exact).</strong> Script <span style="font-family:monospace">part1_step1.py</span>:
each of the six iterated integrals with $f=1$ simplifies to $36\pi$; the orders
$dz\,dy\,dx$, $dx\,dy\,dz$, $dy\,dx\,dz$ with $f=y^{2}+z^{2}$ each return $162\pi$;
the bounds satisfy $(\sqrt{9-y^{2}})^{2}+y^{2}=9$ and
$\int_{-3}^{3}\sqrt{9-y^{2}}\,dy=\tfrac{9\pi}{2}$ (upper half-disk area).</li>
<li><strong>SciPy (numerical quadrature).</strong> Script
<span style="font-family:monospace">part1_step2.py</span>:
<code>nquad</code>/<code>dblquad</code> over three different orders give
$113.0973355292\ldots=36\pi$ to $10^{-8}$ relative accuracy, and the probe moment
gives $508.9380099\ldots=162\pi$.</li>
<li><strong>Monte Carlo.</strong> $4\times10^{6}$ uniform samples in the bounding box
$[-2,2]\times[-3,3]\times[-3,3]$ estimate $V=113.094\pm0.030$ and the probe moment
$508.87$, both consistent with $36\pi$ and $162\pi$.</li>
</ul>

<script>@@KJS@@</script>
<script>@@AJS@@</script>
<script>
renderMathInElement(document.body, {
  delimiters: [
    {left: "$$", right: "$$", display: true},
    {left: "$", right: "$", display: false}
  ],
  throwOnError: false
});
</script>
</body>
</html>
"""

html = re.sub(r"@@(CSS|KJS|AJS|PNG)@@",
              lambda m: {"CSS": css, "KJS": kjs, "AJS": ajs, "PNG": png_b64}[m.group(1)],
              TEMPLATE)
assert "@@" not in html, "unreplaced token left"
low = html.lower()
assert "<link" not in low and "<script src=" not in low and 'src="./' not in low
for m in re.finditer(r"https?://", html):
    ctx = html[max(0, m.start() - 45):m.end() + 45]
    assert "w3.org" in ctx, f"non-namespace URL: {ctx!r}"

# Family check 14: the embedded PNG must decode byte-identically to the file.
m = re.search(r'data:image/png;base64,([A-Za-z0-9+/=]+)', html)
assert m and base64.b64decode(m.group(1)) == png_bytes, "PNG payload mismatch"

OUT.write_text(html, encoding="utf-8")
print(f"attempt.html bytes: {OUT.stat().st_size}, png b64 chars: {len(png_b64)}")
print("ALL BUILD CHECKS PASS")
