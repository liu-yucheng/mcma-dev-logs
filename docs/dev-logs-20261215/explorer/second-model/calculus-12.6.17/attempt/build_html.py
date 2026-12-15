"""Build the standalone attempt.html for Stewart ET 12.6 Exercise 17.

Segment-join assembly (no placeholder replacement, no successive str.replace):
the KaTeX CSS/JS and the base64 font/PNG blobs are spliced in as raw segments,
so their arbitrary substrings can never corrupt each other.

Verification performed on the produced HTML string:
  * no <link>, no <script src=, no src="./
  * every http(s):// URL starts with http://www.w3.org/ (XML namespaces only)
  * no control characters (\r \f \v \0)
  * the embedded PNG decodes byte-for-byte to attempt/part1_figure1.png
  * display-equation delimiter count and figure/table counts match the plan
"""
from __future__ import annotations

import base64
import re
from pathlib import Path

ATTEMPT_DIR = Path(__file__).resolve().parent
KATEX_DIR = ATTEMPT_DIR.parent.parent / ".katex-cache"

# ---------------------------------------------------------------- assets ----
css_text = (KATEX_DIR / "katex-inline.css").read_text(encoding="utf-8")
katex_js = (KATEX_DIR / "katex.min.js").read_text(encoding="utf-8")
autorender_js = (KATEX_DIR / "auto-render.min.js").read_text(encoding="utf-8")
png_bytes = (ATTEMPT_DIR / "part1_figure1.png").read_bytes()
png_b64 = base64.b64encode(png_bytes).decode("ascii")

PAGE_CSS = """
html { background: #ffffff; }
body {
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
  color: #1a1a1a;
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px 40px 28px;
}
h1 { font-size: 1.45em; margin: 18px 0 10px 0; line-height: 1.3; }
h2 { font-size: 1.28em; margin: 26px 0 10px 0; line-height: 1.3; }
h3 { font-size: 1.12em; margin: 22px 0 8px 0; line-height: 1.3; }
p { margin: 8px 0; }
ul { margin: 8px 0 8px 0; padding-left: 26px; }
li { margin: 5px 0; }
table {
  border-collapse: collapse;
  margin: 14px auto;
  font-size: 0.97em;
}
th, td { border: 1px solid #b8b8b8; padding: 5px 12px; text-align: left; }
th { background: #f2f2f2; }
img.fig {
  display: block;
  margin: 8px auto 6px auto;
  width: 370px;
  height: auto;
}
.figcap {
  text-align: center;
  font-size: 0.92em;
  color: #444444;
  margin: 0 auto 14px auto;
  max-width: 560px;
}
.katex-display { margin: 12px 0; }
"""

RENDER_CALL = """
(function () {
  function run() {
    renderMathInElement(document.body, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false }
      ],
      throwOnError: false
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else {
    run();
  }
})();
"""

# ------------------------------------------------------------------ body ----
BODY = r"""
<h1>Stewart ET, Section 12.6, Exercise 17</h1>

<h2>Problem</h2>
<p>Use traces to sketch and identify the surface
$$36x^{2} + y^{2} + 36z^{2} = 36.$$</p>

<h2>Solution</h2>

<h3>Step 1 &mdash; Reduce to the standard form of an ellipsoid</h3>
<p>Divide both sides of the equation by $36$ (all coefficients are positive, so
the division is legitimate and changes no solution set):</p>
<p>$$x^{2} + \frac{y^{2}}{36} + z^{2} = 1,
\qquad\text{that is,}\qquad
\frac{x^{2}}{1^{2}} + \frac{y^{2}}{6^{2}} + \frac{z^{2}}{1^{2}} = 1.$$</p>
<p>This has exactly the standard form
$\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$
of an <strong>ellipsoid centered at the origin</strong> with semiaxes
$a = 1$ along the $x$-axis, $b = 6$ along the $y$-axis, and $c = 1$ along the
$z$-axis. The intercepts with the coordinate axes are
$(\pm 1, 0, 0)$, $(0, \pm 6, 0)$, and $(0, 0, \pm 1)$.</p>
<p>Because the two transverse semiaxes are equal ($a = c = 1$), the surface is
a <strong>surface of revolution</strong>: it is obtained by revolving the
ellipse $\frac{y^{2}}{36} + z^{2} = 1$ of the $yz$-plane about the $y$-axis.
It is a prolate spheroid, elongated along the $y$-axis in the ratio $6:1$.</p>

<h3>Step 2 &mdash; Find the traces</h3>
<p>A trace is the curve in which a surface intersects a plane. Setting one
variable equal to a constant $k$ reduces the equation to a conic in the
remaining two variables.</p>
<ul>
<li>$z = 0$ (the $xy$-plane): $x^{2} + \frac{y^{2}}{36} = 1$, an ellipse with
semiaxes $1$ (in $x$) and $6$ (in $y$).</li>
<li>$x = 0$ (the $yz$-plane): $\frac{y^{2}}{36} + z^{2} = 1$, an ellipse with
semiaxes $6$ (in $y$) and $1$ (in $z$).</li>
<li>$y = 0$ (the $xz$-plane): $x^{2} + z^{2} = 1$, a circle of radius $1$.</li>
<li>Planes $y = k$ with $|k| &lt; 6$:
$x^{2} + z^{2} = 1 - \frac{k^{2}}{36}$, a circle of radius
$\frac{\sqrt{36 - k^{2}}}{6}$. For instance $y = \pm 3$ gives
$x^{2} + z^{2} = \frac{3}{4}$, a circle of radius $\frac{\sqrt{3}}{2}$. As
$|k|$ grows the circles shrink and degenerate to the single points
$(0, \pm 6, 0)$ at $k = \pm 6$; for $|k| &gt; 6$ the plane misses the surface
and there is no trace.</li>
<li>Planes $x = k$ with $|k| &lt; 1$:
$\frac{y^{2}}{36} + z^{2} = 1 - k^{2}$, an ellipse with semiaxes
$6\sqrt{1 - k^{2}}$ (in $y$) and $\sqrt{1 - k^{2}}$ (in $z$), degenerating to
the point $(\pm 1, 0, 0)$ at $k = \pm 1$.</li>
<li>Planes $z = k$ with $|k| &lt; 1$:
$\frac{y^{2}}{36} + x^{2} = 1 - k^{2}$, an ellipse with semiaxes
$6\sqrt{1 - k^{2}}$ (in $y$) and $\sqrt{1 - k^{2}}$ (in $x$), degenerating to
the point $(0, 0, \pm 1)$ at $k = \pm 1$.</li>
</ul>

<table>
<tr><th>Plane</th><th>Trace equation</th><th>Curve</th></tr>
<tr><td>$z = 0$</td><td>$x^{2} + \frac{y^{2}}{36} = 1$</td>
<td>ellipse, semiaxes $1,\ 6$</td></tr>
<tr><td>$x = 0$</td><td>$\frac{y^{2}}{36} + z^{2} = 1$</td>
<td>ellipse, semiaxes $6,\ 1$</td></tr>
<tr><td>$y = 0$</td><td>$x^{2} + z^{2} = 1$</td>
<td>circle, radius $1$</td></tr>
<tr><td>$y = k$, $|k| &lt; 6$</td>
<td>$x^{2} + z^{2} = 1 - \frac{k^{2}}{36}$</td>
<td>circle, radius $\frac{\sqrt{36-k^{2}}}{6}$</td></tr>
<tr><td>$x = k$, $|k| &lt; 1$</td>
<td>$\frac{y^{2}}{36} + z^{2} = 1 - k^{2}$</td>
<td>ellipse, semiaxes $6\sqrt{1-k^{2}},\ \sqrt{1-k^{2}}$</td></tr>
<tr><td>$z = k$, $|k| &lt; 1$</td>
<td>$\frac{y^{2}}{36} + x^{2} = 1 - k^{2}$</td>
<td>ellipse, semiaxes $6\sqrt{1-k^{2}},\ \sqrt{1-k^{2}}$</td></tr>
</table>

<p>$$\boxed{\begin{aligned}
y = k,\ |k| &lt; 6:\;\; & x^{2} + z^{2} = 1 - \frac{k^{2}}{36}
\quad (\text{circle}),\\[3pt]
x = k,\ |k| &lt; 1:\;\; & \frac{y^{2}}{36} + z^{2} = 1 - k^{2}
\quad (\text{ellipse}),\\[3pt]
z = k,\ |k| &lt; 1:\;\; & \frac{y^{2}}{36} + x^{2} = 1 - k^{2}
\quad (\text{ellipse}).
\end{aligned}}$$</p>

<p>The figure below shows the surface as a pale wireframe with three traces
drawn on it: the ellipse in the plane $x = 0$ (red), the unit circle in the
plane $y = 0$ (blue), and the circle of radius $\frac{\sqrt{3}}{2}$ in the
plane $y = 3$ (teal). The marked points $(0, \pm 6, 0)$ are the degenerate
traces at which the circular cross-sections shrink to points.</p>

<img class="fig" src="__PNG_URI__" alt="Ellipsoid with traces">
<p class="figcap">Figure 1: the wireframe of the surface with its traces in the
planes x = 0 (red), y = 0 (blue), and y = 3 (teal).</p>

<h3>Step 3 &mdash; Sketch and identify the surface</h3>
<p>To sketch: draw the long axis along $y$ from $(0, -6, 0)$ to $(0, 6, 0)$,
draw the horizontal unit circle in the plane $y = 0$, and connect the tips
with the ellipses of the planes $x = 0$ and $z = 0$; every intermediate
cross-section $y = k$ is the circle found in Step 2. All traces are closed
conics (circles and ellipses), consistent with a bounded quadric. The equation
matches the standard ellipsoid form exactly, so the surface is identified
beyond doubt:</p>

<p>$$\boxed{\;\frac{x^{2}}{1^{2}} + \frac{y^{2}}{6^{2}} + \frac{z^{2}}{1^{2}} = 1:
\ \text{an ellipsoid centered at the origin, with semiaxes}\ 1,\ 6,\ 1
\ \text{along the}\ x,\ y,\ z\ \text{axes}\;}$$</p>
"""

# Splice the PNG in as its own segment, then join everything in one pass.
body_head, body_tail = BODY.split("__PNG_URI__", 1)
assert "__PNG_URI__" not in body_tail

segments = [
    "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n",
    "<title>Stewart ET 12.6 Exercise 17 &mdash; Ellipsoid</title>\n<style>",
    css_text,
    PAGE_CSS,
    "</style>\n</head>\n<body>\n",
    body_head,
    "data:image/png;base64,",
    png_b64,
    body_tail,
    "</body>\n<script>",
    katex_js,
    "</script>\n<script>",
    autorender_js,
    "</script>\n<script>",
    RENDER_CALL,
    "</script>\n</html>\n",
]
html = "".join(segments)
body_html = body_head + "data:image/png;base64," + png_b64 + body_tail

# ------------------------------------------------------------ verification --
out_path = ATTEMPT_DIR.parent / "attempt.html"
out_path.write_text(html, encoding="utf-8", newline="\n")

errors: list[str] = []

if "<link" in html:
    errors.append("found <link")
if "<script src=" in html.lower():
    errors.append("found <script src=")
if 'src="./' in html:
    errors.append('found src="./')
for bad in ("\r", "\f", "\v", "\x00"):
    if bad in html:
        errors.append(f"found control char {bad!r}")

for url in re.findall(r"https?://[^\s\"'<>)\\]+", html):
    if not url.startswith("http://www.w3.org/"):
        errors.append(f"non-namespace URL: {url[:60]}")

m = re.search(r'src="data:image/png;base64,([A-Za-z0-9+/=]+)"', body_html)
if m is None:
    errors.append("embedded PNG data URI not found")
else:
    decoded = base64.b64decode(m.group(1))
    if decoded != png_bytes:
        errors.append("embedded PNG does not match part1_figure1.png bytes")

n_disp = body_html.count("$$")
if n_disp % 2 != 0:
    errors.append("unbalanced $$ delimiters")
n_display_eqs = n_disp // 2
if n_display_eqs != 4:
    errors.append(f"expected 4 display equations, found {n_display_eqs}")
n_figs = body_html.count('<img class="fig"')
if n_figs != 1:
    errors.append(f"expected 1 figure, found {n_figs}")
if body_html.count("<table>") != 1:
    errors.append(f"expected 1 table, found {body_html.count('<table>')}")
if body_html.count("<tr>") - 1 != 6:  # header row + 6 trace rows
    errors.append(f"expected 6 trace rows, found {body_html.count('<tr>') - 1}")

if errors:
    raise SystemExit("BUILD VERIFICATION FAILED:\n" + "\n".join(errors))

print(f"attempt.html written: {out_path}")
print(f"  size: {len(html)} chars, embedded PNG: {len(png_b64)} b64 chars")
print(f"  display equations: {n_display_eqs}, figures: 1, table rows: 6")
print("  all standalone-HTML checks passed")
