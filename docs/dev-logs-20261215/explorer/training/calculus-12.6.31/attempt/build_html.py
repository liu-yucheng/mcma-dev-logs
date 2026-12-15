"""Build the standalone solution page from the verified figure and KaTeX assets."""

import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX_DIR = ROOT / ".tmp" / "katex"


def inline_katex_css():
    """Return the KaTeX stylesheet with every font embedded as a data URI."""
    css = (KATEX_DIR / "katex.min.css").read_text(encoding="utf-8")

    def replace_font_face(match):
        block = match.group(0)
        woff2 = re.search(r"url\(fonts/([A-Za-z0-9_-]+\.woff2)\)", block)
        if not woff2:
            return block
        font_path = KATEX_DIR / "fonts" / woff2.group(1)
        encoded = base64.b64encode(font_path.read_bytes()).decode("ascii")
        block = re.sub(
            r',url\(fonts/[A-Za-z0-9_-]+\.woff\) format\("woff"\)',
            "",
            block,
        )
        block = re.sub(
            r',url\(fonts/[A-Za-z0-9_-]+\.ttf\) format\("truetype"\)',
            "",
            block,
        )
        return block.replace(
            woff2.group(0),
            "url(data:font/woff2;base64," + encoded + ")",
        )

    css = re.sub(r"@font-face\{[^}]*\}", replace_font_face, css)
    assert "url(fonts/" not in css
    assert ".woff)" not in css
    assert "truetype" not in css
    return css


def read_inline_script(name):
    """Read one local KaTeX script and reject an embedded script terminator."""
    script = (KATEX_DIR / name).read_text(encoding="utf-8")
    assert "</script" not in script.lower()
    assert "sourceMappingURL" not in script
    return script


def build_page():
    """Create attempt.html and run structural checks on the final document."""
    figure_base64 = (ATTEMPT / "part1_figure1.b64.txt").read_text(
        encoding="ascii"
    ).strip()
    assert figure_base64

    katex_css = inline_katex_css()
    katex_script = read_inline_script("katex.min.js")
    auto_render_script = read_inline_script("auto-render.min.js")

    template = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Calculus Solution: Hyperbolic Paraboloid</title>
<style>
@@KATEX_CSS@@
:root {
  color-scheme: light;
}
html {
  background: #ffffff;
}
body {
  margin: 0;
  background: #ffffff;
  color: #171717;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
p {
  margin: 0 0 0.85em 0;
}
h2 {
  margin: 1.2em 0 0.45em 0;
  font-size: 1.22em;
  line-height: 1.25;
}
.problem {
  padding-bottom: 0.2em;
  border-bottom: 1px solid #e4e4e4;
}
.katex-display {
  margin: 0.72em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 0.05em 0;
}
figure {
  margin: 12px 0 16px 0;
  text-align: center;
}
.figure-single {
  display: block;
  margin: 8px auto 14px auto;
  width: 720px;
  max-width: 100%;
  height: auto;
}
figcaption {
  max-width: 660px;
  margin: 0 auto;
  color: #444444;
  font-size: 13.5px;
  line-height: 1.42;
}
.trace-list {
  margin-top: -0.15em;
}
.final-box {
  margin-top: 1.1em;
}
@media (max-width: 640px) {
  main {
    padding: 18px 18px;
  }
  .figure-single {
    width: 100%;
  }
}
</style>
</head>
<body>
<main>
<p class="problem"><strong>Problem.</strong> Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>

$$x^{2}+2y-2z^{2}=0.$$

<h2>Solution</h2>

<p>The variable \(y\) occurs linearly, while \(x\) and \(z\) occur in squares. Solve the equation for \(y\).</p>

$$2y=2z^{2}-x^{2},\qquad y=z^{2}-\frac{x^{2}}{2}.$$

<p>Divide the quadratic terms by their coefficients so that both numerators are squares.</p>

$$\frac{y}{1}=\frac{z^{2}}{1^{2}}-\frac{x^{2}}{(\sqrt{2})^{2}}.$$

<p>This is the standard form</p>

$$\frac{y}{c}=\frac{z^{2}}{a^{2}}-\frac{x^{2}}{b^{2}}$$

<p>of a hyperbolic paraboloid whose symmetry axis is the \(y\)-axis. Here \(a=1\), \(b=\sqrt{2}\), and \(c=1\). The variables \(x\) and \(z\) occur only in squares, so no translation is necessary. The vertex is the origin \((0,0,0)\).</p>

<p>To check the classification, take the traces in planes parallel to the coordinate planes.</p>

$$\begin{aligned}
x=0 &: \quad y=z^{2},\\
z=0 &: \quad y=-\frac{x^{2}}{2},\\
y=k &: \quad z^{2}-\frac{x^{2}}{2}=k.
\end{aligned}$$

<p>The trace \(x=0\) is a parabola that opens in the positive \(y\)-direction. The trace \(z=0\) is a parabola that opens in the negative \(y\)-direction. For \(k\neq 0\), the trace \(y=k\) is a hyperbola. Its branches open along the \(z\)-axis when \(k>0\), and they open along the \(x\)-axis when \(k<0\). For \(k=0\), the trace is the pair of lines \(z=\pm x/\sqrt{2}\).</p>

<p>The two parabolic traces bend in opposite directions, so the origin is a saddle point. Replacing \(x\) with \(-x\) or \(z\) with \(-z\) leaves the equation unchanged. The surface is symmetric about the \(y\)-axis and the coordinate planes \(x=0\) and \(z=0\).</p>

<p>Figure 1 separates the surface into its three central traces. Panel (a) shows a translucent portion of the saddle with the \(y\)-axis vertical. The orange lines form the horizontal trace \(y=0\), the teal curve is the section \(z=0\), and the red curve is the section \(x=0\). Panels (b), (c), and (d) isolate those same traces in the coordinate planes.</p>

<figure>
<img class="figure-single" alt="Four-panel figure of the hyperbolic paraboloid. Panel a shows the translucent saddle with its three central traces. Panel b shows the horizontal trace y equals 0, the two crossing lines z equals plus or minus x over the square root of 2. Panel c shows the section z equals 0, the downward parabola y equals minus x squared over 2. Panel d shows the section x equals 0, the upward parabola y equals z squared." src="data:image/png;base64,@@FIGURE@@">
<figcaption>Figure 1. Four views of \(y=z^{2}-x^{2}/2\). (a) The translucent saddle, with \(y\) vertical, carries the three central traces. (b) The horizontal trace \(y=0\) is the pair of crossing lines \(z=\pm x/\sqrt{2}\) in the \(xz\)-plane. (c) The section \(z=0\) is the downward parabola \(y=-x^{2}/2\) in the \(xy\)-plane. (d) The section \(x=0\) is the upward parabola \(y=z^{2}\) in the \(zy\)-plane. Each trace keeps the same color in all four panels.</figcaption>
</figure>

<p>Read together, the panels show why the origin is a saddle point. In panel (c), \(y=-x^{2}/2\) is largest at the origin and decreases as \(x\) moves away from \(0\). In panel (d), \(y=z^{2}\) is smallest at the origin and increases as \(z\) moves away from \(0\). Panel (b) records the two directions \(z=\pm x/\sqrt{2}\) in the plane \(y=0\). Between these lines \(z^{2}-x^{2}/2<0\); outside them \(z^{2}-x^{2}/2>0\). This sign change in different directions is the saddle behavior.</p>

<p>Therefore, the equation represents a hyperbolic paraboloid, also called a saddle surface. Its vertex is at the origin, and its symmetry axis is the \(y\)-axis.</p>

<div class="final-box">
$$\boxed{\frac{y}{1}=\frac{z^{2}}{1^{2}}-\frac{x^{2}}{(\sqrt{2})^{2}}}$$

$$\boxed{\text{Hyperbolic paraboloid (saddle); vertex }(0,0,0)\text{; axis: the }y\text{-axis.}}$$
</div>
</main>
<script>
@@KATEX_SCRIPT@@
</script>
<script>
@@AUTO_RENDER_SCRIPT@@
</script>
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "\\[", right: "\\]", display: true},
      {left: "\\(", right: "\\)", display: false},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
</script>
</body>
</html>
"""

    body_without_scripts = template.split("@@KATEX_SCRIPT@@", 1)[0]
    display_math = re.findall(r"\$\$(.+?)\$\$", body_without_scripts, flags=re.S)
    inline_math = re.findall(
        r"\\\((.+?)\\\)", body_without_scripts, flags=re.S
    )
    figure_count = body_without_scripts.count("<img ")

    html = (
        template.replace("@@KATEX_CSS@@", katex_css)
        .replace("@@FIGURE@@", figure_base64)
        .replace("@@KATEX_SCRIPT@@", katex_script)
        .replace("@@AUTO_RENDER_SCRIPT@@", auto_render_script)
    )

    output_path = ROOT / "attempt.html"
    output_path.write_text(html, encoding="utf-8", newline="\n")

    assert "<link" not in html.lower()
    assert "<script src" not in html.lower()
    assert 'src="./' not in html
    assert "\r" not in html
    assert "\x0c" not in html
    assert "renderMathInElement" in html
    assert "DOMContentLoaded" in html
    assert figure_count == 1
    assert len(display_math) >= 7
    assert len(inline_math) >= 10

    urls = re.findall(r"https?://[^\s\"'<>)]+", html)
    allowed = {
        "http://www.w3.org/1998/Math/MathML",
        "http://www.w3.org/2000/svg",
    }
    unexpected = sorted({url for url in urls if url not in allowed})
    assert not unexpected, unexpected

    print("Wrote:", output_path)
    print("Bytes:", output_path.stat().st_size)
    print("Display equations in body template:", len(display_math))
    print("Inline math delimiters in body template:", len(inline_math))
    print("Embedded figures:", figure_count)
    print("URLs outside XML namespaces:", len(unexpected))


if __name__ == "__main__":
    build_page()
