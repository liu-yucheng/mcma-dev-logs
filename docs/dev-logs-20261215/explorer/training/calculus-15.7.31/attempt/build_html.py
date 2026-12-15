"""Build the standalone attempt page with inlined KaTeX, fonts, and figures.

Run from the problem workspace root:  python attempt/build_html.py
The script reads attempt/part1_figure1.png and attempt/part1_figure1.b64.txt,
inlines the KaTeX assets from attempt/.vendor, and writes attempt.html.
"""

from __future__ import annotations

import base64
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
VENDOR = ATTEMPT / ".vendor"


def read_text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def inline_katex_css(css: str) -> str:
    def woff2_to_data(match: re.Match[str]) -> str:
        name = match.group(1)
        font_path = VENDOR / "fonts" / name
        data = base64.b64encode(font_path.read_bytes()).decode("ascii")
        return "url(data:font/woff2;base64," + data + ")"

    css = re.sub(r"url\(fonts/([A-Za-z0-9_-]+\.woff2)\)", woff2_to_data, css)
    css = re.sub(r',url\(fonts/[A-Za-z0-9_-]+\.woff\) format\("woff"\)', "", css)
    css = re.sub(r',url\(fonts/[A-Za-z0-9_-]+\.ttf\) format\("truetype"\)', "", css)
    if "url(fonts/" in css:
        raise SystemExit("unresolved font URL remains in KaTeX CSS")
    return css


def inline_script(js: str) -> str:
    if "</script" in js.lower():
        raise SystemExit("script body contains a closing script tag")
    return js


def load_figure(stem: str) -> str:
    png_path = ATTEMPT / (stem + ".png")
    b64_path = ATTEMPT / (stem + ".b64.txt")
    png_bytes = png_path.read_bytes()
    encoded = base64.b64encode(png_bytes).decode("ascii")
    on_disk = b64_path.read_text(encoding="ascii").strip()
    if on_disk != encoded:
        b64_path.write_text(encoded, encoding="ascii")
        print("Refreshed stale Base64 file:", b64_path.name)
    return "data:image/png;base64," + encoded


KATEX_CSS = inline_katex_css(read_text(VENDOR / "katex.min.css"))
KATEX_JS = inline_script(read_text(VENDOR / "katex.min.js"))
AUTO_RENDER_JS = inline_script(read_text(VENDOR / "auto-render.min.js"))
FIG1 = load_figure("part1_figure1")

PAGE_CSS = """
  html { background: #ffffff; }
  body {
    margin: 0;
    background: #ffffff;
    color: #111111;
    font-family: Cambria, "Times New Roman", Georgia, serif;
    font-size: 15.5px;
    line-height: 1.55;
  }
  main {
    max-width: 900px;
    margin: 0 auto;
    padding: 24px 28px;
  }
  h1 {
    font-size: 23px;
    line-height: 1.3;
    font-weight: 700;
    margin: 4px 0 16px 0;
  }
  h2 {
    font-size: 18.5px;
    line-height: 1.3;
    font-weight: 700;
    margin: 26px 0 10px 0;
    padding-bottom: 3px;
    border-bottom: 1px solid #d8d8d8;
  }
  p { margin: 8px 0 10px 0; }
  .katex-display {
    margin: 0.85em 0;
    overflow-x: auto;
    overflow-y: hidden;
    padding: 2px 0;
  }
  img.fig {
    display: block;
    margin: 8px auto 14px auto;
    width: 680px;
    max-width: 100%;
  }
  p.caption {
    text-align: center;
    font-size: 13.5px;
    color: #333333;
    margin: -4px 0 18px 0;
  }
  strong { font-weight: 700; }
"""

BODY = r"""
<main>
<h1>Six Iterated Integrals for the Solid Bounded by \(y=x^{2}\), \(z=0\), and \(y+2z=4\)</h1>

<h2>The problem</h2>
<p>Express the integral \(\iiint_{E} f(x,y,z)\,dV\) as an iterated integral in six different ways. The solid \(E\) is bounded by the surfaces \(y=x^{2}\), \(z=0\), and \(y+2z=4\). Assume that \(f\) is continuous on \(E\).</p>

<h2>The solid and its three coordinate projections</h2>
<p>Two of the surfaces control the vertical direction. The plane \(y+2z=4\) has the form \(z=\frac{4-y}{2}\). The solid satisfies \(z\ge 0\) and \(y+2z\le 4\). Thus \(0\le z\le \frac{4-y}{2}\), and this interval is nonempty only when \(y\le 4\). The parabolic cylinder supplies \(y\ge x^{2}\). The condition \(x^{2}\le y\le 4\) forces \(|x|\le 2\). Therefore</p>
\[
E=\{(x,y,z): -2\le x\le 2,\ \ x^{2}\le y\le 4,\ \ 0\le z\le \frac{4-y}{2}\}.
\]
<p>The solid has three coordinate projections. Figure 1 shows the solid and all three projections. Each projection controls one family of integration orders.</p>
<img class="fig" src="%%FIG1%%" alt="The solid E above its three coordinate projections D1, D2, and D3">
<p class="caption">Figure 1. The solid \(E\) (top) and its projections \(D_{1}\) in the \(xy\)-plane, \(D_{2}\) in the \(xz\)-plane, and \(D_{3}\) in the \(yz\)-plane (bottom).</p>

<p><strong>Projection \(D_{1}\) on the \(xy\)-plane.</strong> Drop the coordinate \(z\). A point \((x,y)\) belongs to \(D_{1}\) when some \(z\) satisfies the constraints of \(E\). The inequalities \(z\ge 0\) and \(2z\le 4-y\) require \(y\le 4\). Together with \(y\ge x^{2}\), this gives</p>
\[
D_{1}=\{(x,y): -2\le x\le 2,\ \ x^{2}\le y\le 4\}.
\]

<p><strong>Projection \(D_{2}\) on the \(xz\)-plane.</strong> Drop the coordinate \(y\). A point \((x,z)\) belongs to \(D_{2}\) when some \(y\) satisfies \(x^{2}\le y\le 4-2z\). Such a \(y\) exists when \(x^{2}\le 4-2z\). Thus \(0\le z\le \frac{4-x^{2}}{2}\) and \(|x|\le 2\):</p>
\[
D_{2}=\{(x,z): -2\le x\le 2,\ \ 0\le z\le \frac{4-x^{2}}{2}\}.
\]

<p><strong>Projection \(D_{3}\) on the \(yz\)-plane.</strong> Drop the coordinate \(x\). For fixed \((y,z)\), the inequality \(x^{2}\le y\) permits every \(x\) with \(-\sqrt{y}\le x\le \sqrt{y}\). Such an \(x\) exists when \(y\ge 0\). The other two constraints give \(z\ge 0\) and \(y+2z\le 4\). Hence</p>
\[
D_{3}=\{(y,z): 0\le z\le 2,\ \ 0\le y\le 4-2z\}=\{(y,z): 0\le y\le 4,\ \ 0\le z\le \frac{4-y}{2}\}.
\]

<h2>The first family: \(z\) is the inner variable</h2>
<p>Choose \(z\) as the inner variable. Fix \((x,y)\in D_{1}\). The vertical line through this point enters \(E\) at the plane \(z=0\) and leaves \(E\) at the plane \(y+2z=4\). Its limits are \(0\le z\le \frac{4-y}{2}\). The outer double integral runs over \(D_{1}\).</p>
<p>For the order \(dz\,dy\,dx\), take \(x\) as the outer variable. Then \(x\) runs from \(-2\) to \(2\), and \(y\) runs from \(x^{2}\) to \(4\).</p>
\[
\boxed{\int_{-2}^{2}\int_{x^{2}}^{4}\int_{0}^{(4-y)/2} f(x,y,z)\,dz\,dy\,dx}
\]
<p>For the order \(dz\,dx\,dy\), take \(y\) as the outer variable. For fixed \(y\in[0,4]\), the inequality \(x^{2}\le y\) gives \(-\sqrt{y}\le x\le \sqrt{y}\).</p>
\[
\boxed{\int_{0}^{4}\int_{-\sqrt{y}}^{\sqrt{y}}\int_{0}^{(4-y)/2} f(x,y,z)\,dz\,dx\,dy}
\]

<h2>The second family: \(y\) is the inner variable</h2>
<p>Choose \(y\) as the inner variable. Fix \((x,z)\in D_{2}\). On this line, \(y\) starts at the parabolic cylinder \(y=x^{2}\) and ends at the plane \(y=4-2z\). Its limits are \(x^{2}\le y\le 4-2z\). The outer double integral runs over \(D_{2}\).</p>
<p>For the order \(dy\,dz\,dx\), take \(x\) as the outer variable. Then \(x\) runs from \(-2\) to \(2\), and \(z\) runs from \(0\) to \(\frac{4-x^{2}}{2}\).</p>
\[
\boxed{\int_{-2}^{2}\int_{0}^{(4-x^{2})/2}\int_{x^{2}}^{4-2z} f(x,y,z)\,dy\,dz\,dx}
\]
<p>For the order \(dy\,dx\,dz\), take \(z\) as the outer variable. For fixed \(z\in[0,2]\), the condition \(z\le \frac{4-x^{2}}{2}\) is the condition \(x^{2}\le 4-2z\). Thus \(-\sqrt{4-2z}\le x\le \sqrt{4-2z}\).</p>
\[
\boxed{\int_{0}^{2}\int_{-\sqrt{4-2z}}^{\sqrt{4-2z}}\int_{x^{2}}^{4-2z} f(x,y,z)\,dy\,dx\,dz}
\]

<h2>The third family: \(x\) is the inner variable</h2>
<p>Choose \(x\) as the inner variable. Fix \((y,z)\in D_{3}\). The inequality \(x^{2}\le y\) restricts \(x\) to \(-\sqrt{y}\le x\le \sqrt{y}\). The two branches of the parabolic cylinder \(y=x^{2}\) supply these limits. The outer double integral runs over \(D_{3}\).</p>
<p>For the order \(dx\,dy\,dz\), take \(z\) as the outer variable. Then \(z\) runs from \(0\) to \(2\), and \(y\) runs from \(0\) to \(4-2z\).</p>
\[
\boxed{\int_{0}^{2}\int_{0}^{4-2z}\int_{-\sqrt{y}}^{\sqrt{y}} f(x,y,z)\,dx\,dy\,dz}
\]
<p>For the order \(dx\,dz\,dy\), take \(y\) as the outer variable. Then \(y\) runs from \(0\) to \(4\), and \(z\) runs from \(0\) to \(\frac{4-y}{2}\).</p>
\[
\boxed{\int_{0}^{4}\int_{0}^{(4-y)/2}\int_{-\sqrt{y}}^{\sqrt{y}} f(x,y,z)\,dx\,dz\,dy}
\]

<h2>Verification of the bounds</h2>
<p>Each bound follows from two rules. The inner limits are the two values at which the inner line enters and leaves the solid. The outer two limits describe the corresponding projected region. The six orders above are the six permutations of \(x\), \(y\), and \(z\).</p>
<p>First check the volume with \(f=1\). The first order gives</p>
\[
\int_{-2}^{2}\int_{x^{2}}^{4}\frac{4-y}{2}\,dy\,dx
=\frac{1}{4}\int_{-2}^{2}(4-x^{2})^{2}\,dx
=\frac{1}{2}\int_{0}^{2}(16-8x^{2}+x^{4})\,dx
=16-\frac{32}{3}+\frac{16}{5}=\frac{128}{15}.
\]
<p>The other five orders also give \(\frac{128}{15}\). A numerical integration with the continuous integrand \(g(x,y,z)=e^{x}\cos z+\frac{yz}{1+x^{2}}+\sqrt{y+1}\) returns \(26.842066825120\) for all six orders. The largest difference between any two orders is below \(5\times 10^{-14}\). Exact symbolic integration with \(f=yz\) gives \(\frac{2048}{315}\) in all six orders, and \(f=x^{2}-y+z^{2}+1\) gives \(\frac{2944}{945}\). These checks confirm the bounds and the variable order in every boxed formula.</p>
</main>
"""

html_css = "<style>\n" + PAGE_CSS + "\n" + KATEX_CSS + "\n</style>"
body = BODY.replace("%%FIG1%%", FIG1)
body = body.replace("\\(", "$").replace("\\)", "$")
body = body.replace("\\[", "$$").replace("\\]", "$$")

SCRIPT = """
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
"""

page = (
    "<!DOCTYPE html>\n"
    '<html lang="en">\n'
    "<head>\n"
    '<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    "<title>Six Iterated Integrals for the Solid Bounded by y = x^2, z = 0, and y + 2z = 4</title>\n"
    + html_css
    + "\n</head>\n<body>\n"
    + body
    + "\n<script>\n"
    + KATEX_JS
    + "\n</script>\n<script>\n"
    + AUTO_RENDER_JS
    + "\n</script>\n<script>\n"
    + SCRIPT
    + "\n</script>\n</body>\n</html>\n"
)

out_path = ROOT / "attempt.html"
out_path.write_text(page, encoding="utf-8", newline="\n")
print("Wrote", out_path)
print("Figure 1 base64 characters:", len(FIG1))
print("HTML characters:", len(page))
