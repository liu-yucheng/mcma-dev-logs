"""Build the standalone solution page for the elliptic cylinder problem."""

import base64
import io
import re
import tempfile
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX_BASE = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
KATEX_FILES = ("katex.min.css", "katex.min.js", "contrib/auto-render.min.js")

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Elliptic Cylinder: 4x^2 + y^2 = 4</title>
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
  color: #1b1b1b;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h2 {
  margin: 1.15em 0 0.45em;
  font-size: 1.32rem;
  font-weight: 700;
  line-height: 1.3;
}
main > h2:first-child {
  margin-top: 0.2em;
}
p {
  margin: 0.62em 0;
}
.math-block {
  margin: 14px 0;
  overflow-x: auto;
  overflow-y: hidden;
  text-align: center;
  font-size: 1.04rem;
}
figure {
  margin: 18px auto 20px;
  text-align: center;
}
figure img {
  display: block;
  width: 820px;
  max-width: 100%;
  height: auto;
  margin: 8px auto 14px auto;
}
figure figcaption {
  max-width: 680px;
  margin: 0 auto;
  font-size: 0.93rem;
  color: #333333;
  text-align: center;
}
@media (max-width: 640px) {
  main {
    padding: 18px 18px;
  }
  .math-block {
    font-size: 0.98rem;
  }
  figure img {
    width: 300px;
  }
}
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>Describe and sketch the surface.</p>
<div class="math-block">$$4x^2+y^2=4.$$</div>

<h2>Solution</h2>
<p><strong>1. Identify the free variable.</strong> The equation contains $x$ and
$y$ but no $z$. If $z=k$ is fixed, the intersection with the plane $z=k$ is</p>
<div class="math-block">$$4x^2+y^2=4,\qquad z=k.$$</div>
<p>This is the same ellipse for every value of $k$. The surface therefore
consists of all translates of one ellipse along the $z$-axis.</p>

<p><strong>2. Write the ellipse in standard form.</strong> Divide the equation
by $4$:</p>
<div class="math-block">$$\frac{x^2}{1^2}+\frac{y^2}{2^2}=1.$$</div>
<p>Thus the trace in the $xy$-plane is an ellipse centered at $(0,0)$. Its
semiaxis in the $x$-direction is $1$, so the ellipse meets the $x$-axis at
$(\pm1,0)$. Its semiaxis in the $y$-direction is $2$, so the ellipse meets the
$y$-axis at $(0,\pm2)$.</p>

<p><strong>3. Classify the surface.</strong> The quadratic part $4x^2+y^2$ has
coefficient matrix $\operatorname{diag}(4,1,0)$. Its eigenvalues are $4$, $1$,
and $0$. The two positive eigenvalues produce an ellipse in the $xy$-plane.
The zero eigenvalue corresponds to the free $z$-direction. Because the
equation has no $z$-term, the surface is an <em>elliptic cylinder</em>. Its
axis is the $z$-axis, and it continues without bound in both the positive and
negative $z$-directions.</p>

<p><strong>4. Sketch the surface.</strong> A convenient parametrization is</p>
<div class="math-block">$$\mathbf{r}(u,v)=(\cos u,\;2\sin u,\;v).$$</div>
<p>Here $0\le u\le 2\pi$ and $v\in\mathbb{R}$. For each fixed $u$, the point
moves along the vertical ruling
$(\cos u,2\sin u,v)$, which is parallel to the $z$-axis. For each fixed $v$,
the point moves around the ellipse
$x^2+y^2/4=1$ in the plane $z=v$. Figure 1(a) below shows the portion with
$-1.55\le z\le1.55$. The actual cylinder continues beyond the top and bottom
of this finite sketch. Panels (b)-(d) isolate the cross-section, the parallel
sections, and the rulings that generate the surface.</p>

<figure>
<img src="data:image/png;base64,@@FIGURE_BASE64@@" width="@@FIGURE_WIDTH@@" height="@@FIGURE_HEIGHT@@" alt="Four-panel figure for the elliptic cylinder 4x^2+y^2=4 along the z-axis. Panel (a) shows a translucent portion with the red elliptical slice 4x^2+y^2=4 at z=0. Panel (b) shows the xy-plane cross-section ellipse x^2+y^2/4=1 with semiaxis a=1 along x and semiaxis b=2 along y and with intercepts (1,0), (-1,0), (0,2), and (0,-2). Panel (c) shows parallel elliptical sections at z=-1, 0, and 1. Panel (d) shows four straight rulings parallel to the z-axis at x=1, y=0; x=0, y=2; x=-1, y=0; and x=0, y=-2.">
<figcaption><strong>Figure 1.</strong> (a) A finite portion of the elliptic cylinder with its $z=0$ slice. (b) The same ellipse $x^2+y^2/4=1$ in the $xy$-plane, with semiaxes $a=1$ and $b=2$. (c) Parallel sections at $z=-1,0,1$ are identical ellipses. (d) Four rulings run parallel to the $z$-axis.</figcaption>
</figure>

<p><strong>5. Check.</strong> Substitution of the parametrization gives
$4\cos^2u+4\sin^2u=4$ for every $u$, and the left side does not depend on
$v$. The intercepts at $z=0$ are $(\pm1,0,0)$ and $(0,\pm2,0)$; the section
$y=1.2$ gives $x=\pm0.8$. A numerical sample of 20,000 parameter points gave
maximum residual $8.88\times10^{-16}$, and changing $z$ left the residual
unchanged.</p>

<p>The equation fixes an ellipse in the $xy$-plane and leaves $z$ free.
Translating this ellipse along the $z$-axis produces the cylinder.</p>
<div class="math-block">$$\boxed{\begin{gathered}\text{Elliptic cylinder about the }z\text{-axis}\\[2pt]\frac{x^2}{1^2}+\frac{y^2}{2^2}=1\end{gathered}}$$</div>
</main>
@@KATEX_SCRIPT@@
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
</script>
</body>
</html>
"""


def download(url: str) -> bytes:
    """Return the bytes at the given HTTP URL."""
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def inline_katex_css(css_text: str, scratch: Path) -> str:
    """Replace every KaTeX font URL with a woff2 data URI."""
    font_pattern = re.compile(
        r'src:url\(fonts/([^)]+\.woff2)\) format\("woff2"\),'
        r'url\(fonts/[^)]+\.woff\) format\("woff"\),'
        r'url\(fonts/[^)]+\.ttf\) format\("truetype"\)'
    )
    downloaded = {}

    def replace(match: re.Match[str]) -> str:
        """Return one inlined font-face source rule."""
        filename = match.group(1)
        if filename not in downloaded:
            downloaded[filename] = download(KATEX_BASE + "fonts/" + filename)
        encoded = base64.b64encode(downloaded[filename]).decode("ascii")
        return 'src:url(data:font/woff2;base64,%s) format("woff2")' % encoded

    inlined = font_pattern.sub(replace, css_text)
    if "url(fonts/" in inlined or ".woff" in inlined or ".ttf" in inlined:
        raise RuntimeError("A KaTeX font URL was not inlined.")
    return inlined


def validate_figure(png_bytes: bytes) -> tuple[int, int]:
    """Check the embedded PNG and return its width and height."""
    image = Image.open(io.BytesIO(png_bytes))
    if image.format != "PNG" or image.mode != "RGB":
        raise RuntimeError("The figure is not an RGB PNG.")
    return image.size


def main() -> None:
    """Assemble attempt.html from the figure and the downloaded KaTeX assets."""
    figure_path = ATTEMPT / "part1_figure1.png"
    base64_path = ATTEMPT / "part1_figure1.b64.txt"
    output_path = ROOT / "attempt.html"

    png_bytes = figure_path.read_bytes()
    width, height = validate_figure(png_bytes)
    figure_text = base64_path.read_text(encoding="ascii").strip()
    if base64.b64decode(figure_text) != png_bytes:
        raise RuntimeError("The Base64 text does not match the PNG figure.")

    with tempfile.TemporaryDirectory(prefix=".katex-", dir=str(ROOT)) as temp_name:
        scratch = Path(temp_name)
        downloaded = {}
        for name in KATEX_FILES:
            downloaded[name] = download(KATEX_BASE + name)
            scratch.joinpath(Path(name).name).write_bytes(downloaded[name])
        css_text = downloaded["katex.min.css"].decode("utf-8")
        katex_script = downloaded["katex.min.js"].decode("utf-8")
        auto_render_script = downloaded["contrib/auto-render.min.js"].decode("utf-8")

    inlined_css = inline_katex_css(css_text, scratch)
    script_block = "<script>\n%s\n</script>\n<script>\n%s\n</script>" % (
        katex_script,
        auto_render_script,
    )
    page = PAGE_TEMPLATE.replace("@@KATEX_CSS@@", inlined_css)
    page = page.replace("@@FIGURE_BASE64@@", figure_text)
    page = page.replace("@@FIGURE_WIDTH@@", str(width))
    page = page.replace("@@FIGURE_HEIGHT@@", str(height))
    page = page.replace("@@KATEX_SCRIPT@@", script_block)
    output_path.write_text(page, encoding="utf-8", newline="\n")

    print("Wrote", output_path)
    print("Figure size: %d x %d pixels" % (width, height))
    print("Page size: %d characters" % len(page))
    print("Inline font faces:", page.count("data:font/woff2;base64,"))
    print("Display math delimiters:", page.count("$$") // 2)


if __name__ == "__main__":
    main()
