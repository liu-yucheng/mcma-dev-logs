"""Build the standalone solution page attempt.html for calculus-15.8.26.

The script reads the two figure PNGs and their Base64 sidecars from attempt/,
inlines the local KaTeX 0.16.9 distribution (katex-inline.css with the woff2
fonts already embedded as data URIs, katex.min.js, auto-render.min.js), and
writes attempt.html at the problem-directory root.

Assembly notes (corruption safety):

- The HTML is assembled by joining segments, never by successive short
  placeholder substitution: the minified KaTeX JavaScript and the Base64 font
  blobs contain arbitrary short substrings, so only long unique placeholders
  inside the small body string are replaced, and only before the blobs are
  joined in.
- A literal "</script" inside an inlined script would close the <script>
  element early; each inlined script has it escaped the standard way.
- After writing, the script verifies the standalone rules: no <link>, no
  <script src>, no relative src, no http(s) URL outside the XML namespace
  strings of the KaTeX MathML markup, and no stray control characters.
"""

from pathlib import Path
import base64
import re

ATTEMPT = Path(__file__).resolve().parent
PROBLEM_DIR = ATTEMPT.parent
KATEX_DIR = PROBLEM_DIR.parent / ".katex-cache"

FIG1_PNG = ATTEMPT / "part1_figure1.png"
FIG2_PNG = ATTEMPT / "part2_figure2.png"
FIG1_B64 = ATTEMPT / "part1_figure1.b64.txt"
FIG2_B64 = ATTEMPT / "part2_figure2.b64.txt"
OUTPUT = PROBLEM_DIR / "attempt.html"

PAGE_CSS = """\
body {
  background: #ffffff;
  color: #1a1a1a;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
  margin: 0;
}
.main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h2 {
  font-size: 21px;
  line-height: 1.3;
  font-weight: 600;
  margin: 30px 0 10px;
}
p { margin: 10px 0; }
img.fig { display: block; margin: 8px auto 14px auto; }
.caption {
  text-align: center;
  color: #555555;
  font-size: 13.5px;
  margin: -4px auto 20px auto;
}
code {
  font-family: Consolas, Menlo, monospace;
  font-size: 0.92em;
  background: #f5f5f5;
  border-radius: 3px;
  padding: 1px 4px;
}
"""

RENDER_CALL = """\
document.addEventListener("DOMContentLoaded", function () {
    renderMathInElement(document.body, {
        delimiters: [
            { left: "$$", right: "$$", display: true },
            { left: "$", right: "$", display: false }
        ],
        throwOnError: false
    });
});
"""

BODY = r"""
<p><em>Source: Stewart, <i>Calculus: Early Transcendentals</i>, section 15.8
&ldquo;Triple Integrals in Cylindrical Coordinates,&rdquo; Exercise 26.</em></p>

<p>Use cylindrical coordinates.</p>

<p><strong>(a)</strong> Find the volume of the solid that the cylinder
$r = a\cos\theta$ cuts out of the sphere of radius $a$ centered at the origin.</p>

<p><strong>(b)</strong> Illustrate the solid of part (a) by graphing the sphere
and the cylinder on the same screen.</p>

<h2>Part (a): Volume of the solid</h2>

<p>The sphere of radius $a$ centered at the origin is
$x^2+y^2+z^2\le a^2$, which in cylindrical coordinates $(r,\theta,z)$ reads
$r^2+z^2\le a^2$. The cylinder $r=a\cos\theta$ needs $\cos\theta\ge0$, so
$-\frac{\pi}{2}\le\theta\le\frac{\pi}{2}$; multiplying $r=a\cos\theta$ by $r$
converts it to $x^2+y^2=ax$, that is,
$\left(x-\frac{a}{2}\right)^2+y^2=\left(\frac{a}{2}\right)^2$: a vertical
cylinder whose trace in the $xy$-plane is the disk of radius $a/2$ centered at
$\left(\frac{a}{2},0\right)$, tangent to the $z$-axis at the origin. The solid
$E$ that the cylinder cuts out of the sphere therefore sits over the disk</p>

<p>$$D=\left\{(r,\theta)\;:\;0\le r\le a\cos\theta,\;
-\frac{\pi}{2}\le\theta\le\frac{\pi}{2}\right\},\qquad
E=\left\{(r,\theta,z)\in D\;:\;-\sqrt{a^2-r^2}\le z\le\sqrt{a^2-r^2}\right\}.$$</p>

<p>Two facts make these $z$-limits valid on all of $D$. First, on $D$ we have
$r\le a\cos\theta\le a$, so $a^2-r^2\ge0$ and the height
$\sqrt{a^2-r^2}$ is real everywhere; the largest radius $r=a$ is attained only
at the tangency point $(a,0,0)$. Second, the disk
$\left(x-\frac{a}{2}\right)^2+y^2\le\frac{a^2}{4}$ lies inside the equatorial
disk $x^2+y^2\le a^2$ (it is internally tangent to it at $(a,0)$), which is the
same statement in Cartesian form. Figure 1 shows the projection disk and the
solid.</p>

<img class="fig" style="width:640px;" alt="Projection disk and the solid" src="data:image/png;base64,%%FIG1%%">

<div class="caption">Figure 1. Left: the projection disk $D$ (orange) with the
polar bounds $0\le r\le a\cos\theta$ and the tangency point $(a,0)$. Right: the
solid $E$ with its two spherical caps (blue), the cylinder wall
$r=a\cos\theta$ (teal), the equatorial rim (orange), and a dashed projection
ray along $z$ at a typical point of $D$.</div>

<p>With $dV=r\,dz\,dr\,d\theta$ and the height of the solid over $(r,\theta)$
equal to $2\sqrt{a^2-r^2}$, integrating with respect to $z$ first gives</p>

<p>$$V=\iiint_E dV
=\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta}\int_{-\sqrt{a^2-r^2}}^{\sqrt{a^2-r^2}}
r\,dz\,dr\,d\theta
=\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta}2r\sqrt{a^2-r^2}\,dr\,d\theta.$$</p>

<p>The radial integral is elementary,</p>

<p>$$\int_0^{a\cos\theta}2r\sqrt{a^2-r^2}\,dr
=\left[-\frac{2}{3}\left(a^2-r^2\right)^{3/2}\right]_{r=0}^{r=a\cos\theta}
=\frac{2a^3}{3}\left(1-\left|\sin\theta\right|^3\right),$$</p>

<p>because $a^2-a^2\cos^2\theta=a^2\sin^2\theta$. The integrand is even in
$\theta$, so</p>

<p>$$V=\frac{2a^3}{3}\int_{-\pi/2}^{\pi/2}\left(1-|\sin\theta|^3\right)d\theta
=\frac{4a^3}{3}\int_0^{\pi/2}\left(1-\sin^3\theta\right)d\theta.$$</p>

<p>The remaining integral is a Wallis integral; with the substitution
$u=\cos\theta$,</p>

<p>$$\int_0^{\pi/2}\sin^3\theta\,d\theta=\int_0^1\left(1-u^2\right)du
=1-\frac{1}{3}=\frac{2}{3}.$$</p>

<p>Therefore</p>

<p>$$V=\frac{4a^3}{3}\left(\frac{\pi}{2}-\frac{2}{3}\right)
=\frac{2\pi a^3}{3}-\frac{8a^3}{9}.$$</p>

<p>$$\boxed{\;V=\frac{2a^3}{9}\left(3\pi-4\right)\;}$$</p>

<p>For $a=1$ the volume is $V\approx 1.2055062135$, about $28.8\%$ of the
volume $4\pi/3\approx 4.1888$ of the whole sphere. The same value follows from
ordering the integration the other way: at a fixed radius $0\le r\le a$ the
disk $D$ subtends the angle $2\arccos(r/a)$, so
$V=\int_0^a 4r\sqrt{a^2-r^2}\arccos\frac{r}{a}\,dr$, which reduces to the same
expression.</p>

<p>Verification. The script <code>attempt/part1_step2.py</code> confirms the
result symbolically &mdash; the split evaluation and the direct evaluation of
the iterated integral (with the absolute value handled by SymPy) both return
exactly $\frac{2a^3(3\pi-4)}{9}$ &mdash; and numerically: SciPy double
quadrature in polar and in Cartesian coordinates and quadrature of the
closed-form $\theta$ integrand all match the exact value to below $10^{-8}$,
and a seeded Monte Carlo count ($2\,000\,000$ points) gives $1.205236$, within
$2.7\times10^{-4}$. The script <code>attempt/part1_step1.py</code> checks the
setup: $r=a\cos\theta$ is equivalent to $x^2+y^2=ax$, the maximum radius on
$D$ is $a$ at $(a,0)$ with minimum $0$ at the origin, and $a^2-r^2\ge0$ at
every sampled point of $D$.</p>

<h2>Part (b): Graphing the sphere and the cylinder</h2>

<p>The solid is bounded above and below by the two spherical caps
$z=\pm\sqrt{a^2-r^2}$ over $D$ (blue in the figures) and on the side by the
cylinder wall $x^2+y^2=ax$ between them (teal). On the wall, write
$x=a\cos^2 t$, $y=a\sin t\cos t$ (so that $r=a\cos t$); the sphere equation
then gives $z^2=a^2-r^2=a^2\sin^2 t$. Hence the wall meets the sphere along
the two loops of <em>Viviani&rsquo;s curve</em>, which touch at the tangency
point $(a,0,0)$ and pinch together at the poles $(0,0,\pm a)$:</p>

<p>$$\boxed{\;(x,y,z)=\left(a\cos^2\!t,\;\frac{a}{2}\sin 2t,\;\pm a\,|\sin t|\right),
\quad -\frac{\pi}{2}\le t\le\frac{\pi}{2}.\;}$$</p>

<p>Figure 2 shows the solid of part (a) in four views: (a) the
sphere and the cylinder graphed on the same screen in a boxed graphing-device
style, with the intersection loops in red; (b) a translucent cutaway in which
the two caps and the cylinder wall can be told apart; (c) the meridian section
by the plane $y=0$, which is the half-disk $x^2+z^2\le a^2$, $x\ge0$; and (d)
the equatorial plane, where the disk $r=a\cos\theta$ (orange) is internally
tangent to the great disk $r=a$ (blue) at $(a,0)$ &mdash; the reason the
$z$-limits are valid on all of $D$.</p>

<img class="fig" style="width:760px;" alt="Same-screen graph and cutaway views" src="data:image/png;base64,%%FIG2%%">

<div class="caption">Figure 2. (a) The sphere and the cylinder on one screen,
with the Viviani intersection loops in red; (b) the boundary of the solid of
part (a): two spherical caps plus the cylinder wall; (c) the meridian section
$y=0$; (d) the equatorial disks $r=a$ and $r=a\cos\theta$.</div>

<p>Verification. The script <code>attempt/part2_step1.py</code> checks the
plotted geometry: the wall parametrization satisfies $x^2+y^2=ax$ exactly and
lies inside the closed sphere; the rim points $\left(x,y,\pm a|\sin t|\right)$
lie on the sphere (residuals below $10^{-15}$); the cap points lie on the
sphere and their rim points on the cylinder; the wall&rsquo;s $z=0$ trace
coincides with the rim circle $r=a\cos\theta$; and the intersection curve has
apices $(0,0,\pm a)$ and double point $(a,0,0)$.</p>
"""


def load_katex() -> tuple[str, str, str]:
    """Read the three local KaTeX files and escape inlined </script."""
    css = (KATEX_DIR / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (KATEX_DIR / "katex.min.js").read_text(encoding="utf-8")
    auto_js = (KATEX_DIR / "auto-render.min.js").read_text(encoding="utf-8")
    if "</style" in css:
        raise ValueError("katex-inline.css contains a literal </style")
    katex_js = katex_js.replace("</script", "<\\/script")
    auto_js = auto_js.replace("</script", "<\\/script")
    return css, katex_js, auto_js


def load_figure(png: Path, sidecar: Path) -> str:
    """Return the Base64 payload, checking the sidecar matches the PNG."""
    payload = sidecar.read_text(encoding="ascii").strip()
    reference = base64.b64encode(png.read_bytes()).decode("ascii")
    if payload != reference:
        raise ValueError(f"{sidecar.name} does not match {png.name}")
    return payload


def build_html() -> str:
    """Assemble the page by segment join (no blob placeholder substitution)."""
    css, katex_js, auto_js = load_katex()
    fig1 = load_figure(FIG1_PNG, FIG1_B64)
    fig2 = load_figure(FIG2_PNG, FIG2_B64)
    body = BODY.replace("%%FIG1%%", fig1).replace("%%FIG2%%", fig2)
    return "".join([
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>Stewart 15.8 Exercise 26 &mdash; Volume cut from a sphere by "
        "the cylinder r = a cos theta</title>\n"
        "<style>\n",
        PAGE_CSS,
        "\n",
        css,
        "\n</style>\n</head>\n<body>\n"
        '<div class="main">\n',
        body,
        "\n</div>\n"
        "<script>\n",
        katex_js,
        "\n</script>\n"
        "<script>\n",
        auto_js,
        "\n</script>\n"
        "<script>\n",
        RENDER_CALL,
        "</script>\n</body>\n</html>\n",
    ])


def verify_standalone(html: str) -> None:
    """Check the standalone-page rules on the final document."""
    lowered = html.lower()
    assert "<link" not in lowered, "found a <link> element"
    assert "<script src" not in lowered, "found a <script src=...> element"
    assert 'src="./' not in lowered, "found a relative src attribute"
    for bad in ("\r", "\f", "\0", "\x0b"):
        assert bad not in html, f"control character {bad!r} in output"
    stripped = re.sub(
        r"data:[A-Za-z0-9/+.\-]+;base64,[A-Za-z0-9+/=]+", "", html)
    urls = re.findall(r"https?://[^\s\"'<>\\)]+", stripped)
    for url in urls:
        assert url.startswith(("http://www.w3.org/", "https://www.w3.org/")), (
            f"unexpected external URL {url}")
    assert "renderMathInElement" in html
    assert 'left: "$$"' in html and 'left: "$"' in html
    assert "throwOnError: false" in html
    assert html.count("data:image/png;base64,") == 2, "figure count"
    assert html.count('<img class="fig"') == 2, "img count"


def main() -> None:
    """Build attempt.html and run the standalone checks."""
    html = build_html()
    verify_standalone(html)
    OUTPUT.write_text(html, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT} ({len(html)} chars)")
    print("standalone checks: PASS "
          "(no <link>, no <script src>, no relative src, "
          "no external URL outside KaTeX namespaces, no control characters)")


if __name__ == "__main__":
    main()
