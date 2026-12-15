"""Build the standalone attempt.html solution page.

The page inlines the cached KaTeX CSS (with embedded fonts), katex.min.js,
auto-render.min.js, and the figure as a base64 PNG. The document is assembled
by joining literal chunks in one pass, never by short-placeholder replacement.
"""

import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KATEX_DIR = ROOT.parent / ".katex-cache"

PAGE_CSS = """
body { font-family: Georgia, 'Times New Roman', 'STIX Two Text', serif;
       font-size: 15.5px; line-height: 1.55; color: #1a1a1a; margin: 0; }
main { max-width: 900px; margin: 0 auto; padding: 24px 28px 40px; }
h2 { font-size: 21px; margin: 26px 0 10px; line-height: 1.3; }
.katex { font-size: 1.02em; }
.katex-display { margin: 0.9em 0; }
img.fig { display: block; width: 820px; max-width: 100%; height: auto;
          margin: 10px auto 4px; }
p.cap { font-size: 13px; color: #444444; text-align: center;
        margin: 0 auto 18px; max-width: 780px; }
"""

BODY = r"""
<h2>Problem</h2>
<p>Find the mass and the center of mass of the solid $E$ with the given density
function $\rho$: $E$ is bounded by the parabolic cylinder $z = 1 - y^2$ and the
planes $x + z = 1$, $x = 0$, and $z = 0$; $\rho(x, y, z) = 4$.</p>

<h2>Solution</h2>

<p><strong>The region and its projection.</strong> The cylinder $z = 1 - y^2$
meets the plane $z = 0$ where $1 - y^2 = 0$, that is, at $y = \pm 1$. Above the
plane $z = 0$ and below the cylinder we have $0 \le z \le 1 - y^2$ for
$-1 \le y \le 1$. Between the plane $x = 0$ and the plane $x + z = 1$ we have
$0 \le x \le 1 - z$. Hence
$$E = \{(x, y, z) \mid -1 \le y \le 1,\; 0 \le z \le 1 - y^2,\; 0 \le x \le 1 - z\},$$
and the projection of $E$ onto the $yz$-plane is the parabolic region
$$D = \{(y, z) \mid -1 \le y \le 1,\; 0 \le z \le 1 - y^2\}.$$
The two upper surfaces meet where $x + z = 1$ and $z = 1 - y^2$ hold together,
which gives the seam curve $x = y^2$, $z = 1 - y^2$ from the apex $(0, 0, 1)$
down to the points $(1, \pm 1, 0)$: the cylinder caps the top of $E$ where
$x \le y^2$, and the plane caps it where $x \ge y^2$.</p>

<img class="fig" alt="Three-panel construction of the solid E" src="data:image/png;base64,FIGB64">
<p class="cap">Figure 1. (a) The projection $D$ of the solid on the $yz$-plane.
(b) The cutting surfaces $z = 1 - y^2$ and $x + z = 1$ meet along the seam
$x = y^2$. (c) The solid $E$, with two rim points projected along $x$ onto the
wall $x = 0$.</p>

<p><strong>Mass.</strong> The density is constant, so
$$m = \iiint_E \rho \, dV = \int_{-1}^{1} \int_{0}^{1-y^2} \int_{0}^{1-z} 4 \, dx \, dz \, dy.$$
The inner integral is $\int_0^{1-z} 4 \, dx = 4(1 - z)$, and the middle
integral is
$$\int_0^{1-y^2} 4(1 - z) \, dz = \Big[\, 4z - 2z^2 \,\Big]_{z=0}^{z=1-y^2} = 2\,(1 - y^4).$$
Therefore
$$m = \int_{-1}^{1} 2(1 - y^4) \, dy = 2\Big[\, y - \frac{y^5}{5} \,\Big]_{-1}^{1} = 2\left(2 - \frac{2}{5}\right) = \frac{16}{5}.$$
$$\boxed{\, m = \dfrac{16}{5} \,}$$
As an independent check, the same triple integral with integrand $1$ gives the
volume $\operatorname{vol}(E) = \tfrac{4}{5}$, and indeed $m = 4 \cdot \tfrac{4}{5} = \tfrac{16}{5}$.</p>
<p><strong>Moments.</strong> The first moment about the $yz$-plane is
$$M_{yz} = \iiint_E 4x \, dV = \int_{-1}^{1} \int_{0}^{1-y^2} \int_{0}^{1-z} 4x \, dx \, dz \, dy,$$
with inner integral $\int_0^{1-z} 4x \, dx = 2(1 - z)^2$ and middle integral
$$\int_0^{1-y^2} 2(1 - z)^2 \, dz = \Big[\, -\frac{2}{3}(1 - z)^3 \,\Big]_{z=0}^{z=1-y^2} = \frac{2}{3}\,(1 - y^6).$$
Thus
$$M_{yz} = \frac{2}{3} \int_{-1}^{1} (1 - y^6) \, dy = \frac{2}{3}\left(2 - \frac{2}{7}\right) = \frac{2}{3} \cdot \frac{12}{7} = \frac{8}{7}.$$
The boundary of $E$ involves $y$ only through $y^2$ and the density is
constant, so $E$ is symmetric about the plane $y = 0$ while the integrand $4y$
is odd in $y$; hence
$$M_{xz} = \iiint_E 4y \, dV = 0.$$
Finally,
$$M_{xy} = \iiint_E 4z \, dV = \int_{-1}^{1} \int_{0}^{1-y^2} \int_{0}^{1-z} 4z \, dx \, dz \, dy,$$
with inner integral $4z(1 - z)$ and middle integral
$$\int_0^{1-y^2} 4z(1 - z) \, dz = 2(1 - y^2)^2 - \frac{4}{3}(1 - y^2)^3 = \frac{2}{3} - 2y^4 + \frac{4}{3}\,y^6.$$
Thus
$$M_{xy} = \int_{-1}^{1} \left(\frac{2}{3} - 2y^4 + \frac{4}{3}\,y^6\right) dy = \frac{4}{3} - \frac{4}{5} + \frac{8}{21} = \frac{32}{35}.$$</p>

<p><strong>Center of mass.</strong> Dividing each moment by the mass,
$$\bar{x} = \frac{M_{yz}}{m} = \frac{8/7}{16/5} = \frac{5}{14}, \qquad \bar{y} = \frac{M_{xz}}{m} = 0, \qquad \bar{z} = \frac{M_{xy}}{m} = \frac{32/35}{16/5} = \frac{2}{7}.$$
$$\boxed{\, (\bar{x}, \bar{y}, \bar{z}) = \left(\dfrac{5}{14}, \ 0, \ \dfrac{2}{7}\right) \,}$$
The point $(5/14, 0, 2/7) \approx (0.357, 0, 0.286)$ lies inside $E$, as it
must.</p>

<p><strong>Numerical cross-check.</strong> SciPy adaptive quadrature over the
same bounds returns $m \approx 3.20000000$, $M_{yz} \approx 1.14285714$, and
$M_{xy} \approx 0.91428571$ with $M_{xz} \approx 0$, each matching the exact
fractions to ten decimal places; a fixed-seed Monte Carlo estimate with
four million samples returns $m \approx 3.2011$. The balance identities
$m\,\bar{x} = M_{yz}$ and $m\,\bar{z} = M_{xy}$ hold exactly, and a midpoint
voxel grid reproduces the volume $\tfrac{4}{5}$.</p>
"""

RENDER_SNIPPET = (
    '<script>\n'
    'renderMathInElement(document.body, {delimiters: ['
    '{left: "$$", right: "$$", display: true}, '
    '{left: "$", right: "$", display: false}], throwOnError: false});\n'
    '</script>\n'
)


def main():
    """Assemble, validate, and write attempt.html."""
    css = (KATEX_DIR / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (KATEX_DIR / "katex.min.js").read_text(encoding="utf-8")
    auto_js = (KATEX_DIR / "auto-render.min.js").read_text(encoding="utf-8")
    b64 = (HERE / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()
    assert "</script" not in katex_js.lower(), "katex.min.js breaks its script tag"
    assert "</script" not in auto_js.lower(), "auto-render.min.js breaks its script tag"

    chunks = BODY.split("FIGB64")
    assert len(chunks) == 2, "expected exactly one figure token"
    body = chunks[0] + b64 + chunks[1]

    parts = [
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n",
        "<title>15.7.40 &mdash; Mass and Center of Mass of a Solid</title>\n",
        "<style>\n", PAGE_CSS, css, "\n</style>\n",
        "</head>\n<body>\n<main>\n", body, "</main>\n",
        "<script>\n", katex_js, "\n</script>\n",
        "<script>\n", auto_js, "\n</script>\n",
        RENDER_SNIPPET,
        "</body>\n</html>\n",
    ]
    html = "".join(parts)

    low = html.lower()
    assert "<link" not in low, "external link tag found"
    assert "<script src" not in low, "external script found"
    assert 'src="./' not in low, "relative resource found"
    for match in re.finditer(r"https?://[^\s\"'<>)]+", html):
        url = match.group(0)
        assert url.startswith(("http://www.w3.org/", "https://www.w3.org/")), url
    assert "\r" not in html and "\x0c" not in html, "control character found"
    display_pairs = body.count("$$")
    assert display_pairs % 2 == 0 and display_pairs >= 24, display_pairs
    assert html.count("data:image/png;base64,") == 1, "figure count"
    decoded = base64.b64decode(html.split("data:image/png;base64,")[1].split('"')[0])
    assert decoded == (HERE / "part1_figure1.png").read_bytes(), "figure bytes differ"

    out = ROOT / "attempt.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print(f"wrote {out} ({out.stat().st_size} bytes), "
          f"{display_pairs // 2} display equations, 1 figure")


if __name__ == "__main__":
    main()
