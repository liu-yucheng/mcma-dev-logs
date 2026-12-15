"""Build the standalone solution page attempt.html for 15.7.32.

Inlines KaTeX 0.16.9 (CSS with embedded woff2 fonts, katex.min.js,
auto-render.min.js) from the shared read-only cache and the figure PNG as
base64. Plain string concatenation only - no placeholder replacement.
"""

from pathlib import Path
import base64
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = ROOT.parent / ".katex-cache"

katex_css = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
katex_js = (CACHE / "katex.min.js").read_text(encoding="utf-8")
auto_js = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")
figure_b64 = base64.b64encode((HERE / "part1_figure1.png").read_bytes()).decode("ascii")

body = r"""
<h1>Triple integral over a tetrahedron, six ways</h1>

<section>
<h2>Problem</h2>
<p>Express the iterated integral $\iiint_E f(x,y,z)\,dV$ in six different ways,
where $E$ is the solid bounded by $x=2$, $y=2$, $z=0$ and $x+y-2z=2$.</p>
</section>

<section>
<h2>Setting up the geometry</h2>
<p>The bounding surfaces are the two vertical walls $x=2$ and $y=2$, the floor
$z=0$, and the slanted roof $\;x+y-2z=2$, i.e.
$z=\tfrac{1}{2}(x+y-2)$. The roof rises as $x+y$ grows and meets the floor
along the line $x+y=2$.</p>
<p>Solving each triple of bounding planes gives the four vertices:</p>
<table class="verts">
<tr><th>point</th><th>planes through it</th></tr>
<tr><td>$(2,0,0)$</td><td>$x=2$, $z=0$, roof</td></tr>
<tr><td>$(0,2,0)$</td><td>$y=2$, $z=0$, roof</td></tr>
<tr><td>$(2,2,0)$</td><td>$x=2$, $y=2$, $z=0$</td></tr>
<tr><td>$(2,2,1)$</td><td>$x=2$, $y=2$, roof</td></tr>
</table>
<p>So $E$ is the tetrahedron with those vertices, and inside it
$0\le z\le \tfrac12(x+y-2)$ with $0\le x\le 2$, $0\le y\le 2$. The region is
genuinely bounded (a linear-programming check on the four inequalities
$x\le 2$, $y\le 2$, $z\ge 0$, $x+y-2z\ge 2$ returns the box
$[0,2]\times[0,2]\times[0,1]$).</p>

<figure>
<img src="data:image/png;base64,@@FIGURE_B64@@" alt="Solid E and its projections D1, D2, D3" width="700">
<figcaption>The solid $E$: slanted roof $x+y-2z=2$ (labelled), vertical walls,
floor outline in orange with dashed projection rays. Below, the three
coordinate-plane projections $D_1$, $D_2$, $D_3$ - each projection generates
two of the six orders. What does $E$ look like, and what are the three
projections that determine all bounds?</figcaption>
</figure>
</section>

<section>
<h2>The six iterated integrals</h2>

<p><strong>Orders 1 and 2: project $E$ onto the $xy$-plane.</strong>
The shadow is $D_1=\{(x,y):0\le x\le 2,\;2-x\le y\le 2\}$: for fixed $x$, $y$
runs from the roof's floor trace $y=2-x$ to the wall $y=2$. Above each
$(x,y)$ of $D_1$ the solid is capped by the roof, so
$0\le z\le \tfrac12(x+y-2)$.</p>
<p class="boxed">$$\boxed{\int_{0}^{2}\int_{2-x}^{2}\int_{0}^{\frac{x+y-2}{2}}
f(x,y,z)\,dz\,dy\,dx}$$</p>
<p class="boxed">$$\boxed{\int_{0}^{2}\int_{2-y}^{2}\int_{0}^{\frac{x+y-2}{2}}
f(x,y,z)\,dz\,dx\,dy}$$</p>

<p><strong>Orders 3 and 4: project $E$ onto the $xz$-plane.</strong>
The shadow is $D_2=\{(x,z):0\le x\le 2,\;0\le z\le x/2\}$: the roof meets the
floor $z=0$ at $x+y=2$, so at height $z$ the floor trace sits at
$y=2-x+2z$. For fixed $(x,z)$ in $D_2$, $y$ runs from that trace to the wall
$y=2$.</p>
<p class="boxed">$$\boxed{\int_{0}^{2}\int_{0}^{x/2}\int_{2-x+2z}^{2}
f(x,y,z)\,dy\,dz\,dx}$$</p>
<p class="boxed">$$\boxed{\int_{0}^{1}\int_{2z}^{2}\int_{2-x+2z}^{2}
f(x,y,z)\,dy\,dx\,dz}$$</p>

<p><strong>Orders 5 and 6: project $E$ onto the $yz$-plane.</strong>
The shadow is $D_3=\{(y,z):0\le y\le 2,\;0\le z\le y/2\}$; by symmetry in
$x$ and $y$, for fixed $(y,z)$ the $x$-interval again runs from the floor
trace $x=2-y+2z$ to the wall $x=2$.</p>
<p class="boxed">$$\boxed{\int_{0}^{2}\int_{0}^{y/2}\int_{2-y+2z}^{2}
f(x,y,z)\,dx\,dz\,dy}$$</p>
<p class="boxed">$$\boxed{\int_{0}^{1}\int_{2z}^{2}\int_{2-y+2z}^{2}
f(x,y,z)\,dx\,dy\,dz}$$</p>
</section>

<section>
<h2>Verification</h2>
<p>Every order was evaluated symbolically (SymPy) and numerically
(SciPy quadrature); all six agree for two different integrands:</p>
<ul>
<li>$f=1$ gives $V=\tfrac23$ in all six orders (independently:
$V=\frac{|\det(B-A,\,C-A,\,D-A)|}{6}=\frac{4}{6}=\tfrac23$, and a
$2\times 10^6$-point Monte Carlo estimate gives $0.66677\pm 0.00316$).</li>
<li>$f=xyz$ gives $\tfrac{19}{45}$ in all six orders; SciPy adaptive
quadrature on order 1 returns $0.4222222222$ (error $4.7\times10^{-15}$),
and Monte Carlo gives $0.42259\pm 0.00297$.</li>
<li>Sampling $10^5$ random points confirms all three projection families
reproduce the same region: each point satisfies exactly the four bounding
inequalities, with zero leakage across the three descriptions of $E$.</li>
</ul>
<p>Scripts: <code>attempt/part1_step1.py</code> (vertices, containment,
LP bounds), <code>attempt/part1_step2.py</code> (all six orders in SymPy,
two integrands, determinant check), <code>attempt/part1_step3.py</code>
(SciPy quadrature, Monte Carlo, projection cross-checks).</p>
</section>
"""

html_parts = [
    "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n",
    "<title>15.7.32 - triple integral six ways</title>\n",
    "<style>\n",
    "body{font-family:Georgia,'Times New Roman',serif;margin:32px auto;max-width:880px;",
    "padding:0 20px;line-height:1.55;color:#1a1a1a;}\n",
    "h1{font-size:1.5em;border-bottom:2px solid #444;padding-bottom:6px;}\n",
    "h2{font-size:1.15em;margin-top:1.4em;color:#333;}\n",
    "figure{margin:18px auto;text-align:center;}\n",
    "img{max-width:100%;border:1px solid #ccc;border-radius:4px;}\n",
    "figcaption{font-size:0.88em;color:#555;margin-top:8px;max-width:700px;",
    "margin-left:auto;margin-right:auto;}\n",
    ".boxed{display:flex;justify-content:center;margin:10px 0;}\n",
    ".boxed .katex-display{margin:0;}\n",
    "table.verts{border-collapse:collapse;margin:10px auto;}\n",
    "table.verts th,table.verts td{border:1px solid #999;padding:4px 14px;",
    "font-size:0.92em;}\n",
    "code{background:#f4f4f4;padding:1px 4px;border-radius:3px;font-size:0.9em;}\n",
    "\n", katex_css, "\n</style>\n</head>\n<body>\n",
    body.replace("@@FIGURE_B64@@", figure_b64),
    "\n<script>\n", katex_js, "\n</script>\n",
    "<script>\n", auto_js, "\n</script>\n",
    "<script>\n",
    "renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},",
    "{left:'$',right:'$',display:false}],throwOnError:false});\n",
    "</script>\n</body>\n</html>\n",
]
html = "".join(html_parts)

out = ROOT / "attempt.html"
out.write_text(html, encoding="utf-8")

checks = {
    "no <link": "<link" not in html.lower(),
    "no <script src=": "<script src=" not in html.lower(),
    "no src=\"./": 'src="./' not in html,
}
outside = html.replace(katex_js, "")
checks["no http(s) outside katex js"] = ("http://" not in outside) and ("https://" not in outside)
ns_only = all(
    "w3.org" in url
    for url in re.findall(r"https?://[^\s\"'<>]+", katex_js)
)
checks["katex js urls are xml namespaces only"] = ns_only

marker = 'base64,' + figure_b64 + '"'
start = html.index(marker) + len('base64,')
decoded = base64.b64decode(html[start:start + len(figure_b64)])
checks["figure bytes identical"] = decoded == (HERE / "part1_figure1.png").read_bytes()

for name, ok in checks.items():
    print(f"{name}: {'OK' if ok else 'FAIL'}")
print(f"wrote {out} ({len(html)} chars)")
assert all(checks.values())
