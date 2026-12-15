"""Build the standalone solution page attempt.html.

The script inlines the local KaTeX CSS (with embedded Base64 fonts), the KaTeX
JavaScript, the auto-render extension, and the figure as a Base64 data URI into
one self-contained HTML file. The page is assembled by plain string
concatenation of literal chunks and payload variables, so no short placeholder
can collide with the minified scripts or the font blobs.
"""

import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KATEX_DIR = Path(
    "D:/Program-Files/MCMA-Toolchain/dev-logs/.raw_data/dev-logs-20261215/"
    "dsh-glm-workspace-20261215-3/.katex-cache"
)

PAGE_CSS = """
body { background: #ffffff; color: #1a1a1a; margin: 0;
       font-family: Cambria, "Times New Roman", Georgia, serif;
       font-size: 16px; line-height: 1.55; }
.page { max-width: 900px; margin: 0 auto; padding: 24px 28px; }
h1 { font-size: 24px; margin: 6px 0 10px 0; }
h2 { font-size: 20px; margin: 18px 0 8px 0; }
h3 { font-size: 17px; margin: 16px 0 6px 0; }
.katex { font-size: 1.06em; }
img.figure { max-width: 100%; display: block; margin: 8px auto 14px auto; }
li { margin: 3px 0; }
"""

RENDER_CALL = """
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

BODY_PART_1 = r"""<h1>Problem</h1>
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
$$4x^2 + y^2 + 4z^2 - 4y - 24z + 36 = 0$$

<h2>Solution</h2>

<h3>Step 1: Complete the square in $y$ and $z$</h3>
<p>
The quadratic term $4x^2$ already is a completed square, because the equation has no linear
$x$ term.
Group the $y$ terms and the $z$ terms and complete each square:
</p>
$$y^2 - 4y = (y - 2)^2 - 4, \qquad
4z^2 - 24z = 4\left(z^2 - 6z\right) = 4\left[(z - 3)^2 - 9\right] = 4(z - 3)^2 - 36.$$
<p>
Substitute both identities into the original equation.
The constants collect as $-4 - 36 + 36 = -4$, so
</p>
$$4x^2 + (y - 2)^2 - 4 + 4(z - 3)^2 - 36 + 36 = 0
\quad\Longleftrightarrow\quad
4x^2 + (y - 2)^2 + 4(z - 3)^2 = 4.$$
<p>
Divide both sides by $4$.
Since $\frac{4x^2}{4} = x^2$ and $\frac{4(z-3)^2}{4} = (z-3)^2$, the reduced standard form is
</p>
$$x^2 + \frac{(y - 2)^2}{4} + (z - 3)^2 = 1.$$

<h3>Step 2: Classify the surface</h3>
<p>
The standard form of an ellipsoid centered at the origin is
$\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$ with $a, b, c > 0$.
Our equation has exactly this shape after the shifts $y \mapsto y - 2$ and $z \mapsto z - 3$:
every squared term carries a positive coefficient, and the right side is $1$.
The surface is therefore an <b>ellipsoid</b> &mdash; the unit sphere stretched by the factor $2$
in the $y$ direction and then translated by the vector $(0, 2, 3)$.
</p>
<p>
Reading the semiaxes from the denominators gives $a = 1$ along $x$, $b = 2$ along $y$, and
$c = 1$ along $z$.
The center is $(0, 2, 3)$, and the surface spans $-1 \le x \le 1$, $0 \le y \le 4$,
$2 \le z \le 4$.
In particular the ellipsoid touches the plane $y = 0$ at the single point $(0, 0, 3)$ and never
enters the half-space $y < 0$.
</p>
<p>
Traces confirm the classification.
Setting each coordinate in turn to its center value gives the three central cross-sections:
</p>
<ul>
<li>$z = 3$: $\;4x^2 + (y - 2)^2 = 4$, an ellipse with semiaxes $1$ in $x$ and $2$ in $y$ &mdash;
the largest horizontal cross-section;</li>
<li>$y = 2$: $\;4x^2 + 4(z - 3)^2 = 4$, a circle of radius $1$ centered at $(0, 2, 3)$;</li>
<li>$x = 0$: $\;(y - 2)^2 + 4(z - 3)^2 = 4$, an ellipse with semiaxes $2$ in $y$ and $1$ in $z$.</li>
</ul>

<h3>Step 3: Sketch the surface</h3>
<p>
Draw the three coordinate axes through the origin, mark the center $(0, 2, 3)$, and sketch the
ellipsoid about that center: one unit along $x$, two units along $y$, and one unit along $z$.
The figure shows the filled translucent surface with its fine mesh and the dot at the center.
The ellipsoid meets the plane $y = 0$ only at $(0, 0, 3)$, the point where the $z$-axis touches
its near edge.
</p>
"""

BODY_PART_2 = r"""
<h2>Final result</h2>
$$\boxed{\;x^2 + \frac{(y - 2)^2}{4} + (z - 3)^2 = 1\;}$$
$$\boxed{\text{Ellipsoid with center } (0, 2, 3),\ \text{semiaxes } a = 1,\ b = 2,\ c = 1
\ \text{along the } x\text{-}, y\text{-}, z\text{-axes}}$$

<h2>Verification</h2>
<p>
Two independent checks confirm every claim (scripts <code>attempt/part1_step1.py</code> and
<code>attempt/part1_step2.py</code>).
<b>Symbolic:</b> SymPy expands $4x^2 + (y-2)^2 + 4(z-3)^2 - 4$ to exactly the original left side
and $x^2 + \frac{(y-2)^2}{4} + (z-3)^2 - 1$ to exactly one quarter of it; it also solves the
standard form for the axis extents $x = \pm 1$, $y \in \{0, 4\}$, $z \in \{2, 4\}$, identifies
the three central traces, isolates the single real surface point $(0, 0, 3)$ with $y = 0$, and
verifies the six semiaxis endpoints $(\pm 1, 2, 3)$, $(0, 0, 3)$, $(0, 4, 3)$, $(0, 2, 2)$,
$(0, 2, 4)$ on the original equation.
<b>Numerical:</b> NumPy samples of $200{,}000$ and $400{,}000$ points on the parametrization
$x = \sin\varphi\cos\theta$, $y = 2\sin\varphi\sin\theta + 2$, $z = \cos\varphi + 3$ satisfy
the original equation with maximum residual below $10^{-8}$, and the sampled extents and trace
bounds match the semiaxes.
</p>
"""


def figure_image(png_name, width_px):
    """Return an <img> tag whose source is the Base64-encoded PNG."""
    payload = (HERE / png_name).read_bytes()
    encoded = base64.b64encode(payload).decode("ascii")
    return ('<img class="figure" alt="solution figure" style="width: %dpx;" '
            'src="data:image/png;base64,%s">' % (width_px, encoded))


def self_check(html_text):
    """Verify the standalone-page rules and print the URL audit."""
    lowered = html_text.lower()
    assert "<link" not in lowered, "external <link> found"
    assert "<script src" not in lowered, "external script found"
    assert 'src="./' not in lowered, "relative src found"
    assert "\r" not in html_text, "carriage-return leftover found"
    assert "\x0c" not in html_text, "form-feed leftover found"
    urls = re.findall(r"https?://[^\s\"'<>)\]]+", html_text)
    outside = [u for u in urls if not u.startswith("http://www.w3.org/")]
    print("URL audit: %d http(s) occurrences, all w3.org namespaces: %s"
          % (len(urls), not outside))
    for url in sorted(set(urls)):
        print("  allowed:", url)
    assert not outside, "external URL found: %s" % outside[:5]


def main():
    """Assemble and write the standalone page, then run the self check."""
    katex_css = (KATEX_DIR / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (KATEX_DIR / "katex.min.js").read_text(encoding="utf-8")
    autorender_js = (KATEX_DIR / "auto-render.min.js").read_text(encoding="utf-8")
    figure1 = figure_image("part1_figure1.png", 380)
    body = BODY_PART_1 + figure1 + BODY_PART_2
    html = (
        '<!DOCTYPE html>\n<html>\n<head>\n<meta charset="utf-8">\n'
        "<title>12.6 Exercise 33 &mdash; reduce, classify, and sketch</title>\n"
        "<style>\n" + PAGE_CSS + "</style>\n"
        "<style>\n" + katex_css + "</style>\n"
        "</head>\n<body>\n<div class=\"page\">\n"
        + body
        + "</div>\n<script>\n" + katex_js + "\n</script>\n"
        + "<script>\n" + autorender_js + "\n</script>\n"
        + "<script>\n" + RENDER_CALL + "\n</script>\n"
        + "</body>\n</html>\n"
    )
    (ROOT / "attempt.html").write_text(html, encoding="utf-8", newline="\n")
    print("wrote attempt.html (%d bytes)" % (ROOT / "attempt.html").stat().st_size)
    # The embedded PNG must match the file byte-for-byte.
    match = re.search(r'src="data:image/png;base64,([A-Za-z0-9+/=]+)"', html)
    assert match is not None, "figure data URI missing"
    assert base64.b64decode(match.group(1)) == (HERE / "part1_figure1.png").read_bytes(), \
        "embedded PNG differs from attempt/part1_figure1.png"
    print("embedded PNG matches attempt/part1_figure1.png byte-for-byte")
    self_check(html)


if __name__ == "__main__":
    main()
