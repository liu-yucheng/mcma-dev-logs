"""Build the standalone solution page attempt.html for problem 12.6.19.

The script inlines the cached KaTeX stylesheet (fonts embedded as Base64),
katex.min.js, and auto-render.min.js, embeds the composite figure as a Base64
data URI, and writes the single-file page to the problem directory root.
Every substitution uses one unique long placeholder replaced exactly once, so
the minified KaTeX payload can never corrupt another placeholder.
"""

import re


KATEX_DIR = "D:/Program-Files/MCMA-Toolchain/dev-logs/.raw_data/dev-logs-20261215/dsh-glm-workspace-20261215-3/.katex-cache"
OUTPUT_PATH = "attempt.html"


def read_text(path: str) -> str:
    """Read a UTF-8 text file."""
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def read_figure_base64() -> str:
    """Read the Base64 text of the composite figure."""
    return read_text("attempt/part1_figure1.b64.txt").strip()


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Calculus 12.6 Exercise 19 — traces and identification of y = z^2 - x^2</title>
<style>
@@KATEX_CSS@@
</style>
<style>
html { background: #ffffff; }
body { font-family: Cambria, "Times New Roman", Georgia, serif; font-size: 15.5px;
       line-height: 1.55; color: #111111; margin: 0; }
main { max-width: 900px; margin: 0 auto; padding: 26px 30px 40px 30px; }
h1 { font-size: 21px; font-weight: 600; text-align: center; margin: 6px 0 20px 0; }
.problem { border: 1px solid #c9c9d2; background: #f7f7fa; padding: 10px 18px;
           margin: 16px 0 18px 0; }
p { margin: 10px 0; text-align: justify; }
.lead { font-weight: 600; }
img.figure { display: block; margin: 10px auto 14px auto; width: 780px; max-width: 100%; }
.final { text-align: center; margin: 18px 0 8px 0; }
.note { color: #333333; }
</style>
</head>
<body>
<main>
<h1>Calculus, Early Transcendentals — Section 12.6, Exercise 19</h1>

<div class="problem">
<p><span class="lead">Problem.</span> Use traces to sketch and identify the surface.</p>
<p style="text-align:center;">$$y = z^2 - x^2$$</p>
</div>

<p><span class="lead">Setting up.</span> The surface is the graph of $f(x, z) = z^2 - x^2$,
so it is defined for every $(x, z)$ in the plane and has no domain restrictions.
A quadric surface is identified by its traces: the curves in which the surface meets
planes parallel to the coordinate planes. There are three trace families to examine.</p>

<p><span class="lead">Horizontal traces.</span> Set $y = k$ and substitute into the equation.
The trace in the plane $y = k$ satisfies</p>
<p style="text-align:center;">$$z^2 - x^2 = k.$$</p>
<p>For $k > 0$ this is</p>
<p style="text-align:center;">$$\\frac{z^2}{k} - \\frac{x^2}{k} = 1,$$</p>
<p>a hyperbola with transverse axis along $z$, transverse semiaxis $\\sqrt{k}$, and branches
that open toward $\\pm z$. For $k = 0$ the equation becomes $z^2 = x^2$, so the trace is the
pair of lines $z = x$ and $z = -x$ through the origin. For $k < 0$ the equation is</p>
<p style="text-align:center;">$$\\frac{x^2}{-k} - \\frac{z^2}{-k} = 1,$$</p>
<p>a hyperbola with transverse axis along $x$, transverse semiaxis $\\sqrt{-k}$, and branches
that open toward $\\pm x$. The horizontal trace therefore switches its opening direction as
$k$ passes through $0$, and it degenerates to two crossing lines exactly at $k = 0$.</p>

<p><span class="lead">Traces in the vertical planes $x = k$.</span> Substitute $x = k$ into
the equation. The trace in the plane $x = k$ is</p>
<p style="text-align:center;">$$y = z^2 - k^2.$$</p>
<p>This is a parabola in the vertical plane $x = k$. It opens in the $+y$ direction for every
$k$, because $y$ grows like $z^2$, and its vertex sits at the point $(k, -k^2, 0)$. The
section in the plane $x = 0$ is the parabola $y = z^2$.</p>

<p><span class="lead">Traces in the vertical planes $z = k$.</span> Substitute $z = k$. The
trace in the plane $z = k$ is</p>
<p style="text-align:center;">$$y = k^2 - x^2.$$</p>
<p>This is again a parabola, but now it opens in the $-y$ direction for every $k$, and its
vertex sits at the point $(0, k^2, k)$. The section in the plane $z = 0$ is the parabola
$y = -x^2$.</p>

<p><span class="lead">The sketch.</span> The composite figure below assembles the evidence.
Panel (a) shows the pale wireframe of the surface with its three representative traces: the
teal pair of lines $z = \\pm x$ in the plane $y = 0$, the red parabola $y = z^2$ in the plane
$x = 0$, and the blue parabola $y = -x^2$ in the plane $z = 0$; it answers what the whole
surface looks like. Panel (b) plots the horizontal trace family $z^2 - x^2 = k$ for
$k = -2, -1, 0, 1, 2$ in the $xz$-plane with equal aspect; it answers how the horizontal
trace switches its opening at $k = 0$. Panel (c) stacks the horizontal hyperbola traces at
$y = \\pm 1, \\pm 2$ on the wireframe; it answers how that family builds the saddle in space.
Panel (d) draws the two signed vertical sections inside their translucent planes; it answers
which directions rise and which fall.</p>

<img class="figure" alt="Trace analysis of the surface y = z^2 - x^2"
     src="data:image/png;base64,@@FIGURE_B64@@">

<p><span class="lead">Identification.</span> The vertical planes cut the surface in
parabolas that open in opposite $y$-directions, while the horizontal planes cut it in
hyperbolas whose transverse axis turns from $z$ to $x$ when $k$ changes sign. A quadric
with exactly this trace pattern is a hyperbolic paraboloid. In standard form,</p>
<p style="text-align:center;">$$\\frac{y}{1} = \\frac{z^2}{1^2} - \\frac{x^2}{1^2},$$</p>
<p>the linear variable is $y$, so the symmetry axis is the $y$-axis and the saddle point is
the origin. Along the $z$-direction the surface rises, and along the $x$-direction it falls.</p>

<p><span class="lead">Verification.</span> A SymPy check derives each trace equation,
factors $z^2 - x^2 = (z - x)(z + x)$, and classifies the quadric exactly: the quadratic part
has eigenvalues $-1, 0, 1$, and the linear part $y$ lies along the null direction, the
signature of a hyperbolic paraboloid. An independent numerical check confirms the same
signatures by eigendecomposition, finds the parabola vertices with SciPy, measures the
hyperbola asymptote slope $|z/x| \\to 1$, and verifies that every drawn trace curve satisfies
$y = z^2 - x^2$ to machine precision.</p>

<p class="final">$$\\boxed{\\ y = z^2 - x^2 \\text{ is a hyperbolic paraboloid, with saddle point at the origin } \\ }$$</p>

<p class="note">The surface rises along $\\pm z$, falls along $\\pm x$, and carries the pair of
ruling lines $z = \\pm x$ through the origin in the plane $y = 0$.</p>
</main>
<script>
@@KATEX_JS@@
</script>
<script>
@@AUTORENDER_JS@@
</script>
<script>
window.addEventListener("DOMContentLoaded", function () {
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

PLACEHOLDERS = ("@@KATEX_CSS@@", "@@KATEX_JS@@", "@@AUTORENDER_JS@@", "@@FIGURE_B64@@")


def check_no_external_references(page: str) -> None:
    """Assert the page carries no external links, scripts, or non-namespace URLs."""
    assert "<link" not in page, "page must contain no <link> element"
    assert "<script src=" not in page, "page must contain no external script"
    assert 'src="./' not in page, "page must contain no relative file source"
    namespaces = re.compile(r"""https?://(?:www\.)?w3\.org/[^"'\s<>)\]]*""")
    stripped = namespaces.sub("", page)
    assert "http://" not in stripped, "page must contain no http:// URL"
    assert "https://" not in stripped, "page must contain no https:// URL"


def main() -> None:
    """Assemble the page from the cached KaTeX assets and the figure, then check it."""
    substitutions = {
        "@@KATEX_CSS@@": read_text(f"{KATEX_DIR}/katex-inline.css"),
        "@@KATEX_JS@@": read_text(f"{KATEX_DIR}/katex.min.js"),
        "@@AUTORENDER_JS@@": read_text(f"{KATEX_DIR}/auto-render.min.js"),
        "@@FIGURE_B64@@": read_figure_base64(),
    }
    page = TEMPLATE
    for placeholder, value in substitutions.items():
        assert page.count(placeholder) == 1, f"placeholder {placeholder} must appear once"
        page = page.replace(placeholder, value, 1)
    check_no_external_references(page)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(page)
    print(f"wrote {OUTPUT_PATH} ({len(page)} characters), external-reference checks passed")


if __name__ == "__main__":
    main()
