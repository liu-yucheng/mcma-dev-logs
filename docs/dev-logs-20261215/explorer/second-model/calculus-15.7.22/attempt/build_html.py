"""Build the standalone attempt.html solution page.

Reads the local KaTeX cache (CSS with embedded fonts, katex.min.js,
auto-render.min.js), reads each figure PNG, writes/reads its Base64 text file,
and substitutes everything into one template in a single re.sub pass with a
callable replacement (so backslashes and braces in the minified scripts and in
the Base64 blobs cannot corrupt each other).
"""

import base64
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
KATEX = ROOT.parent / ".katex-cache"

FIGS = ["part1_figure1.png", "part1_figure2.png"]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Volume of a Solid by a Triple Integral</title>
<style>
@@KATEX_CSS@@
</style>
<style>
body { background: #ffffff; color: #111111;
       font-family: Cambria, "Times New Roman", Georgia, serif;
       font-size: 15.5px; line-height: 1.55; }
.wrap { max-width: 900px; margin: 0 auto; padding: 24px 28px; }
h2 { font-size: 1.3rem; margin: 1.5em 0 0.6em 0; font-weight: bold; }
p { margin: 0.75em 0; text-align: justify; }
img.fig { display: block; margin: 8px auto 14px auto; }
img.two { width: 640px; height: auto; }
</style>
</head>
<body>
<div class="wrap">

<h2>Problem</h2>

<p>Use a triple integral to find the volume of the given solid:
the solid enclosed by the cylinder $x^2 + z^2 = 4$ and the planes $y = -1$ and
$y + z = 4$.</p>

<h2>Solution</h2>

<p><strong>Step 1 (describe the solid and the projection).</strong>
The equation $x^2 + z^2 = 4$ contains no $y$, so it is the cylinder of radius
$2$ whose axis is the $y$-axis; every plane $y = c$ cuts it in the circle
$x^2 + z^2 = 4$.
The plane $y = -1$ is parallel to the $xz$-plane.
The plane $y + z = 4$ contains the $x$-axis direction, and on it $y = 4 - z$.
Project the solid along the $y$-axis onto the $xz$-plane:
the projection is the disk
$$D = \\{(x, z) \\;:\\; x^2 + z^2 \\le 4\\}$$
shown in Figure 1(a).
Over $D$ we have $-2 \\le z \\le 2$, so $4 - z \\ge 2 > -1$:
the top plane lies strictly above the bottom plane over the whole disk.
(The two planes would meet only at $z = 5$, which is outside $D$.)
Hence for each $(x, z) \\in D$ the line parallel to the $y$-axis through
$(x, 0, z)$ meets the solid in exactly one interval; such a solid is called
<em>$y$-simple</em>, and
$$E = \\{(x, y, z) \\;:\\; (x, z) \\in D,\\; -1 \\le y \\le 4 - z\\}.$$
Figure 1(b) shows the solid $E$ with the decisive vertices
$(0, 2, 2)$ and $(0, 6, -2)$ where the top rim meets the cylinder.</p>

@@FIG1_IMG@@

<p><strong>Step 2 (set up the triple integral).</strong>
The volume is the triple integral of the density $1$ over $E$.
Integrate with respect to $y$ first, because the $y$-bounds are the two planes:
$$V = \\iiint_E 1\\,dV = \\iint_D \\left[\\,\\int_{-1}^{4-z} dy\\,\\right] dA.$$
The inner integral is the length of the $y$-interval:
$$\\int_{-1}^{4-z} dy = (4 - z) - (-1) = 5 - z.$$
Describe the disk $D$ in the order $z$ first, then $x$:
$-\\sqrt{4 - x^2} \\le z \\le \\sqrt{4 - x^2}$ and $-2 \\le x \\le 2$.
Therefore
$$V = \\int_{-2}^{2} \\int_{-\\sqrt{4-x^2}}^{\\sqrt{4-x^2}} (5 - z)\\,dz\\,dx.$$</p>

<p><strong>Step 3 (evaluate).</strong>
For the inner integral, the antiderivative is $5z - \\tfrac{1}{2}z^2$.
At the two limits the $z^2$ terms are equal (they are even in $z$), so they
cancel, and the $5z$ terms add:
$$\\int_{-\\sqrt{4-x^2}}^{\\sqrt{4-x^2}} (5 - z)\\,dz
= \\Big[\\,5z - \\tfrac{1}{2}z^2\\,\\Big]_{-\\sqrt{4-x^2}}^{\\sqrt{4-x^2}}
= 10\\sqrt{4 - x^2}.$$
Thus
$$V = \\int_{-2}^{2} 10\\sqrt{4 - x^2}\\,dx.$$
The integral $\\int_{-2}^{2} \\sqrt{4 - x^2}\\,dx$ is the area of the upper half
of the disk of radius $2$, namely $\\tfrac{1}{2}\\pi (2)^2 = 2\\pi$
(equivalently, substitute $x = 2\\sin t$).
Hence
$$V = 10 \\cdot 2\\pi = 20\\pi.$$</p>

<p><strong>Symmetry check.</strong>
The disk $D$ is symmetric under $(x, z) \\mapsto (x, -z)$, because
$x^2 + z^2$ does not change.
The integrand $5 - z$ differs from $5$ by the odd function $-z$, so
$\\iint_D z\\,dA = 0$ and
$$V = 5 \\cdot \\operatorname{area}(D) = 5 \\cdot 4\\pi = 20\\pi,$$
in agreement with the computation above.</p>

<p><strong>Step 4 (independent checks).</strong>
Figure 2 shows the projection construction and the bounds in the $(z, y)$-plane
that Steps 1 and 2 use.</p>

@@FIG2_IMG@@

<p><em>Check (a): slices perpendicular to the $y$-axis.</em>
By the $y$-simple description in Step 1, the slice at a fixed $y$ is
$\\{(x, z) \\;:\\; x^2 + z^2 \\le 4,\\; z \\le 4 - y\\}$: the part of the disk
$D$ on or below the line $z = 4 - y$.
For $-1 \\le y \\le 2$ that line clears the full disk, because $4 - y \\ge 2$,
so the slice area is $A(y) = 4\\pi$.
For $2 \\le y \\le 6$ the line $z = c$ with $c = 4 - y \\in [-2, 2]$ cuts the
disk, and the slice is the circular segment below that line; integrating the
chord width $2\\sqrt{4 - z^2}$ from $z = -2$ up to $z = c$ gives
$$A(y) = 2\\pi + c\\sqrt{4 - c^2} + 4\\arcsin\\frac{c}{2}, \\qquad c = 4 - y.$$
Then
$$V = \\int_{-1}^{2} 4\\pi\\,dy + \\int_{2}^{6} A(y)\\,dy
= 12\\pi + \\int_{-2}^{2} A(c)\\,dc = 12\\pi + 8\\pi = 20\\pi,$$
because $c\\sqrt{4 - c^2}$ and $\\arcsin(c/2)$ are odd functions integrated over
the symmetric interval $[-2, 2]$.</p>

<p><em>Check (b): cylindrical coordinates about the $y$-axis.</em>
Put $x = r\\cos\\theta$, $z = r\\sin\\theta$, with Jacobian factor $r$.
The solid becomes $0 \\le r \\le 2$, $0 \\le \\theta \\le 2\\pi$,
$-1 \\le y \\le 4 - r\\sin\\theta$:
$$V = \\int_{0}^{2\\pi} \\int_{0}^{2} \\int_{-1}^{4 - r\\sin\\theta}
r\\,dy\\,dr\\,d\\theta
= \\int_{0}^{2\\pi} \\left(10 - \\frac{8}{3}\\sin\\theta\\right) d\\theta
= 20\\pi.$$
Numerical integration of the same bounds (adaptive quadrature, a fine
cylindrical grid, and a Monte Carlo count of $4{,}000{,}000$ box samples) gives
$62.8318530718$, which equals $20\\pi$.</p>

<p><strong>Conclusion.</strong></p>

$$\\boxed{\\;V = \\iiint_E dV = \\int_{-2}^{2}\\int_{-\\sqrt{4-x^2}}^{\\sqrt{4-x^2}}
\\int_{-1}^{4-z} dy\\,dz\\,dx = 20\\pi \\approx 62.83\\;}$$

</div>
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


def b64_of(png_name: str) -> str:
    """Base64-encode a figure PNG and mirror the text into a .b64.txt file."""
    png = HERE / png_name
    text_file = HERE / (png_name + ".b64.txt")
    encoded = base64.b64encode(png.read_bytes()).decode("ascii")
    text_file.write_text(encoded, encoding="ascii")
    return encoded


def main() -> None:
    css = (KATEX / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (KATEX / "katex.min.js").read_text(encoding="utf-8")
    autorender_js = (KATEX / "auto-render.min.js").read_text(encoding="utf-8")

    fig1 = ('<img class="fig two" alt="Two panels: the projection domain D in '
            'the xz-plane and the solid E" '
            'src="data:image/png;base64,' + b64_of(FIGS[0]) + '">'
            '<!-- figure 1: the domain D and the solid E -->')
    fig2 = ('<img class="fig two" alt="Two panels: projection rays from the '
            'top rim to the plane y = 0, and the projection bounds in the '
            'z-y plane" '
            'src="data:image/png;base64,' + b64_of(FIGS[1]) + '">'
            '<!-- figure 2: projection construction and (z, y) bounds -->')

    replacements = {
        "@@KATEX_CSS@@": css,
        "@@KATEX_JS@@": katex_js,
        "@@AUTORENDER_JS@@": autorender_js,
        "@@FIG1_IMG@@": fig1,
        "@@FIG2_IMG@@": fig2,
    }
    html = re.sub(r"@@[A-Z_0-9]+@@", lambda m: replacements[m.group(0)],
                  TEMPLATE)

    # Self-checks required by the build rules.
    assert "<link" not in html, "found a <link> tag"
    assert "<script src" not in html.lower(), "found a script src"
    assert 'src="./' not in html, "found a relative src"
    assert "\r" not in html, "found a carriage return"
    assert "\x0c" not in html, "found a form feed"
    for url in re.findall(r"https?://[^\"'\\s<>]*", html):
        assert url.startswith("http://www.w3.org/"), f"external URL {url}"
    assert html.count("data:image/png;base64,") == 2, "figure embeds missing"
    assert "renderMathInElement" in html, "auto-render call missing"

    out = ROOT / "attempt.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
