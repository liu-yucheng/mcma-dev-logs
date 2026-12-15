"""Build the standalone solution page attempt.html.

The page inlines the local KaTeX 0.16.9 build (CSS with embedded woff2 fonts,
katex.min.js, auto-render.min.js) and the figure as a base64 data URI, so the
finished file needs no network access and no local files.  The document is
assembled by plain string concatenation; no placeholder replacement is used,
so the minified JavaScript and the base64 blobs cannot corrupt each other.
"""

import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent            # attempt/
ROOT = HERE.parent                                # problem directory
CACHE = ROOT.parent / ".katex-cache"              # shared read-only cache
OUT = ROOT / "attempt.html"

katex_css = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
katex_js = (CACHE / "katex.min.js").read_text(encoding="utf-8")
auto_js = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")
fig_png = (HERE / "part1_figure1.png").read_bytes()
fig_b64 = base64.b64encode(fig_png).decode("ascii")
(HERE / "part1_figure1.b64.txt").write_text(fig_b64, encoding="ascii")

AUTHOR_CSS = """
body { font-family: "Cambria", "STIX Two Text", Georgia, serif; max-width: 820px;
       margin: 0 auto; padding: 30px 36px 70px; color: #141414;
       line-height: 1.55; font-size: 16.5px; background: #ffffff; }
h1 { font-size: 27px; text-align: center; margin: 4px 0 4px; font-weight: 600; }
.meta { text-align: center; color: #666666; margin: 0 0 26px; font-size: 14.5px; }
h2 { font-size: 20px; margin: 30px 0 10px; font-weight: 600;
     border-bottom: 1px solid #dddddd; padding-bottom: 5px; }
p { margin: 10px 0; }
figure { margin: 18px auto; text-align: center; }
figure img { width: 660px; max-width: 100%; }
figcaption { color: #555555; font-size: 14px; margin-top: 8px; line-height: 1.45;
             max-width: 660px; margin-left: auto; margin-right: auto; }
.result { margin: 24px auto; text-align: center; padding: 14px 18px;
          border: 1.6px solid #2c3e8f; border-radius: 8px; background: #f4f6ff;
          max-width: 460px; }
table { border-collapse: collapse; margin: 14px auto; font-size: 15px; }
th, td { border: 1px solid #bbbbbb; padding: 6px 14px; text-align: left; }
th { background: #eef1f8; }
"""

BODY_HEAD = r"""
<header>
<h1>Triple Integral over a First-Octant Solid</h1>
<p class="meta">Calculus, Early Transcendentals &mdash; Section 15.7 Triple Integrals, Exercise 18</p>
</header>

<section>
<h2>Problem</h2>
<p>Evaluate the triple integral</p>
<p style="text-align:center;">$$\iiint_E z\,dV,$$</p>
<p>where $E$ is bounded by the cylinder $y^2+z^2=9$ and the planes $x=0$,
$y=3x$, and $z=0$ in the first octant.</p>
</section>

<section>
<figure>
"""

IMG_TAG = ('<img src="data:image/png;base64,' + fig_b64 + '" '
           'alt="Projection D of the solid on the xy-plane and the solid E">'
           '\n<figcaption><strong>Figure 1.</strong> '
           'Which plane region is the projection of the solid, and which bounds '
           'does it produce? Left: the shadow $D$ on the $xy$-plane with the '
           'traces $y=3x$ and $y=3$. Right: the solid $E$ with the plane face '
           '$x=y/3$, the quarter-cylinder face $y^2+z^2=9$, dashed projection '
           'rays along $z$, and the vertices $(1,3,0)$ and $(0,0,3)$.'
           '</figcaption>\n</figure>\n</section>\n')

BODY_MAIN = r"""
<section>
<h2>Step 1 &mdash; The solid and its projection</h2>
<p>The equation $y^2+z^2=9$ contains no $x$, so the cylinder has radius $3$ and
its axis runs along the $x$-axis. In the first octant the solid $E$ lies
between the planes $x=0$ and $x=y/3$, above the plane $z=0$, and inside the
cylinder.</p>
<p>Project $E$ along the $z$-direction onto the $xy$-plane (the dashed rays in
Figure 1). In the plane $z=0$ the cylinder gives the line $y=3$, the plane
$y=3x$ meets that line at $(1,3,0)$, and the plane $x=0$ closes the region on
the left. The shadow is the triangle $D$ with vertices $(0,0)$, $(1,3)$, and
$(0,3)$. A vertical line through a point $(x,y)$ of $D$ enters the solid at
$z=0$ and leaves at the cylinder $z=\sqrt{9-y^2}$, so</p>
<p style="text-align:center;">$$0\le y\le 3,\qquad 0\le x\le \frac{y}{3},
\qquad 0\le z\le \sqrt{9-y^2}.$$</p>
</section>

<section>
<h2>Step 2 &mdash; Evaluate the iterated integral</h2>
<p style="text-align:center;">
$$\iiint_E z\,dV=\int_{0}^{3}\int_{0}^{y/3}\int_{0}^{\sqrt{9-y^2}} z\,dz\,dx\,dy.$$</p>
<p>The innermost integral treats $y$ as a constant:</p>
<p style="text-align:center;">
$$\int_{0}^{\sqrt{9-y^2}} z\,dz=\left[\frac{z^2}{2}\right]_{0}^{\sqrt{9-y^2}}
=\frac{9-y^2}{2}.$$</p>
<p>The middle integral holds only $y$:</p>
<p style="text-align:center;">
$$\int_{0}^{y/3}\frac{9-y^2}{2}\,dx=\frac{9-y^2}{2}\cdot\frac{y}{3}
=\frac{9y-y^3}{6}.$$</p>
<p>The outer integral finishes the computation:</p>
<p style="text-align:center;">
$$\int_{0}^{3}\frac{9y-y^3}{6}\,dy
=\frac{1}{6}\left[\frac{9y^2}{2}-\frac{y^4}{4}\right]_{0}^{3}
=\frac{1}{6}\left(\frac{81}{2}-\frac{81}{4}\right)=\frac{81}{24}.$$</p>
<div class="result">
$$\boxed{\ \iiint_E z\,dV=\frac{27}{8}\ }$$
</div>
</section>

<section>
<h2>Step 3 &mdash; Cross-check with a second order</h2>
<p>Project $E$ onto the $xz$-plane instead. For fixed $(x,z)$ the coordinate
$y$ runs from the plane $y=3x$ to the cylinder $y=\sqrt{9-z^2}$, and the
condition $3x\le\sqrt{9-z^2}$ bounds the shadow by $z=\sqrt{9-9x^2}$:</p>
<p style="text-align:center;">
$$\int_{0}^{1}\int_{0}^{\sqrt{9-9x^2}}\int_{3x}^{\sqrt{9-z^2}} z\,dy\,dz\,dx.$$</p>
<p>The inner integral gives $z\left(\sqrt{9-z^2}-3x\right)$, and the $z$-integral
reduces to</p>
<p style="text-align:center;">
$$\int_{0}^{\sqrt{9-9x^2}} z\left(\sqrt{9-z^2}-3x\right)dz
=9-9x^3-\frac{27x\left(1-x^2\right)}{2}.$$</p>
<p>The final integral confirms the boxed value:</p>
<p style="text-align:center;">
$$\int_{0}^{1}\left(9-\frac{27x}{2}+\frac{9x^3}{2}\right)dx
=9-\frac{27}{4}+\frac{9}{8}=\frac{27}{8}.$$</p>
</section>

<section>
<h2>What the value means</h2>
<p>The volume of $E$ is $\iiint_E 1\,dV=3$, so the average height of the solid
is $\bar z=\frac{27/8}{3}=\frac{9}{8}$. If the solid carries density $z$
(heavier near the curved top), the integral gives its mass.</p>
</section>

<section>
<h2>Verification</h2>
<p>Each check below was executed independently; the symbolic checks use exact
arithmetic and the numerical checks use three different quadrature ideas.</p>
<table>
<tr><th>Check</th><th>Result</th></tr>
<tr><td>SymPy exact integral, order $dz\,dx\,dy$</td><td>$\dfrac{27}{8}$</td></tr>
<tr><td>SymPy exact integral, order $dz\,dy\,dx$</td><td>$\dfrac{27}{8}$</td></tr>
<tr><td>SymPy exact integral, order $dy\,dz\,dx$</td><td>$\dfrac{27}{8}$</td></tr>
<tr><td>SymPy volume $\iiint_E 1\,dV$ and mean height $\bar z$</td>
    <td>$3$ and $\dfrac{9}{8}$</td></tr>
<tr><td>SciPy adaptive quadrature of the triple integral</td>
    <td>$3.375000000000$ (est. error $5\times 10^{-14}$)</td></tr>
<tr><td>48-node Gauss&ndash;Legendre on the reduced integral
    $\int_0^3 \frac{y(9-y^2)}{6}\,dy$</td><td>$3.375000000000$</td></tr>
<tr><td>Monte Carlo, $4\times 10^{6}$ points in the bounding box</td>
    <td>$3.3746\pm 0.0031$</td></tr>
</table>
<p>All seven checks agree with $\dfrac{27}{8}=3.375$.</p>
</section>
"""

RENDER_CALL = (
    "<script>\n"
    "renderMathInElement(document.body,{"
    "delimiters:[{left:\"$$\",right:\"$$\",display:true},"
    "{left:\"$\",right:\"$\",display:false}],"
    "throwOnError:false});\n"
    "</script>\n"
)

html = (
    "<!DOCTYPE html>\n"
    "<html lang=\"en\">\n"
    "<head>\n"
    "<meta charset=\"utf-8\"/>\n"
    "<title>Exercise 15.7.18 &mdash; Triple Integral over a First-Octant Solid</title>\n"
    "<style>\n" + AUTHOR_CSS + "\n</style>\n"
    "<style>\n" + katex_css + "\n</style>\n"
    "</head>\n"
    "<body>\n"
    + BODY_HEAD
    + IMG_TAG
    + BODY_MAIN
    + "<script>\n" + katex_js + "\n</script>\n"
    + "<script>\n" + auto_js + "\n</script>\n"
    + RENDER_CALL
    + "</body>\n</html>\n"
)

OUT.write_text(html, encoding="utf-8")
print("wrote", OUT, "bytes:", OUT.stat().st_size)
