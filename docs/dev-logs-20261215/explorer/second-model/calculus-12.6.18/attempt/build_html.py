"""Build the standalone attempt.html page for Section 12.6, Exercise 18.

Assembles the page by segment joining (no successive str.replace calls, so the
minified KaTeX sources and the base64 font blobs cannot corrupt each other),
inlines katex-inline.css, katex.min.js, and auto-render.min.js from the shared
read-only cache, and embeds the figure as base64 from its .b64.txt sidecar.
"""

import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT.parent / ".katex-cache"
ATTEMPT = ROOT / "attempt"

css_katex = (CACHE / "katex-inline.css").read_text(encoding="utf-8")
js_katex = (CACHE / "katex.min.js").read_text(encoding="utf-8")
js_autorender = (CACHE / "auto-render.min.js").read_text(encoding="utf-8")

b64_png = (ATTEMPT / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()
# Cross-check the sidecar against the PNG actually on disk.
b64_direct = base64.b64encode((ATTEMPT / "part1_figure1.png").read_bytes()).decode("ascii")
if b64_png != b64_direct:
    raise SystemExit("sidecar part1_figure1.b64.txt does not match part1_figure1.png")

PAGE_CSS = """
body { font-family: Cambria, Georgia, "Times New Roman", serif; font-size: 16px;
       color: #1a1a1a; margin: 0; background: #ffffff; }
.wrap { max-width: 900px; margin: 0 auto; padding: 30px 36px 44px 36px; }
h1 { font-size: 24px; margin: 4px 0 2px 0; }
.src { color: #333333; font-style: italic; margin: 2px 0 12px 0; }
h2 { font-size: 18.5px; margin: 24px 0 8px 0; border-bottom: 1px solid #d8d8d8;
     padding-bottom: 3px; }
p, li { line-height: 1.55; margin: 7px 0; }
ul { margin: 6px 0 6px 26px; padding: 0; }
.fig { margin: 16px 0 18px 0; text-align: center; }
.fig img { display: block; margin: 8px auto 14px auto; width: 340px; height: auto; }
figcaption { font-size: 13.5px; color: #444444; max-width: 660px; margin: 0 auto;
             line-height: 1.45; }
.katex-display { margin: 10px 0; }
.katex { font-size: 1.06em; }
"""

PARTS = []
PARTS.append("<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"utf-8\">\n")
PARTS.append("<title>12.6 Exercise 18: 4x&#8322; &#8722; 16y&#8322; + z&#8322; = 16</title>\n")
PARTS.append("<style>\n")
PARTS.append(css_katex)
PARTS.append("\n</style>\n<style>\n")
PARTS.append(PAGE_CSS)
PARTS.append("\n</style>\n</head>\n<body>\n<div class=\"wrap\">\n\n")
PARTS.append("<h1>Section 12.6, Exercise 18</h1>\n")
PARTS.append("<p class=\"src\">Use traces to sketch and identify the surface.</p>\n")
PARTS.append("<p style=\"text-align:center;\">$$4x^2 - 16y^2 + z^2 = 16$$</p>\n\n")

PARTS.append("<h2>Step 1 &#8212; Put the equation in standard form</h2>\n")
PARTS.append("<p>Divide both sides by 16:</p>\n")
PARTS.append("$$\\frac{x^2}{4} - y^2 + \\frac{z^2}{16} = 1$$\n")
PARTS.append("<p>Two squared terms are positive and one is negative, so the surface is a "
             "hyperboloid of one sheet. The negative term contains $y$, so the axis is the "
             "$y$-axis. The semiaxes are $a = 2$ along $x$, $b = 1$ along $y$, and "
             "$c = 4$ along $z$.</p>\n\n")

PARTS.append("<h2>Step 2 &#8212; Traces in the planes $y = k$</h2>\n")
PARTS.append("<p>Set $y = k$:</p>\n")
PARTS.append("$$4x^2 + z^2 = 16(1 + k^2)$$\n")
PARTS.append("<p>Each trace is an ellipse with semiaxes $2\\sqrt{1+k^2}$ along $x$ and "
             "$4\\sqrt{1+k^2}$ along $z$. The smallest one, at $k = 0$, is the waist ellipse "
             "$4x^2 + z^2 = 16$ with vertices $(\\pm 2, 0, 0)$ and $(0, 0, \\pm 4)$. The "
             "ellipses grow without bound as $|k|$ grows.</p>\n\n")

PARTS.append("<h2>Step 3 &#8212; Traces in the planes $x = k$</h2>\n")
PARTS.append("<p>Set $x = k$:</p>\n")
PARTS.append("$$z^2 - 16y^2 = 16 - 4k^2$$\n")
PARTS.append("<ul>\n")
PARTS.append("<li>$|k| \\lt 2$: the right side is positive and the trace is a hyperbola "
             "that opens along the $z$-axis.</li>\n")
PARTS.append("<li>$k = \\pm 2$: the trace degenerates to the pair of lines $z = \\pm 4y$.</li>\n")
PARTS.append("<li>$|k| \\gt 2$: the trace is a conjugate hyperbola that opens along the "
             "$y$-axis.</li>\n")
PARTS.append("</ul>\n\n")

PARTS.append("<h2>Step 4 &#8212; Traces in the planes $z = k$</h2>\n")
PARTS.append("<p>Set $z = k$:</p>\n")
PARTS.append("$$4x^2 - 16y^2 = 16 - k^2$$\n")
PARTS.append("<ul>\n")
PARTS.append("<li>$|k| \\lt 4$: the right side is positive and the trace is a hyperbola "
             "that opens along the $x$-axis.</li>\n")
PARTS.append("<li>$k = \\pm 4$: the trace degenerates to the pair of lines $x = \\pm 2y$.</li>\n")
PARTS.append("<li>$|k| \\gt 4$: the trace is a conjugate hyperbola that opens along the "
             "$y$-axis.</li>\n")
PARTS.append("</ul>\n\n")

PARTS.append("<h2>Step 5 &#8212; Assemble the sketch</h2>\n")
PARTS.append("<p>Stack the ellipses $y = k$ along the $y$-axis so that each one passes "
             "through the two coordinate-plane hyperbolas: $\\frac{z^2}{16} - y^2 = 1$ in "
             "the plane $x = 0$, and $\\frac{x^2}{4} - y^2 = 1$ in the plane $z = 0$. The "
             "result is a tube that pinches to the waist ellipse at $y = 0$ and flares "
             "outward in both directions. The figure shows the wireframe with the three "
             "coordinate-plane traces highlighted: the waist ellipse in red, the $x = 0$ "
             "hyperbola in blue, and the $z = 0$ hyperbola in teal.</p>\n")
PARTS.append("<figure class=\"fig\">\n")
PARTS.append("<img src=\"data:image/png;base64," + b64_png + "\" "
             "alt=\"Wireframe of the hyperboloid of one sheet with the waist ellipse in "
             "red and the two coordinate-plane hyperbola traces in blue and teal\" "
             "width=\"340\">\n")
PARTS.append("<figcaption>attempt/part1_figure1.png &#8212; What does the surface look "
             "like, and how do the three coordinate-plane traces identify it as a "
             "hyperboloid of one sheet with axis the $y$-axis?</figcaption>\n")
PARTS.append("</figure>\n\n")

PARTS.append("<h2>Conclusion</h2>\n")
PARTS.append("$$\\boxed{\\;4x^2 - 16y^2 + z^2 = 16 \\;\\Longleftrightarrow\\; "
             "\\frac{x^2}{4} + \\frac{z^2}{16} - y^2 = 1:\\ "
             "\\text{hyperboloid of one sheet, axis the } y\\text{-axis}\\;}$$\n")
PARTS.append("<p>The waist ellipse $4x^2 + z^2 = 16$ (semiaxes $2$ and $4$) sits in the "
             "plane $y = 0$. The degenerate traces $k = \\pm 2$ and $k = \\pm 4$ are "
             "families of straight rulings on the surface, a property unique to the "
             "one-sheeted hyperboloid among the quadric surfaces.</p>\n\n")

PARTS.append("<h2>Verification</h2>\n")
PARTS.append("<ul>\n")
PARTS.append("<li>SymPy, attempt/part1_step1.py: the standard form is equivalent to the "
             "given equation; the trace equations in every family match the "
             "classification above; all eight degenerate ruling lines satisfy the surface "
             "equation; the tangent planes $x = \\pm 2$ and $z = \\pm 4$ touch the surface "
             "exactly along those ruling pairs; and the identity "
             "$\\frac{x^2}{4} + \\frac{z^2}{16} = 1 + y^2$ holds on the surface, so the "
             "level ellipses cover the whole sheet.</li>\n")
PARTS.append("<li>NumPy/SciPy, attempt/part1_step2.py: 200,000 points on the "
             "parametrization $(2\\sqrt{1+y^2}\\cos t,\\; y,\\; 4\\sqrt{1+y^2}\\sin t)$ "
             "satisfy the equation with maximum residual $2.6 \\times 10^{-13}$; 13 trace "
             "families hold to $9.1 \\times 10^{-13}$; numeric classification agrees "
             "($x = 1$ meets the surface for every $y$, while $x = 3$ has vertices at "
             "$|y| = \\sqrt{5}/2$ and opens along $y$); the asymptotic cone "
             "$4x^2 - 16y^2 + z^2 = 0$ differs from the surface by exactly $16/y^2$; and "
             "constrained minimization of $x^2 + z^2$ on the surface returns $4.0000000$ "
             "at $(2, 0, 0)$, the waist vertex.</li>\n")
PARTS.append("</ul>\n")

PARTS.append("</div>\n<script>\n")
PARTS.append(js_katex)
PARTS.append("\n</script>\n<script>\n")
PARTS.append(js_autorender)
PARTS.append("\n</script>\n<script>\n")
PARTS.append("renderMathInElement(document.body, {delimiters: ["
             "{left: \"$$\", right: \"$$\", display: true}, "
             "{left: \"$\", right: \"$\", display: false}], throwOnError: false});\n")
PARTS.append("</script>\n</body>\n</html>\n")

html = "".join(PARTS)
out = ROOT / "attempt.html"
out.write_text(html, encoding="utf-8")
print("wrote", out, len(html), "chars")

# Standalone self-checks: forbidden external references must not appear.
text = html
for needle in ("<link", "<script src=", "src=\"./", "src='./"):
    if needle in text:
        raise SystemExit("forbidden reference found: " + needle)
positions = []
start = 0
while True:
    idx = text.find("http://", start)
    if idx < 0:
        break
    positions.append(idx)
    start = idx + 1
start = 0
while True:
    idx = text.find("https://", start)
    if idx < 0:
        break
    positions.append(idx)
    start = idx + 1
allowed = ("http://www.w3.org/1998/Math/MathML", "http://www.w3.org/2000/svg")
bad = [p for p in positions if not text.startswith(allowed, p)]
if bad:
    raise SystemExit("unexpected http(s) URL at offsets: " + repr(bad[:5]))
print("standalone checks passed; http refs:", len(positions), "(all allowed XML namespaces)")
