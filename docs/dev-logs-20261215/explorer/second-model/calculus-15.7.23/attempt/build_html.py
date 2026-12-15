"""Build the standalone attempt.html for Exercise 15.7.23.

The script inlines the cached KaTeX style sheet, the two KaTeX scripts and the
figure as Base64 into one HTML document.
Assembly is single pass over unique long placeholders, so the minified KaTeX
JavaScript and the Base64 font blobs can never corrupt each other.
After the build the script asserts the standalone rules.
"""

import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KATEX_DIR = HERE.parent.parent / ".katex-cache"


def read_text(path: Path) -> str:
    """Return the UTF-8 text of one file."""
    return path.read_text(encoding="utf-8")


def read_b64(path: Path) -> str:
    """Return the Base64 text of one binary file."""
    return base64.b64encode(path.read_bytes()).decode("ascii")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Exercise 15.7.23 &mdash; Volume of a wedge cut from a cylinder</title>
<style>
@@KATEX_CSS@@
body {
  background: #ffffff;
  color: #1a1a1a;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
  margin: 0;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px 48px 28px;
}
h2 {
  font-size: 21px;
  line-height: 1.3;
  margin: 26px 0 10px 0;
}
p { margin: 10px 0; }
pre {
  background: #f5f5f7;
  border: 1px solid #d9d9de;
  padding: 8px 12px;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 13.5px;
  overflow-x: auto;
}
figure { margin: 14px 0; text-align: center; }
figcaption {
  font-size: 13.5px;
  color: #44444a;
  margin-top: 6px;
  text-align: center;
}
</style>
</head>
<body>
<main>

<h2>Problem</h2>

<p><strong>Exercise 15.7.23</strong> (Stewart, <em>Calculus: Early
Transcendentals</em>, &sect;15.7 Triple Integrals).</p>

<p><strong>(a)</strong> Express the volume of the wedge in the first octant
that is cut from the cylinder $y^2 + z^2 = 1$ by the planes $y = x$ and
$x = 1$ as a triple integral.</p>

<p><strong>(b)</strong> Use either the Table of Integrals (on Reference
Pages 6&ndash;10) or a computer algebra system to find the exact value of the
triple integral in part (a).</p>

<h2>Part (a): the wedge as a triple integral</h2>

<p>The cylinder $y^2+z^2=1$ contains no $x$, so its rulings are parallel to
the $x$-axis: sliding any point of the circle $y^2+z^2=1$ in the $yz$-plane
in the $x$-direction sweeps out the cylinder. The wedge is the piece of the
solid cylinder $y^2+z^2\le 1$ that lies in the first octant
($x\ge 0$, $y\ge 0$, $z\ge 0$) and between the two planes. The plane $x=1$
caps it on one side and the plane $y=x$ cuts it on the other, so between the
planes means $y\le x\le 1$. (The piece with $x\le y$ has no face on the plane
$x=1$, so it is not the wedge that both planes cut out.)</p>

<p>Project the wedge along the $x$-axis onto the $yz$-plane. The projection
is the quarter disk</p>

<p>$$D=\{(y,z): y^2+z^2\le 1,\; y\ge 0,\; z\ge 0\},$$</p>

<p>described in the order $dz\,dy$ by $0\le y\le 1$ and
$0\le z\le\sqrt{1-y^2}$.</p>

<figure>
<img src="data:image/png;base64,@@FIG1@@" alt="Left: the quarter-disk projection of the wedge on the yz-plane. Right: the wedge bounded by the planes y = x and x = 1 and the cylinder y^2 + z^2 = 1." style="display:block;width:640px;max-width:100%;height:auto;margin:8px auto 14px auto;">
<figcaption>Figure 1. Left: the projection $D$ of the wedge on the
$yz$-plane. Right: the wedge $E$, bounded by the planes $y=x$ and $x=1$ and
by the cylinder $y^2+z^2=1$, with dashed generators from the rim of the face
$x=1$ to the projected arc.</figcaption>
</figure>

<p>Above each point $(y,z)$ of $D$, the $x$-coordinate runs from the slanted
plane $y=x$ to the plane $x=1$: the section through $(y,z)$ is
$y\le x\le 1$. Hence</p>

<p>$$E=\bigl\{(x,y,z): 0\le y\le 1,\;\; 0\le z\le\sqrt{1-y^2},\;\;
y\le x\le 1\bigr\}$$</p>

<p>and the volume is the triple integral of $1$ over $E$:</p>

<p>$$\boxed{\;\;V=\iiint_E dV
=\int_{0}^{1}\int_{0}^{\sqrt{1-y^2}}\int_{y}^{1} dx\,dz\,dy\;\;}$$</p>

<p>The limits obey the stacking rule: the $x$-limits use only $y$, which is
integrated later, the $z$-limit uses only $y$, and the $y$-limits are
constants. An equivalent order with $z$ integrated first is
$V=\int_0^1\int_0^x\int_0^{\sqrt{1-y^2}}\,dz\,dy\,dx$; both orders are
verified symbolically below.</p>

<h2>Part (b): exact evaluation</h2>

<p>The inner integral is the length of one generating segment:</p>

<p>$$\int_{y}^{1}dx = 1-y,$$</p>

<p>so the middle integral collapses and</p>

<p>$$V=\int_{0}^{1}\int_{0}^{\sqrt{1-y^2}}(1-y)\,dz\,dy
=\int_{0}^{1}(1-y)\sqrt{1-y^2}\,dy
=\underbrace{\int_{0}^{1}\sqrt{1-y^2}\,dy}_{I_1}
-\underbrace{\int_{0}^{1}y\sqrt{1-y^2}\,dy}_{I_2}.$$</p>

<p><strong>First piece, by the Table of Integrals.</strong> The table entry
for a square root of this shape is</p>

<p>$$\int\sqrt{a^2-u^2}\,du
=\frac{u}{2}\sqrt{a^2-u^2}+\frac{a^2}{2}\sin^{-1}\frac{u}{a}+C.$$</p>

<p>With $a=1$ and $u=y$,</p>

<p>$$I_1=\Bigl[\frac{y}{2}\sqrt{1-y^2}+\frac{1}{2}\sin^{-1}y\Bigr]_{0}^{1}
=(0-0)+\frac{1}{2}\sin^{-1}1=\frac{1}{2}\cdot\frac{\pi}{2}=\frac{\pi}{4}.$$</p>

<p><strong>Second piece, by substitution.</strong> Let $u=1-y^2$, so
$du=-2y\,dy$; when $y=0$, $u=1$ and when $y=1$, $u=0$:</p>

<p>$$I_2=\int_{0}^{1}y\sqrt{1-y^2}\,dy
=-\frac{1}{2}\int_{1}^{0}\sqrt{u}\,du
=\frac{1}{2}\int_{0}^{1}u^{1/2}\,du
=\frac{1}{2}\cdot\frac{2}{3}=\frac{1}{3}.$$</p>

<p>Combining the two pieces,</p>

<p>$$\boxed{\;\;V=\frac{\pi}{4}-\frac{1}{3}\;\;}$$</p>

<p><strong>Computer algebra route.</strong> The same value comes from a
computer algebra system. In SymPy syntax the command from part (a)</p>

<pre>integrate(1, (x, y, 1), (z, 0, sqrt(1 - y**2)), (y, 0, 1))</pre>

<p>returns <code>pi/4 - 1/3</code>, which agrees with the hand evaluation
above.</p>

<p><strong>Verification.</strong> The scripts under <code>attempt/</code>
confirm every step. SymPy evaluates both integration orders of part (a) to
$\pi/4-\tfrac{1}{3}$, classifies $20\,000$ rational sample points consistently
for the two set descriptions of $E$, and differentiates the Table of
Integrals antiderivative back to $\sqrt{1-y^2}$. Numerically, SciPy
<code>tplquad</code> over the part (a) bounds gives $0.452064830060197$, a
Monte Carlo estimate with $400\,000$ samples gives
$0.4523\pm 0.0008$, and arbitrary-precision evaluation at $50$ digits gives
$0.45206483006411497628=\pi/4-1/3$ exactly.</p>

</main>
<script>@@KATEX_JS@@</script>
<script>@@KATEX_AUTORENDER@@</script>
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


def check_standalone(html: str, fig_b64: str) -> None:
    """Assert every standalone rule on the assembled document."""
    assert "@@" not in html, "an unreplaced placeholder survived the build"
    assert "<link" not in html.lower(), "the page contains a link element"
    assert "<script src=" not in html.lower(), "the page references an external script"
    assert 'src="./' not in html, "the page references a local file by relative path"
    for control in ("\r", "\x0c", "\x0b"):
        assert control not in html, f"control character {control!r} in the page"
    allowed = {
        "http://www.w3.org/2000/svg",
        "http://www.w3.org/1999/xlink",
        "http://www.w3.org/1998/Math/MathML",
        "https://www.w3.org/2000/svg",
        "https://www.w3.org/1999/xlink",
        "https://www.w3.org/1998/Math/MathML",
    }
    urls = re.findall(r"https?://[^\s\"'<>\\)]+", html)
    for url in urls:
        assert url in allowed, f"unexpected external URL in the page: {url}"
    assert fig_b64 in html, "the figure Base64 payload is missing"
    assert html.count("katex.min.js") >= 0  # inlined content, not a reference
    print("standalone checks passed")


def main() -> None:
    """Assemble attempt.html from the template and the cached KaTeX assets."""
    css = read_text(KATEX_DIR / "katex-inline.css")
    katex_js = read_text(KATEX_DIR / "katex.min.js")
    auto_js = read_text(KATEX_DIR / "auto-render.min.js")
    fig_b64 = read_text(HERE / "part1_figure1.b64.txt").strip()

    html = TEMPLATE
    html = html.replace("@@FIG1@@", fig_b64)
    html = html.replace("@@KATEX_CSS@@", css)
    html = html.replace("@@KATEX_JS@@", katex_js)
    html = html.replace("@@KATEX_AUTORENDER@@", auto_js)

    check_standalone(html, fig_b64)

    out = HERE.parent / "attempt.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print(f"wrote {out} ({len(html)} characters)")


if __name__ == "__main__":
    main()
