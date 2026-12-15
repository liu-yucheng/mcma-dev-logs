"""Build the standalone solution page attempt.html.

The script inlines the local KaTeX CSS (with all fonts embedded as data URIs),
the KaTeX scripts, and the Base64 figure payload into one template, then runs
integrity checks on the written file. Substitution is a single regex pass over
the template, so inserted content can never corrupt a later placeholder.
"""

import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = ROOT.parent / ".katex-cache"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Stewart 12.6 #35 - Reduce, classify, and sketch a cone</title>
<style>
@@KATEX_CSS@@
html { background: #ffffff; }
body {
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
  color: #111111;
  margin: 0;
  padding: 0;
}
main { max-width: 900px; margin: 0 auto; padding: 24px 28px; }
h2 { font-size: 1.18em; margin: 26px 0 8px 0; }
p { margin: 8px 0; }
img.figure-composite {
  display: block;
  margin: 8px auto 14px auto;
  width: 780px;
  height: auto;
  max-width: 100%;
}
p.caption {
  text-align: center;
  font-size: 0.92em;
  color: #333333;
  max-width: 820px;
  margin: 0 auto 18px auto;
}
.katex-display { margin: 14px 0; overflow-x: auto; overflow-y: hidden; }
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>Reduce the equation
$$x^2 - y^2 + z^2 - 4x - 2y - 2z + 4 = 0$$
to one of the standard forms, classify the surface, and sketch it.</p>

<h2>Step 1: Complete the square in each variable</h2>
<p>Group the terms that share a variable. The quadratic part is
$-y^2$, so the $y$-terms carry a minus sign:</p>
$$\bigl(x^2 - 4x\bigr) - \bigl(y^2 + 2y\bigr) + \bigl(z^2 - 2z\bigr) + 4 = 0.$$
<p>Complete the square in each group:</p>
$$x^2 - 4x = (x-2)^2 - 4, \qquad
y^2 + 2y = (y+1)^2 - 1, \qquad
z^2 - 2z = (z-1)^2 - 1.$$
<p>Substitute these three expressions:</p>
$$(x-2)^2 - 4 \;-\; \bigl[(y+1)^2 - 1\bigr] \;+\; (z-1)^2 - 1 + 4 = 0.$$
<p>The constants combine to $-4 + 1 - 1 + 4 = 0$ and cancel:</p>
$$(x-2)^2 - (y+1)^2 + (z-1)^2 = 0.$$
<p>Completing the square adds and subtracts the same constant inside each
group. It changes the form of the equation and not the set of points that
satisfies it, so this equation describes exactly the same surface as the
original one.</p>

<h2>Step 2: Standard form and classification</h2>
<p>Move the $y$-group to the other side:</p>
$$\boxed{\; (y+1)^2 = (x-2)^2 + (z-1)^2 \;}$$
<p>This is one of the standard forms of a cone. Introduce the shifted
coordinates $u = x - 2$, $v = y + 1$, $w = z - 1$. The equation becomes
$v^2 = u^2 + w^2$. The variable isolated on the left gives the axis
direction, so the axis is the line $x = 2$, $z = 1$, parallel to the
$y$-axis. A plane $v = k$ cuts the surface in the circle
$u^2 + w^2 = k^2$, so the semiaxes satisfy $a = b$ and the cone is
circular. The radius $|k|$ equals the distance $|k|$ from the vertex plane,
so the generators make a $45^{\circ}$ angle with the axis. The surface has
two nappes, $v \geq 0$ and $v \leq 0$, that meet at the single point
$u = v = w = 0$, that is, at $V(2, -1, 1)$:</p>
$$\boxed{\begin{gathered}
\text{A circular cone with vertex } V(2,\,-1,\,1),\\
\text{axis } x = 2,\; z = 1 \text{ (parallel to the } y\text{-axis)},\\
\text{two nappes opening in the } \pm y \text{ directions, semi-vertical angle } 45^{\circ}.
\end{gathered}}$$

<h2>Step 3: Traces in the coordinate planes</h2>
<p>Set one coordinate constant at a time. Each trace exposes one feature of
the sketch.</p>
<p><strong>Plane $y = k$.</strong> Substitution gives
$(x-2)^2 + (z-1)^2 = (k+1)^2$: a circle with center $(2, k, 1)$ and radius
$|k+1|$. At $k = -1$ the radius is $0$ and the trace degenerates to the
vertex. The radius grows in proportion to the distance from the vertex,
which is the signature of straight generators at a constant angle.</p>
<p><strong>Plane $x = 2$.</strong> Substitution gives
$(y+1)^2 = (z-1)^2$, that is, $z - 1 = \pm(y+1)$: two lines through the
vertex in the plane $x = 2$.</p>
<p><strong>Plane $z = 1$.</strong> Substitution gives
$(y+1)^2 = (x-2)^2$, that is, $x - 2 = \pm(y+1)$: two lines through the
vertex in the plane $z = 1$.</p>
$$\boxed{\begin{gathered}
y = k:\;\; (x-2)^2 + (z-1)^2 = (k+1)^2 \quad \text{(circle, radius } |k+1|\text{)},\\
x = 2:\;\; z - 1 = \pm\,(y+1), \qquad
z = 1:\;\; x - 2 = \pm\,(y+1).
\end{gathered}}$$

<h2>Step 4: Sketch</h2>
<p>Draw the axis $x = 2$, $z = 1$ and mark the vertex $V(2, -1, 1)$. In the
planes $x = 2$ and $z = 1$ draw the four lines
$z - 1 = \pm(y+1)$ and $x - 2 = \pm(y+1)$; each makes a $45^{\circ}$ angle
with the axis and is a generator of the surface. At level $y = k$ the
generators end on the circle of radius $|k+1|$ centered on the axis. The
two nappes open in the $+y$ and $-y$ directions. Figure 1 shows the
surface and its generators.</p>
<img class="figure-composite" alt="Four-panel composite: filled cone, section lines, trace circles, and rulings"
src="data:image/png;base64,@@FIG1_B64@@">
<p class="caption">Figure 1. The cone $(y+1)^2 = (x-2)^2 + (z-1)^2$.
(a) The filled surface with vertex $V(2,-1,1)$ and its dashed symmetry
axis. (b) The section in the plane $x = 2$: the two generator lines
$z - 1 = \pm(y+1)$ meet at $V$. (c) The horizontal trace circles
$y = -2, 0, 1, 2$ with radii $1, 1, 2, 3$ centered on the axis; the
degenerate trace $y = -1$ is the vertex. (d) A sample of the straight
generators through the vertex; the thicker ones lie in the planes
$x = 2$ and $z = 1$.</p>

<h2>Checks</h2>
<p>A SymPy check re-expands the completed-square form and confirms that it
equals the original left-hand side identically. A NumPy/SciPy check samples
$200{,}000$ points on the plotted surface and every highlighted curve; the
largest residual of the original equation is about $1.4 \times 10^{-14}$.
The measured radii of the plotted trace circles equal $|k+1|$ at every
level, and the generator directions form a $45^{\circ}$ angle with the
axis.</p>
</main>
<script>@@KATEX_JS@@</script>
<script>@@AUTO_JS@@</script>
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

REPLACEMENTS = {
    "@@KATEX_CSS@@": (CACHE / "katex-inline.css").read_text(encoding="utf-8"),
    "@@KATEX_JS@@": (CACHE / "katex.min.js").read_text(encoding="utf-8"),
    "@@AUTO_JS@@": (CACHE / "auto-render.min.js").read_text(encoding="utf-8"),
    "@@FIG1_B64@@": (HERE / "part1_figure1.b64.txt").read_text(encoding="ascii").strip(),
}


def assemble(template: str, replacements: dict) -> str:
    """Replace every @@MARKER@@ in one pass over the template.

    re.sub scans the original template only; the inserted KaTeX payloads are
    never rescanned, so their content cannot corrupt any placeholder.
    """
    pattern = re.compile("|".join(re.escape(marker) for marker in replacements))
    found = pattern.findall(template)
    if sorted(found) != sorted(replacements):
        raise ValueError(f"marker mismatch: {sorted(found)} vs {sorted(replacements)}")
    return pattern.sub(lambda match: replacements[match.group(0)], template)


def verify(html: str) -> dict:
    """Run the standalone-page integrity checks and return count statistics."""
    assert "<link" not in html, "found a <link> tag"
    assert "<script src" not in html.lower(), "found a script src reference"
    assert 'src="./' not in html, "found a relative src reference"
    assert "\r" not in html, "found a carriage return"
    assert "\x0c" not in html, "found a form feed"
    for url in re.findall(r"https?://[^\s\"'<>\\)]+", html):
        assert url.startswith("http://www.w3.org/"), f"external URL: {url}"
    match = re.search(r'src="data:image/png;base64,([A-Za-z0-9+/=]+)"', html)
    assert match, "figure payload missing"
    decoded = base64.b64decode(match.group(1))
    png_bytes = (HERE / "part1_figure1.png").read_bytes()
    assert decoded == png_bytes, "embedded PNG differs from attempt/part1_figure1.png"
    main_text = html.split("<main>", 1)[1].split("</main>", 1)[0]
    display_equations = main_text.count("$$") // 2
    inline_equations = (main_text.replace("$$", "").count("$")) // 2
    figures = html.count("data:image/png;base64,")
    assert "renderMathInElement" in html
    assert html.index("katex") < html.index("renderMathInElement")
    return {"display": display_equations, "inline": inline_equations, "figures": figures}


def main() -> None:
    """Assemble the page, verify it, and write it next to the attempt folder."""
    html = assemble(TEMPLATE, REPLACEMENTS)
    stats = verify(html)
    target = ROOT / "attempt.html"
    target.write_text(html, encoding="utf-8", newline="\n")
    size_kb = target.stat().st_size / 1024
    print(f"wrote {target} ({size_kb:.0f} KiB)")
    print(f"plan counts: display equations {stats['display']}, "
          f"inline equations {stats['inline']}, figures {stats['figures']}")


if __name__ == "__main__":
    main()
