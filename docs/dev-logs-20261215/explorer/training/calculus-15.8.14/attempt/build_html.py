"""Build the standalone solution page with inlined KaTeX and figures."""

import base64
import re
from pathlib import Path
import urllib.request

ATTEMPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = ATTEMPT_DIR.parent
KATEX_DIR = ROOT_DIR / ".build" / "katex"
KATEX_BASE = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
FONT_PATTERN = re.compile(
    r'@font-face\{font-family:(?P<family>[^;]+);font-style:(?P<style>[^;]+);'
    r'font-weight:(?P<weight>[^;]+);src:url\(fonts/(?P<file>[^)]+\.woff2)\) '
    r'format\("woff2"\),url\([^)]+\) format\("woff"\),url\([^)]+\) format\("truetype"\)\}'
)


def download(relative_path: str) -> Path:
    """Download one KaTeX asset into the temporary build directory."""
    target = KATEX_DIR / relative_path
    if target.exists():
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(KATEX_BASE + relative_path)
    with urllib.request.urlopen(request, timeout=30) as response:
        target.write_bytes(response.read())
    return target


def inline_katex_css() -> str:
    """Return the KaTeX stylesheet with every WOFF2 font embedded."""
    css = download("katex.min.css").read_text(encoding="utf-8")
    match_count = 0

    def replace_font(match: re.Match[str]) -> str:
        """Embed one font file and drop its WOFF and TrueType fallbacks."""
        nonlocal match_count
        font_file = download("fonts/" + match.group("file")).read_bytes()
        encoded = base64.b64encode(font_file).decode("ascii")
        match_count += 1
        return (
            f'@font-face{{font-family:{match.group("family")};'
            f'font-style:{match.group("style")};font-weight:{match.group("weight")};'
            f'src:url(data:font/woff2;base64,{encoded}) format("woff2")}}'
        )

    css = FONT_PATTERN.sub(replace_font, css)
    if match_count != 20:
        raise RuntimeError(f"Expected 20 font faces, found {match_count}")
    if "url(fonts/" in css or 'format("woff")' in css or 'format("truetype")' in css:
        raise RuntimeError("A font fallback survived in the KaTeX stylesheet")
    return css


def read_script(relative_path: str) -> str:
    """Return one downloaded KaTeX script as text."""
    return download(relative_path).read_text(encoding="utf-8")


def image_data_uri() -> str:
    """Return the figure PNG as one data URI."""
    png = ATTEMPT_DIR / "part1_figure1.png"
    encoded = (ATTEMPT_DIR / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()
    if base64.b64decode(encoded) != png.read_bytes():
        raise RuntimeError("The Base64 text does not match the PNG figure")
    return "data:image/png;base64," + encoded


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Solid enclosed by two paraboloids</title>
<style>
{{KATEX_CSS}}
</style>
<style>
html {
  background: #ffffff;
}
body {
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: #111111;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
.statement {
  margin: 0 0 18px 0;
}
h2 {
  margin: 26px 0 10px 0;
  font-size: 1.25rem;
  font-weight: 700;
  line-height: 1.3;
}
p {
  margin: 0 0 1em 0;
}
.lead {
  font-weight: 700;
  margin: 1.35em 0 0.55em 0;
}
.katex-display {
  margin: 0.9em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 2px 0;
}
pre {
  margin: 10px 0 14px 0;
  padding: 12px 14px;
  background: #f7f7f5;
  border-left: 3px solid #b8aa99;
  border-radius: 2px;
  overflow-x: auto;
}
code {
  font-family: Consolas, "DejaVu Sans Mono", monospace;
  font-size: 13px;
  line-height: 1.45;
}
.figure {
  margin: 0;
  padding: 0;
}
.figure img {
  display: block;
  width: 100%;
  max-width: 900px;
  height: auto;
  margin: 8px auto 10px auto;
  border: 0;
}
.figure figcaption {
  margin: 0 4px 18px 4px;
  font-size: 15px;
  line-height: 1.48;
  color: #222222;
}
.answer {
  margin-top: 16px;
}
@media (max-width: 640px) {
  main {
    padding: 18px 18px;
  }
  body {
    font-size: 15.5px;
  }
}
</style>
</head>
<body>
<main>
<p class="statement"><strong>Problem.</strong> Use a graphing device to draw the solid enclosed by the paraboloids
$$z=x^2+y^2 \qquad\text{and}\qquad z=5-x^2-y^2.$$</p>

<h2>Solution</h2>

<p>Both paraboloids are circular and have the \(z\)-axis as their common axis. In cylindrical coordinates, where \(x=r\cos\theta\), \(y=r\sin\theta\), and \(r\ge 0\), their equations are
$$z=r^2 \qquad\text{and}\qquad z=5-r^2.$$
The first surface opens upward from the vertex \((0,0,0)\). The second surface opens downward from the vertex \((0,0,5)\).</p>

<p class="lead">The common rim.</p>
<p>A point belongs to both boundary surfaces only when the two heights are equal. Thus
$$r^2=5-r^2 \quad\Longrightarrow\quad 2r^2=5 \quad\Longrightarrow\quad r=\sqrt{\frac{5}{2}}=\frac{\sqrt{10}}{2}.$$
At this radius, the common height is
$$z=r^2=\frac{5}{2}.$$
Therefore the two paraboloids meet in the circle
$$\left\{(x,y,z):x^2+y^2=\frac{5}{2},\ z=\frac{5}{2}\right\}.$$
For fixed \((r,\theta)\), the vertical segment between the surfaces exists when the lower height does not exceed the upper height:
$$r^2\le 5-r^2 \quad\Longleftrightarrow\quad r^2\le\frac{5}{2}.$$
Hence the projection of the solid onto the \(xy\)-plane is the closed disk \(D:x^2+y^2\le 5/2\). Over every point of \(D\), the solid runs from the lower paraboloid to the upper paraboloid.</p>

<p class="lead">Graphing-device command and output.</p>
<p>A computer algebra system can draw both caps over the common disk. For example, Mathematica accepts the following command. The parameters are the cylindrical radius \(r\) and the angle \(t\).</p>
<pre><code>ParametricPlot3D[
  {{r Cos[t], r Sin[t], r^2},
   {r Cos[t], r Sin[t], 5 - r^2}},
  {r, 0, Sqrt[5/2]}, {t, 0, 2 Pi},
  AxesLabel -> {x, y, z}, Mesh -> 20,
  PlotPoints -> 40, PlotRange -> All,
  BoxRatios -> Automatic]</code></pre>
<p>The output contains two circular caps. They meet along the circle \(z=5/2\), \(x^2+y^2=5/2\), so together they form the closed boundary of one solid. The solid is widest at this rim and tapers to the vertices \((0,0,0)\) and \((0,0,5)\). The four panels below connect the CAS-style rendering to the two individual bounding surfaces, a meridian slice, and the horizontal-slice radius.</p>

<figure class="figure">
<img src="{{FIGURE_DATA_URI}}" alt="Four-panel figure. (a) CAS-style rendering of the closed solid between z equals x squared plus y squared and z equals 5 minus x squared minus y squared. (b) The two translucent paraboloids crossing on the circle x squared plus y squared equals 5/2 at z equals 5/2. (c) Meridian cross-section in the r-z plane with the lens between z equals r squared and z equals 5 minus r squared shaded. (d) Horizontal-slice radius plotted against z, rising to the square root of 5/2 at z equals 5/2 and then falling.">
<figcaption><strong>Geometric understanding.</strong> Panel (a) keeps the CAS-style solid, with the dark circle marking the common rim. Panel (b) shows the two translucent paraboloids separately, \(z=x^2+y^2\) in blue and \(z=5-x^2-y^2\) in red; the surfaces extend slightly past the rim so that their crossing is visible, and they meet exactly on the circle \(x^2+y^2=5/2,\ z=5/2\). Panel (c) slices the solid by a half-plane of constant angle. In the \(r\)-\(z\) plane the two curves bound the shaded lens \(0\le r\le\sqrt{5/2}\), \(r^2\le z\le 5-r^2\). Panel (d) plots the horizontal-slice radius \(\rho(z)=\min\{\sqrt{z},\sqrt{5-z}\}\): it grows from \(0\) at \(z=0\) to the maximum \(\sqrt{5/2}\approx 1.58\) at \(z=5/2\), then shrinks to \(0\) at \(z=5\).</figcaption>
</figure>

<p class="lead">Shape from horizontal sections.</p>
<p>At height \(z\), the lower paraboloid gives \(r=\sqrt{z}\), and the upper paraboloid gives \(r=\sqrt{5-z}\). The horizontal section is a disk when \(0\le z\le 5\), and its radius is
$$\rho(z)=\min\left\{\sqrt{z},\sqrt{5-z}\right\}.$$
Thus the radius increases from \(0\) at \(z=0\) to \(\sqrt{5/2}\) at \(z=5/2\), and then decreases to \(0\) at \(z=5\). This profile confirms the lens-like shape shown in the figure.</p>

<p class="lead">Independent check by volume.</p>
<p>The cylindrical description gives the volume
$$V=\int_{0}^{2\pi}\int_{0}^{\sqrt{5/2}}\int_{r^2}^{5-r^2}r\,dz\,dr\,d\theta
=2\pi\int_{0}^{\sqrt{5/2}}r(5-2r^2)\,dr.$$
The antiderivative is \(\frac{5}{2}r^2-\frac{1}{2}r^4\). Since \(r^2=5/2\) at the upper endpoint,
$$V=2\pi\left(\frac{5}{2}\cdot\frac{5}{2}-\frac{1}{2}\cdot\frac{25}{4}\right)
=2\pi\left(\frac{25}{4}-\frac{25}{8}\right)=\frac{25\pi}{4}.$$
A second check uses the horizontal sections directly:
$$V=\pi\int_{0}^{5/2}z\,dz+\pi\int_{5/2}^{5}(5-z)\,dz
=\pi\frac{25}{8}+\pi\frac{25}{8}=\frac{25\pi}{4}.$$
The two calculations agree, and their boundary values match the common rim found above.</p>

<p class="lead">Final result.</p>
<div class="answer">
$$\boxed{\begin{aligned}
S&=\left\{(r,\theta,z):0\le r\le\frac{\sqrt{10}}{2},\ 0\le\theta\le 2\pi,\ r^2\le z\le 5-r^2\right\}\\[2pt]
&=\left\{(x,y,z):x^2+y^2\le\frac{5}{2},\ x^2+y^2\le z\le 5-x^2-y^2\right\}
\end{aligned}}$$
$$\boxed{V=\frac{25\pi}{4}}$$
</div>

<p>The two paraboloids bound one closed, lens-shaped solid with vertices at \((0,0,0)\) and \((0,0,5)\). Its widest cross-section is the disk of radius \(\sqrt{10}/2\) in the plane \(z=5/2\).</p>
</main>

<script>
{{KATEX_JS}}
</script>
<script>
{{AUTO_RENDER_JS}}
</script>
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "\\[", right: "\\]", display: true},
      {left: "$", right: "$", display: false},
      {left: "\\(", right: "\\)", display: false}
    ],
    throwOnError: false
  });
});
</script>
</body>
</html>
"""


def main() -> None:
    """Write the complete standalone page and report its resource counts."""
    html = HTML_TEMPLATE
    html = html.replace("{{KATEX_CSS}}", inline_katex_css())
    html = html.replace("{{KATEX_JS}}", read_script("katex.min.js"))
    html = html.replace("{{AUTO_RENDER_JS}}", read_script("contrib/auto-render.min.js"))
    html = html.replace("{{FIGURE_DATA_URI}}", image_data_uri())

    output = ROOT_DIR / "attempt.html"
    output.write_text(html, encoding="utf-8", newline="\n")

    figure_count = html.count('src="data:image/png;base64,')
    display_count = html.count("$$")
    print("wrote", output)
    print("bytes", len(html.encode("utf-8")))
    print("embedded figures", figure_count)
    print("display delimiters", display_count)


if __name__ == "__main__":
    main()
