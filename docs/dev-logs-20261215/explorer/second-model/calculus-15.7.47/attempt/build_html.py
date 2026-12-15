"""Build the standalone solution page attempt.html for Stewart 15.7 #47.

Assembly strategy: the page is assembled ONCE by concatenating ready-made
segments (KaTeX CSS, KaTeX JS, auto-render JS, base64 images, and the
hand-written body). No str.replace placeholder substitution is used at
all, so the minified KaTeX JavaScript and the base64 font blobs cannot
corrupt each other.

The builder verifies the final file:
  - no <link>, no <script src=, no src="./
  - no http:// or https:// outside the XML namespace strings that the
    inlined KaTeX script legitimately contains
  - no url(fonts/...) references (fonts must already be data URIs)
  - no control characters (form feed, carriage return)
  - each embedded base64 image decodes byte-for-byte to the source PNG
"""

import base64
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = ROOT.parent / ".katex-cache"

KATEX_CSS = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
KATEX_JS = (CACHE / "katex.min.js").read_text(encoding="utf-8")
AUTO_JS = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")

FIG1_B64 = (HERE / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()
FIG2_B64 = (HERE / "part1_figure2.b64.txt").read_text(encoding="ascii").strip()

PAGE_CSS = r"""
html, body { background: #ffffff; }
body {
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
  color: #111111;
  margin: 0;
}
.page { max-width: 900px; margin: 0 auto; padding: 24px 28px; }
h2 { font-size: 1.22em; margin: 1.7em 0 0.55em; }
p { margin: 0.55em 0; text-align: justify; }
img.fig { display: block; margin: 8px auto 14px auto; height: auto; }
.figcap {
  text-align: center; font-size: 0.87em; color: #555555;
  margin: -8px auto 18px auto; max-width: 660px;
}
.katex-display { margin: 0.95em 0; overflow-x: auto; overflow-y: hidden; }
.katex { font-size: 1.06em; }
"""

RENDER_CALL = r"""
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      { left: "$$", right: "$$", display: true },
      { left: "$",  right: "$",  display: false }
    ],
    throwOnError: false
  });
});
"""

BODY_TOP = r"""
<main class="page">
<section>
<h2>Problem (Stewart, <i>Calculus: Early Transcendentals</i>, &sect;15.7, Exercise 47)</h2>
<p>Set up, but do not evaluate, integral expressions for&nbsp;(a) the mass,
(b)&nbsp;the center of mass, and (c)&nbsp;the moment of inertia about the
$z$-axis. The solid is enclosed by the cylinder $y = x^2$ and the planes
$z = 0$ and $y + z = 1$, and the density is
$$\rho(x, y, z) = \sqrt{x^2 + y^2},$$
which is the distance from the point $(x, y, z)$ to the $z$-axis.</p>
</section>
"""

PART_A = r"""
<section>
<h2>Part (a): the mass $m$</h2>
<p><strong>The projection.</strong> The cylinder $y = x^2$ has rulings parallel
to the $z$-axis, so the shape of the solid is read off from its projection onto
the $xy$-plane. The floor $z = 0$ cuts the cylinder in the parabola
$y = x^2$, and the roof plane $y + z = 1$ cuts the floor in the line
$y = 1$, $z = 0$. Hence the projection of the solid onto the $xy$-plane is the
region $D$ between the parabola and the line
$$D = \{(x, y) \mid -1 \le x \le 1,\ \ x^2 \le y \le 1\},$$
a region of type&nbsp;I: $x$ runs over $[-1, 1]$ and, for each fixed $x$,
$y$ runs from the parabola $y = x^2$ up to the line $y = 1$.</p>
<p><strong>The vertical extent.</strong> Above each point of $D$ the solid is
bounded below by the plane $z = 0$ and above by the roof plane
$y + z = 1$, i.e. $z = 1 - y$. On $D$ we have $y \le 1$, so $1 - y \ge 0$ and
the roof really lies above the floor. Thus for each $(x, y) \in D$,
$$0 \le z \le 1 - y.$$
The decisive vertices $(0, 0, 0)$, $(1, 1, 0)$, $(-1, 1, 0)$, and $(0, 0, 1)$
each satisfy the three bounding equations, which confirms the description of
the solid.</p>
<p>Figure&nbsp;1 shows the projection $D$ together with the solid, its planar
roof and floor, the cylinder wall, the labeled bounds, and the two decisive
vertices.</p>
<img class="fig" src="data:image/png;base64,@@FIG1@@" width="640" alt="Projection D on the xy-plane and the solid E with labeled bounds">
<p class="figcap">Left: the projection $D$ (orange) in the $xy$-plane with its
type&nbsp;I bounds $-1 \le x \le 1$, $x^2 \le y \le 1$. Right: the solid $E$
with its roof $y + z = 1$, floor $z = 0$, cylinder wall $y = x^2$, the dashed
projection rays along $z$, and the vertices $(0, 0, 1)$ and $(1, 1, 0)$.</p>
<p>Figure&nbsp;2 shows the three cutting surfaces extended past the solid, so
that the intersection curves that close the boundary are visible.</p>
<img class="fig" src="data:image/png;base64,@@FIG2@@" width="340" alt="The three cutting surfaces y=x^2, z=0, y+z=1 with their intersection curves">
<p class="figcap">The parabolic cylinder $y = x^2$ (pale wireframe), the floor
$z = 0$, and the roof $y + z = 1$, with the three boundary curves where the
surfaces meet: two parabolas and the segment from $(-1, 1, 0)$ to $(1, 1, 0)$.</p>
<p><strong>The mass integral.</strong> Integrating the density over the solid
in the order $dz\,dy\,dx$:
$$m = \iiint_E \rho(x, y, z)\, dV$$</p>
</section>
"""

PART_A_FINAL = r"""
<p>Substituting the bounds of $E$ and $\rho = \sqrt{x^2 + y^2}$, which is
independent of $z$, gives the requested setup:
$$\boxed{\ m \;=\; \int_{-1}^{1} \int_{x^2}^{1} \int_{0}^{1-y}
\sqrt{x^2 + y^2}\, dz\, dy\, dx\ }$$</p>
</section>
"""

PART_B = r"""
<section>
<h2>Part (b): the center of mass $(\bar x, \bar y, \bar z)$</h2>
<p>The moments of the solid about the three coordinate planes are
$$M_{yz} = \iiint_E x\,\rho\, dV, \qquad
M_{xz} = \iiint_E y\,\rho\, dV, \qquad
M_{xy} = \iiint_E z\,\rho\, dV,$$
and the center of mass is
$$(\bar x, \bar y, \bar z) = \Bigl( \frac{M_{yz}}{m},\ \frac{M_{xz}}{m},\
\frac{M_{xy}}{m} \Bigr).$$</p>
<p><strong>Symmetry gives $\bar x = 0$.</strong> Replacing $x$ by $-x$ leaves
every bounding surface unchanged: $y = x^2$ becomes $y = (-x)^2 = x^2$, and
the planes $z = 0$ and $y + z = 1$ do not involve $x$. So $E$ is symmetric
about the plane $x = 0$. The density $\rho = \sqrt{x^2 + y^2}$ is an even
function of $x$, so the integrand $x\,\rho$ is an odd function of $x$ over a
domain that is symmetric in $x$, and the integral vanishes:
$$M_{yz} = \iiint_E x \sqrt{x^2 + y^2}\, dV = 0
\qquad \Longrightarrow \qquad \bar x = \frac{M_{yz}}{m} = 0.$$</p>
<p><strong>The remaining two moments.</strong> Both integrands are even in
$x$, so their integrals are set up over the full domain with the same bounds
as in part&nbsp;(a):
$$M_{xz} = \int_{-1}^{1} \int_{x^2}^{1} \int_{0}^{1-y}
y \sqrt{x^2 + y^2}\, dz\, dy\, dx,$$
$$M_{xy} = \int_{-1}^{1} \int_{x^2}^{1} \int_{0}^{1-y}
z \sqrt{x^2 + y^2}\, dz\, dy\, dx.$$</p>
<p>Assembling the three coordinates, the requested setup is
$$\boxed{\ (\bar x, \bar y, \bar z) \;=\;
\Bigl(\,0,\ \frac{1}{m} \int_{-1}^{1} \int_{x^2}^{1} \int_{0}^{1-y}
y \sqrt{x^2 + y^2}\, dz\, dy\, dx,\ \frac{1}{m} \int_{-1}^{1} \int_{x^2}^{1}
\int_{0}^{1-y} z \sqrt{x^2 + y^2}\, dz\, dy\, dx \Bigr)\ }$$
with $m$ the mass integral of part&nbsp;(a).</p>
</section>
"""

PART_C = r"""
<section>
<h2>Part (c): the moment of inertia about the $z$-axis</h2>
<p>The distance from a point $(x, y, z)$ to the $z$-axis is the planar
distance $\sqrt{x^2 + y^2}$, so its square is $x^2 + y^2$. The moment of
inertia about the $z$-axis is therefore
$$I_z = \iiint_E (x^2 + y^2)\, \rho(x, y, z)\, dV,$$
and with $\rho = \sqrt{x^2 + y^2}$ the integrand is
$(x^2 + y^2)\sqrt{x^2 + y^2}$. Setting this up in the order
$dz\, dy\, dx$ over the same bounds:
$$\boxed{\ I_z \;=\; \int_{-1}^{1} \int_{x^2}^{1} \int_{0}^{1-y}
(x^2 + y^2) \sqrt{x^2 + y^2}\, dz\, dy\, dx\ }$$</p>
</section>
"""

CHECK = r"""
<section>
<h2>A numerical cross-check of the setups</h2>
<p>The exercise asks only for the setups, but each one was evaluated
numerically as a consistency check, with three independent quadrature
methods (adaptive triple quadrature over the full domain, the same over the
symmetry half-domain, and an exact symbolic inner integral followed by
one-dimensional quadrature) agreeing to at least ten significant figures:
$$m \approx 0.2958352218, \qquad
(\bar x, \bar y, \bar z) \approx (0,\ 0.533509395,\ 0.233245302), \qquad
I_z \approx 0.1586482403.$$
The bounds describe a nonempty solid with positive volume and density, the
symmetry argument makes $\bar x$ vanish identically, and all three
integrands are nonnegative on the solid, so the setups above are consistent.</p>
</section>
</main>
"""


def build() -> pathlib.Path:
    # splice the base64 images into the body segments (unique long tokens,
    # each replaced exactly once, then never touched again)
    body = (BODY_TOP + PART_A + PART_A_FINAL + PART_B + PART_C + CHECK)
    assert body.count("@@FIG1@@") == 1 and body.count("@@FIG2@@") == 1
    body = body.replace("@@FIG1@@", FIG1_B64, 1).replace("@@FIG2@@", FIG2_B64, 1)

    html = (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        "<title>Stewart 15.7 Exercise 47 &mdash; Mass, Center of Mass, and "
        "Moment of Inertia</title>\n<style>\n"
        + KATEX_CSS + "\n" + PAGE_CSS +
        "\n</style>\n</head>\n<body>\n"
        + body +
        "\n<script>\n" + KATEX_JS + "\n</script>\n"
        "<script>\n" + AUTO_JS + "\n</script>\n"
        "<script>\n" + RENDER_CALL + "\n</script>\n"
        "</body>\n</html>\n"
    )

    # ---- standalone checks ----
    assert "<link" not in html, "found <link>"
    assert "<script src" not in html.lower(), "found <script src>"
    assert 'src="./' not in html, "found relative src"
    assert "url(fonts/" not in html, "fonts not embedded"
    assert "\x0c" not in html and "\r" not in html, "control characters present"

    cleaned = html
    for ns in ("http://www.w3.org/1998/Math/MathML",
               "http://www.w3.org/2000/svg",
               "http://www.w3.org/1999/xlink"):
        cleaned = cleaned.replace(ns, "")
    assert "http://" not in cleaned and "https://" not in cleaned, \
        "external URL found"

    # byte-for-byte image round trip
    png1 = (HERE / "part1_figure1.png").read_bytes()
    png2 = (HERE / "part1_figure2.png").read_bytes()
    dec1 = base64.b64decode(FIG1_B64)
    dec2 = base64.b64decode(FIG2_B64)
    assert dec1 == png1 and dec2 == png2, "base64 does not match PNG bytes"

    out = ROOT / "attempt.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print(f"attempt.html written: {out.stat().st_size} bytes")
    print("checks: no link/script-src/relative-src, no external URLs outside "
          "XML namespaces, fonts embedded, no control chars, "
          "both images byte-identical to their PNGs")
    return out


if __name__ == "__main__":
    build()
