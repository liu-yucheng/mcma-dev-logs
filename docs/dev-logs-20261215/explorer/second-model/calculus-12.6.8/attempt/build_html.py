"""Build the standalone attempt.html for Section 12.6, Exercise 8 (z = sin y).

Inlines the three cached KaTeX files (katex-inline.css with embedded fonts,
katex.min.js, auto-render.min.js) and the figure PNG as Base64. Uses unique
long placeholders with single-pass substitution so the minified KaTeX
JavaScript and the Base64 font blobs can never corrupt each other.

Run:  python attempt/build_html.py   (from the problem directory)
"""

import base64
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent          # .../calculus-12.6.8/attempt
ROOT = HERE.parent                                       # .../calculus-12.6.8
CACHE = ROOT.parent / ".katex-cache"                     # read-only shared cache

FIG_PATH = HERE / "part1_figure1.png"
FIG_B64_SIDECAR = HERE / "part1_figure1.b64.txt"
OUT_PATH = ROOT / "attempt.html"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Section 12.6, Exercise 8 — the surface z = sin y</title>
<style>
@@KATEX_CSS@@
html { background: #ffffff; }
body { font-family: Cambria, "Times New Roman", Georgia, serif; font-size: 15.5px;
       line-height: 1.55; color: #111111; margin: 0; }
main { max-width: 900px; margin: 0 auto; padding: 24px 28px; }
h1 { font-size: 1.22em; margin: 1.05em 0 0.45em 0; }
p { margin: 0.5em 0; }
code { font-family: Consolas, Menlo, monospace; font-size: 0.88em;
       background: #f4f4f8; padding: 1px 4px; border-radius: 3px; }
.fig img { display: block; margin: 8px auto 14px auto; width: 760px;
           height: auto; max-width: 100%; }
.fig .cap { text-align: center; font-size: 0.93em; color: #444444;
            margin: -4px 0 14px 0; }
</style>
</head>
<body>
<main>
@@BODY@@
</main>
<script>@@KATEX_JS@@</script>
<script>@@AUTO_RENDER_JS@@</script>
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

BODY = r"""<h1>Problem</h1>
<p>Stewart, <em>Calculus</em>, Section 12.6, Exercise 8: <em>describe and sketch the
surface</em>
$$z = \sin y.$$</p>

<h1>Solution</h1>

<p><strong>Step 1 — Why the equation defines a cylinder.</strong> A defining equation
that mentions only two of the three coordinates describes a <em>cylinder</em>: if a point
$(x_0, y_0, z_0)$ satisfies the equation, then so does every point of the line through
$(x_0, y_0, z_0)$ parallel to the axis of the missing coordinate, because moving along
that line changes no coordinate that the equation contains. Here $x$ is missing from
$z = \sin y$, so the surface is a cylinder whose rulings are parallel to the $x$-axis,
and the curve that generates it is the trace of the surface in the plane $x = 0$, namely
the graph of $z = \sin y$ in the $yz$-plane.</p>

<p><strong>Step 2 — The generating curve.</strong> In the $yz$-plane, $z = \sin y$ is the
familiar sine graph: amplitude $1$ and period $2\pi$, with zeros at $y = n\pi$, maxima
$z = 1$ at $y = \frac{\pi}{2} + 2\pi n$, and minima $z = -1$ at $y = \frac{3\pi}{2} + 2\pi n$
for every integer $n$. Figure 1(b) shows this curve with the three marked points
$\left(\frac{\pi}{2}, 1\right)$, $\left(-\frac{\pi}{2}, -1\right)$, and $(\pi, 0)$.</p>

<p><strong>Step 3 — The traces confirm the structure.</strong> A trace in a plane
perpendicular to the rulings, $x = k$, is again exactly $z = \sin y$: every
cross-section perpendicular to the $x$-axis repeats the generating curve, so the
surface slides the sine curve along the $x$-direction (Figure 1(c) shows the traces
in the planes $x = -\frac{3}{2}$, $0$, $\frac{3}{2}$). A trace in a plane $y = c$ is a
single horizontal line at height $\sin c$ parallel to the $x$-axis — and these lines are
precisely the rulings of the cylinder (Figure 1(d) draws six of them through the
generating curve). A trace in the horizontal plane $z = c$ is empty when $|c| > 1$,
degenerates to a single ruling when $c = \pm 1$, and otherwise consists of the two
families
$$y = \arcsin c + 2\pi n \qquad \text{or} \qquad y = \pi - \arcsin c + 2\pi n,
\qquad n \in \mathbb{Z},$$
because $\sin y = c$ has exactly one solution in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$
and one in $\left[\frac{\pi}{2}, \frac{3\pi}{2}\right]$ whenever $|c| \le 1$.</p>

<p><strong>Step 4 — The sketch.</strong> To draw the wall, sketch the sine curve in the
$yz$-plane and run a straight line through each of its points parallel to the $x$-axis.
Figure 1(a) shows the result on the patch $-2.4 \le x \le 2.4$, $-2\pi \le y \le 2\pi$: a
wavy vertical wall pinned between $z = -1$ and $z = 1$, repeating every $2\pi$ units in
the $y$-direction and extending indefinitely in the $x$-direction. The red curve in each
3D panel is the generating cross-section $x = 0$.</p>

<div class="fig">
<img src="data:image/png;base64,@@FIGURE_B64@@" alt="Four-panel construction of the cylinder z = sin y">
<div class="cap">Figure 1 — The surface $z = \sin y$: (a) the cylinder with its generating
cross-section; (b) the generating curve in the $yz$-plane; (c) identical traces in the
planes $x = -\frac{3}{2}, 0, \frac{3}{2}$; (d) rulings parallel to the $x$-axis through the
generating curve.</div>
</div>

<p><strong>Answer.</strong> The surface is a cylinder with rulings parallel to the
$x$-axis, generated by the curve $z = \sin y$ in the plane $x = 0$:</p>
$$\boxed{\text{a cylinder whose rulings are parallel to the } x \text{-axis and whose
generating curve is } z = \sin y \text{ in the plane } x = 0.}$$

<p><strong>Verification.</strong> Two scripts under <code>attempt/</code> back the
description with exact and numerical checks. <code>part1_step1.py</code> checks the
cylinder structure: SymPy confirms $z - \sin y$ is independent of $x$, that the trace in
every plane $x = k$ equals $z = \sin y$, and that the ruling
$(t, y_0, \sin y_0)$ satisfies the equation identically (its residual is $0$ and the
gradient $\nabla(z - \sin y)$ is orthogonal to the ruling direction $(1, 0, 0)$), while a
NumPy sample of $200{,}000$ points confirms the same facts numerically and shows that
displacements in $y$ or $z$ do break the equation. <code>part1_step2.py</code> verifies
the generating curve exactly ($\sin(y + 2\pi) = \sin y$, $\sin\frac{\pi}{2} = 1$,
$\sin\frac{3\pi}{2} = -1$, $\sin n\pi = 0$) and every trace family, including the empty
case $|c| > 1$ and the single ruling at $|c| = 1$. Both scripts report that all checks
passed.</p>
"""


def main() -> None:
    katex_css = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (CACHE / "katex.min.js").read_text(encoding="utf-8")
    auto_render_js = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")

    png_bytes = FIG_PATH.read_bytes()
    fig_b64 = base64.b64encode(png_bytes).decode("ascii")

    sidecar = FIG_B64_SIDECAR.read_text(encoding="ascii").strip()
    if sidecar != fig_b64:
        raise SystemExit("figure Base64 sidecar does not match the PNG bytes")

    html = (
        TEMPLATE.replace("@@KATEX_CSS@@", katex_css)
        .replace("@@KATEX_JS@@", katex_js)
        .replace("@@AUTO_RENDER_JS@@", auto_render_js)
        .replace("@@BODY@@", BODY)
        .replace("@@FIGURE_B64@@", fig_b64)   # lives inside BODY, so after it
    )

    for token in ("@@KATEX_CSS@@", "@@KATEX_JS@@", "@@AUTO_RENDER_JS@@",
                  "@@FIGURE_B64@@", "@@BODY@@"):
        if token in html:
            raise SystemExit(f"unreplaced placeholder {token}")

    # --- standalone-page checks -------------------------------------------------
    ns_free = re.sub(r"https?://www\.w3\.org/", "", html)
    if "http://" in ns_free or "https://" in ns_free:
        raise SystemExit("external URL found outside XML namespace strings")
    for bad in ("<link", "<script src", 'src="./'):
        if bad in html:
            raise SystemExit(f"forbidden markup found: {bad!r}")
    control = [ch for ch in html if ord(ch) < 32 and ch not in "\n\t"]
    if control:
        raise SystemExit(f"control characters in HTML: {[hex(ord(c)) for c in control]}")

    body = BODY
    display_eqs = re.findall(r"\$\$(.+?)\$\$", body, flags=re.S)
    rest = re.sub(r"\$\$.+?\$\$", "", body, flags=re.S)
    inline_dollars = rest.count("$")
    if inline_dollars % 2 != 0:
        raise SystemExit("odd number of inline $ delimiters in the body")
    imgs = html.count("<img ")

    print(f"display equations in body: {len(display_eqs)}")
    print(f"inline $ delimiters (even): {inline_dollars} -> "
          f"{inline_dollars // 2} inline equations")
    print(f"embedded figures: {imgs}")
    print(f"HTML size: {len(html)} chars, figure PNG: {len(png_bytes)} bytes")
    print(f"KaTeX css/js/auto-render: {len(katex_css)}/{len(katex_js)}/"
          f"{len(auto_render_js)} chars")

    OUT_PATH.write_text(html, encoding="utf-8", newline="\n")
    print(f"wrote {OUT_PATH}")


if __name__ == "__main__":
    sys.exit(main())
