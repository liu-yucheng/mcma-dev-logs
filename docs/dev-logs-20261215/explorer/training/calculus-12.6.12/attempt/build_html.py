"""Build the standalone solution page from local figure and KaTeX assets."""

import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX = ATTEMPT / "katex"


def inline_katex_css() -> str:
    """Replace every font source in the KaTeX CSS with a WOFF2 data URI."""
    stylesheet = (KATEX / "katex.min.css").read_text(encoding="utf-8")

    def replace_font_face(match: re.Match[str]) -> str:
        block = match.group(0)
        font_match = re.search(r"fonts/([A-Za-z0-9_-]+\.woff2)", block)
        if font_match is None:
            return block
        font_name = font_match.group(1)
        encoded = base64.b64encode((KATEX / "fonts" / font_name).read_bytes()).decode("ascii")
        replacement = f'src:url(data:font/woff2;base64,{encoded}) format("woff2")'
        return re.sub(
            r'src:url\([^)]*\.woff2\) format\("woff2"\)'
            r'(?:,url\([^)]*\) format\("[^"]+"\))+',
            replacement,
            block,
        )

    stylesheet = re.sub(r"@font-face\{[^}]*\}", replace_font_face, stylesheet)
    if "fonts/" in stylesheet:
        raise ValueError("A local font reference survived in the stylesheet.")
    return stylesheet


def build_page() -> str:
    """Assemble the complete standalone HTML document."""
    katex_css = inline_katex_css()
    katex_script = (KATEX / "katex.min.js").read_text(encoding="utf-8")
    auto_render_script = (KATEX / "auto-render.min.js").read_text(encoding="utf-8")
    figure_base64 = (ATTEMPT / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()

    template = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Calculus Solution: Elliptic Cone</title>
<style>
@@KATEX_CSS@@
html {
  background: #ffffff;
}
body {
  margin: 0;
  background: #ffffff;
  color: #1a1a1a;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h2 {
  margin: 1.35rem 0 0.55rem;
  font-size: 1.2rem;
  line-height: 1.3;
  font-weight: 700;
}
p {
  margin: 0 0 0.85rem;
}
.katex-display {
  margin: 0.85rem 0;
}
.figure {
  margin: 10px 0 14px;
  text-align: center;
}
.figure img {
  display: block;
  width: 360px;
  max-width: 100%;
  height: auto;
  margin: 8px auto 14px auto;
}
.answer {
  margin: 1.1rem 0 0.4rem;
  padding: 0.85rem 1rem 0.55rem;
  border: 1px solid #222222;
  background: #ffffff;
}
.answer .katex-display {
  margin: 0.45rem 0;
}
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>Use traces to sketch and identify the surface.</p>
$$9x^2-y^2+z^2=0.$$

<h2>Solution</h2>
<p>Write \(F(x,y,z)=9x^2-y^2+z^2\). The equation contains only quadratic terms, so the surface is centered at the origin. Isolating \(y^2\) gives the standard form</p>
$$y^2=9x^2+z^2,\qquad
\frac{y^2}{1^2}=\frac{x^2}{(1/3)^2}+\frac{z^2}{1^2}.$$
<p>The signs of the three quadratic coefficients are \(+,-,+\), and the equation has no linear terms. This sign pattern gives a real cone, not an ellipsoid or a hyperboloid. The variable \(y\) appears alone on the left, so the cone opens along the \(y\)-axis. We confirm the shape by taking traces in planes parallel to each coordinate plane.</p>

<p><strong>Horizontal traces.</strong> Set \(y=k\), where \(k\) is a real constant. The equation becomes</p>
$$9x^2+z^2=k^2.$$
<p>If \(k=0\), then \(9x^2+z^2=0\), so the trace is the single point \((0,0,0)\). If \(k\ne0\), division by \(k^2\) gives</p>
$$\frac{x^2}{k^2/9}+\frac{z^2}{k^2}=1.$$
<p>This is an ellipse in the plane \(y=k\). Its semiaxis in the \(x\)-direction is \(|k|/3\), and its semiaxis in the \(z\)-direction is \(|k|\). The \(z\)-semiaxis is three times the \(x\)-semiaxis, so the horizontal traces are ellipses, not circles. Both semiaxes grow in direct proportion to \(|k|\), which is the linear growth expected for a cone.</p>

<p><strong>Traces parallel to the \(xy\)-plane.</strong> Set \(z=k\). Then</p>
$$y^2-9x^2=k^2.$$
<p>If \(k=0\), this factors as \((y-3x)(y+3x)=0\), so the trace consists of the two lines \(y=3x\) and \(y=-3x\) in the plane \(z=0\). If \(k\ne0\), the trace is the hyperbola</p>
$$\frac{y^2}{k^2}-\frac{x^2}{k^2/9}=1,$$
<p>which opens along the \(y\)-axis with vertices \((0,\pm|k|,k)\).</p>

<p><strong>Traces parallel to the \(yz\)-plane.</strong> Set \(x=k\). Then</p>
$$y^2-z^2=9k^2.$$
<p>If \(k=0\), this factors as \((y-z)(y+z)=0\), so the trace consists of the two lines \(y=z\) and \(y=-z\) in the plane \(x=0\). If \(k\ne0\), the trace is the hyperbola</p>
$$\frac{y^2}{9k^2}-\frac{z^2}{9k^2}=1,$$
<p>which also opens along the \(y\)-axis, with vertices \((k,\pm3|k|,0)\).</p>

<p>The central trace pairs \(y=\pm3x\) (in \(z=0\)) and \(y=\pm z\) (in \(x=0\)) are straight generators through the vertex. A horizontal trace at \(y=2\) is the ellipse \(\left(x/(2/3)\right)^2+\left(z/2\right)^2=1\), with semiaxes \(2/3\) and \(2\). Figure 1 combines these traces with a pale wireframe of both nappes: the red curve is the horizontal ellipse in \(y=2\), the blue pair is the trace in \(x=0\), and the teal pair is the trace in \(z=0\).</p>

<div class="figure">
<img src="data:image/png;base64,@@FIGURE_BASE64@@" width="360" alt="Trace-based sketch of the elliptic cone 9x^2 - y^2 + z^2 = 0, showing both nappes, the red ellipse y = 2, the blue trace x = 0, and the teal trace z = 0.">
</div>

<p>The sketch shows two nappes that meet at the vertex. The blue and teal lines lie on both nappes and pass through the vertex, while the red ellipse closes around the upper nappe and widens as \(|y|\) increases. For a direct check, with \(s\ge0\) and \(0\le\theta<2\pi\), either nappe has the parameterization</p>
$$\left(x,y,z\right)=\left(\frac{s}{3}\cos\theta,\ \pm s,\ s\sin\theta\right).$$
<p>Substitution gives \(9(s\cos\theta/3)^2-(\pm s)^2+(s\sin\theta)^2=s^2\cos^2\theta-s^2+s^2\sin^2\theta=0\), so this parameterization covers the surface and confirms the linear growth of the elliptical sections.</p>

<div class="answer">
<p>Therefore the surface is an elliptic cone with vertex \((0,0,0)\) and axis the \(y\)-axis:</p>
$$\boxed{\text{Elliptic cone with vertex }(0,0,0)\text{ and axis the }y\text{-axis}}$$
$$\boxed{\frac{y^2}{1^2}=\frac{x^2}{(1/3)^2}+\frac{z^2}{1^2}}$$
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

    replacements = {
        "@@KATEX_CSS@@": katex_css,
        "@@FIGURE_BASE64@@": figure_base64,
        "@@KATEX_SCRIPT@@": katex_script,
        "@@AUTO_RENDER_SCRIPT@@": auto_render_script,
    }
    for marker, value in replacements.items():
        template = template.replace(marker, value)
    return template


def main() -> None:
    """Write attempt.html at the working-directory root."""
    page = build_page()
    destination = ROOT / "attempt.html"
    destination.write_text(page, encoding="utf-8")
    print(f"Wrote {destination} ({len(page):,} characters).")


if __name__ == "__main__":
    main()
