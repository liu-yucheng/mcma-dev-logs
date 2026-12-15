"""Build the standalone attempt.html solution page.

Single-pass assembly by string concatenation (no template placeholder
replacement): inline the cached KaTeX stylesheet with embedded fonts, the
KaTeX engine, and the auto-render extension, then embed the figure PNG as a
base64 data URI. Verifies the standalone rules and the embedded PNG bytes
before exiting.
"""

import base64
import re
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
PROBLEM = ATTEMPT.parent
CACHE = PROBLEM.parent / ".katex-cache"

FIGURE_NAME = "part1_figure1.png"
B64_NAME = "part1_figure1.b64.txt"

PAGE_CSS = """
body {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 16px;
  line-height: 1.55;
  color: #1a1a1a;
  margin: 0;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 30px 36px 44px;
}
h1 {
  font-size: 21px;
  line-height: 1.35;
  margin: 0 0 14px;
}
h2 {
  font-size: 17.5px;
  margin: 26px 0 10px;
}
p {
  margin: 10px 0;
}
.statement {
  border-left: 3px solid #2a2a2a;
  padding: 2px 0 2px 14px;
  margin: 14px 0;
}
figure {
  margin: 16px 0 6px;
}
figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: 360px;
}
figcaption {
  text-align: center;
  font-size: 13.5px;
  color: #444;
  margin: 0 auto 14px;
  max-width: 620px;
}
.boxed {
  border: 1.5px solid #2a2a2a;
  border-radius: 6px;
  padding: 10px 18px;
  margin: 16px 0;
  background: #f7f7f9;
}
.verif {
  font-size: 14.5px;
  color: #333;
}
code {
  font-family: Consolas, 'Courier New', monospace;
  font-size: 13.5px;
}
"""

BODY_HTML = """
<h1>Section 12.6, Exercise 20: use traces to sketch and identify $x = y^2 - z^2$</h1>

<div class="statement">
<p><strong>Problem.</strong> Use traces to sketch and identify the surface
$$x = y^2 - z^2.$$
</p>
</div>

<h2>Setting up the trace families</h2>
<p>
A <em>trace</em> of a surface is its curve of intersection with a plane. Because
the equation contains all three variables, the natural planes are the ones
parallel to the coordinate planes: $x = k$, $y = k$, and $z = k$. Substituting a
fixed value for one variable reduces the surface equation to one equation in two
variables, which is a conic section drawn in that plane.
</p>

<h2>Traces in the planes $x = k$</h2>
<p>
Setting $x = k$ and dividing by $k$ gives
$$y^2 - z^2 = k.$$
For $k > 0$ this is the hyperbola $\\dfrac{y^2}{k} - \\dfrac{z^2}{k} = 1$ with
transverse axis along the $y$-direction: the branches open in the $\pm y$
directions. For example, the plane $x = 1$ cuts the surface in the hyperbola
$y^2 - z^2 = 1$ drawn in red in the figure below. For $k < 0$ the roles swap:
writing $m = -k > 0$ gives $\\dfrac{z^2}{m} - \\dfrac{y^2}{m} = 1$, a hyperbola
whose branches open in the $\pm z$ directions. At the degenerate level $k = 0$
the trace factors,
$$y^2 - z^2 = (y - z)(y + z) = 0,$$
so the surface meets the plane $x = 0$ in the pair of lines $y = z$ and
$y = -z$ through the origin.
</p>

<h2>Traces in the planes $y = k$ and $z = k$</h2>
<p>
Setting $y = k$ leaves $x = k^2 - z^2$: in each plane $y = k$ this is a
parabola opening toward $-x$ with vertex $(k^2, k, 0)$. In particular the plane
$y = 0$ cuts the surface in the parabola $x = -z^2$ drawn in blue. Setting
$z = k$ leaves $x = y^2 - k^2$: in each plane $z = k$ this is a parabola
opening toward $+x$ with vertex $(-k^2, 0, k)$; the plane $z = 0$ gives the
parabola $x = y^2$ drawn in teal.
</p>

<h2>The sketch</h2>
<p>
Drawing the two parabola families with opposite opening directions, together
with the hyperbola traces that connect them, produces the saddle below. Each
highlighted curve is one representative of its trace family; the surface is the
wireframe swept through all of them.
</p>
<figure>
<img alt="Wireframe of the saddle surface x = y^2 - z^2 with the red trace x = 1, the blue trace y = 0, and the teal trace z = 0 highlighted" src="data:image/png;base64,__FIGURE_B64__">
<figcaption>
Figure 1. What do the three representative traces of $x = y^2 - z^2$ look like,
and how do they reveal the saddle shape? Red: the hyperbola $y^2 - z^2 = 1$ in
the plane $x = 1$; blue: the parabola $x = -z^2$ in $y = 0$; teal: the parabola
$x = y^2$ in $z = 0$.
</figcaption>
</figure>

<h2>Identification</h2>
<p>
The surface matches the table entry with one variable appearing linearly and an
indefinite quadratic part in the other two. In the standard form
$$x = \\frac{y^2}{1^2} - \\frac{z^2}{1^2},$$
the coefficients are $a = 1$, $b = c = 1$, so the surface is a hyperbolic
paraboloid. The two parabola families opening in opposite $x$-directions, the
hyperbola traces that switch transverse direction as $k$ changes sign, and the
pair of lines $y = \\pm z$ at $k = 0$ all mark the origin as a saddle point; the
axis of the paraboloid is the $x$-axis, and the surface is symmetric under
$y \\mapsto -y$ and $z \\mapsto -z$.
</p>

<h2>Result</h2>
<div class="boxed">
<p>$$\\boxed{\\text{hyperbolic paraboloid (saddle surface)}}$$</p>
</div>

<h2>Verification</h2>
<p class="verif">
<code>attempt/part1_step1.py</code> (SymPy, exact) confirms the factorization
$y^2 - z^2 = (y-z)(y+z)$, that each $x = k$ trace reduces to a standard-form
hyperbola (or the pair of lines at $k = 0$), that each $y = k$ and $z = k$ trace
reduces to a standard-form parabola whose vertex satisfies the surface
equation, and that the Hessian of $x - y^2 + z^2$ has eigenvalues $-1, 0, 1$
(rank $2$, signature $(1,1)$ with $x$ linear), which is the paraboloid
signature. <code>attempt/part1_step2.py</code> (NumPy/SciPy, seed 20261215)
resamples the traces numerically with residuals below $2 \\times 10^{-15}$,
verifies the opening directions and vertices, locates the stationary point of
the surface at the origin by a hybrid root-find on the gradient with Hessian
eigenvalues $-2$ and $2$ (a saddle), and checks the $y \\mapsto -y$ and
$z \\mapsto -z$ symmetries. <code>attempt/part1_figure1.py</code> asserts that
every drawn trace satisfies $x - y^2 + z^2 = 0$ to machine precision.
</p>
"""

INLINE_JS_CONFIG = """renderMathInElement(document.body, {
  delimiters: [
    {left: "$$", right: "$$", display: true},
    {left: "$", right: "$", display: false}
  ],
  throwOnError: false
});"""


def main() -> int:
    katex_css = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (CACHE / "katex.min.js").read_text(encoding="utf-8")
    autorender_js = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")

    for label, blob in (("katex.min.js", katex_js), ("auto-render.min.js", autorender_js)):
        if "</script" in blob.lower():
            raise SystemExit(f"{label} contains a literal </script> sequence")
    if "</style" in katex_css.lower():
        raise SystemExit("katex-inline.css contains a literal </style> sequence")

    png_bytes = (ATTEMPT / FIGURE_NAME).read_bytes()
    b64 = base64.b64encode(png_bytes).decode("ascii")
    (ATTEMPT / B64_NAME).write_text(b64, encoding="ascii")

    body = BODY_HTML.replace("__FIGURE_B64__", b64)

    html = (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Section 12.6 Exercise 20: traces of x = y^2 - z^2</title>\n"
        "<style>\n" + katex_css + "\n" + PAGE_CSS + "</style>\n"
        "</head>\n"
        "<body>\n"
        "<main>\n" + body + "</main>\n"
        "<script>\n" + katex_js + "\n</script>\n"
        "<script>\n" + autorender_js + "\n</script>\n"
        "<script>\n" + INLINE_JS_CONFIG + "\n</script>\n"
        "</body>\n"
        "</html>\n"
    )

    out_path = PROBLEM / "attempt.html"
    # Normalize Windows line endings: the cached KaTeX files carry CRLF,
    # the checklist forbids carriage-return leftovers, and text-mode writes
    # on Windows re-translate newlines, so write explicit bytes.
    normalized = html.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
    out_path.write_bytes(normalized)

    # Standalone checks.
    lower = html.lower()
    for needle in ("<link", "<script src=", 'src="./'):
        if needle in lower:
            raise SystemExit(f"forbidden substring present: {needle!r}")
    urls = re.findall(r"https?://[^\s\"'<>)]+", html)
    foreign = [u for u in urls if not u.startswith(("http://www.w3.org/", "https://www.w3.org/"))]
    if foreign:
        raise SystemExit(f"non-namespace URLs present: {foreign[:3]}")

    # Content accounting inside the body only (KaTeX assets contain $ too).
    display_count = body.count("$$") // 2
    inline_count = 0
    stripped = re.sub(r"\$\$.*?\$\$", "", body, flags=re.S)
    inline_count = len(re.findall(r"\$[^$]+\$", stripped))
    figures = body.count('src="data:image/png;base64,')
    print(f"wrote {out_path}")
    print(f"html bytes: {out_path.stat().st_size}")
    print(f"body display equations: {display_count}, inline math runs: {inline_count}, figures: {figures}")
    if figures != 1:
        raise SystemExit("expected exactly one embedded figure")

    # Quality check 14: the PNG embedded in the written file must be
    # byte-identical to the figure on disk.
    written = out_path.read_text(encoding="utf-8")
    match = re.search(r"data:image/png;base64,([A-Za-z0-9+/=]+)", written)
    if match is None:
        raise SystemExit("embedded PNG not found in written HTML")
    embedded = base64.b64decode(match.group(1))
    if embedded != png_bytes:
        raise SystemExit("embedded PNG differs from attempt/part1_figure1.png")
    print("embedded PNG is byte-identical to attempt/part1_figure1.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
