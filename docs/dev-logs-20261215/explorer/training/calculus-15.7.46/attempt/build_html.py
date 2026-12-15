"""Build the standalone solution page from the figure and inlined KaTeX assets."""

import base64
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
KATEX_FOLDER = ROOT / ".build" / "katex"
KATEX_BASE = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"


def fetch_asset(relative_path: str) -> bytes:
    """Return a KaTeX asset from the local build cache, downloading it if needed."""
    target = KATEX_FOLDER / relative_path
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        request = Request(KATEX_BASE + relative_path, headers={"User-Agent": "Mozilla/5.0"})
        target.write_bytes(urlopen(request, timeout=60).read())
    return target.read_bytes()


def inline_katex_stylesheet() -> str:
    """Return KaTeX CSS with every WOFF2 font embedded as a data URI."""
    stylesheet = fetch_asset("katex.min.css").decode("utf-8")
    source_pattern = re.compile(
        r'src:\s*url\((fonts/[^)]+\.woff2)\)\s*format\("woff2"\)'
        r'(?:,\s*url\([^)]*\)\s*format\("[^"]+"\))*(?=[;}])'
    )

    def replace_source(match: re.Match[str]) -> str:
        """Replace one multi-format font source with one embedded WOFF2 source."""
        font_name = Path(match.group(1)).name
        font_bytes = fetch_asset("fonts/" + font_name)
        encoded = base64.b64encode(font_bytes).decode("ascii")
        return 'src:url(data:font/woff2;base64,%s) format("woff2");' % encoded

    inlined = source_pattern.sub(replace_source, stylesheet)
    if "url(fonts/" in inlined:
        raise RuntimeError("A relative KaTeX font URL remains after inlining.")
    return inlined


def build_page() -> Path:
    """Assemble the final standalone page and return its path."""
    image_path = ATTEMPT / "part1_figure1.png"
    encoded_path = ATTEMPT / "part1_figure1.b64.txt"
    image_bytes = image_path.read_bytes()
    encoded_image = encoded_path.read_text(encoding="ascii").strip()
    if base64.b64encode(image_bytes).decode("ascii") != encoded_image:
        raise RuntimeError("The Base64 text does not match the PNG figure.")

    stylesheet = inline_katex_stylesheet()
    katex_script = fetch_asset("katex.min.js").decode("utf-8")
    auto_render_script = fetch_asset("contrib/auto-render.min.js").decode("utf-8")

    template = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
__KATEX_STYLESHEET__
</style>
<style>
html {
  background: #ffffff;
}
body {
  margin: 0;
  color: #191919;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
p {
  margin: 0 0 0.85em;
}
p.lead {
  margin-bottom: 1.0em;
}
.equation {
  margin: 0.55em 0 0.9em;
  padding: 0;
  overflow-x: auto;
  overflow-y: hidden;
}
figure {
  margin: 8px auto 14px auto;
}
figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: 620px;
  max-width: 100%;
  height: auto;
}
.final-box {
  margin-top: 0.5em;
}
</style>
</head>
<body>
<main>
<p class="lead"><strong>Problem.</strong> Assume that the solid has constant density $k$.
Find the moment of inertia about the $z$-axis of the solid cone
$$
\sqrt{x^2+y^2}\le z\le h.
$$</p>

<p class="lead"><strong>Solution.</strong> Let
$$
E=\{(x,y,z):\sqrt{x^2+y^2}\le z\le h\}.
$$
The inequality forces $z\ge 0$. At a fixed height $z$, the horizontal cross-section of $E$ is the disk $x^2+y^2\le z^2$, which has radius $z$.
Because $z$ runs from $0$ to $h$, the projection of $E$ onto the $xy$-plane is the disk
$$
D=\{(x,y):x^2+y^2\le h^2\}.
$$
Figure 1 shows this projection and the solid cone. The cone has its apex at the origin, its top face is the disk $x^2+y^2\le h^2$ in the plane $z=h$, and its curved lateral surface is $z=\sqrt{x^2+y^2}$.</p>

<figure>
<img src="data:image/png;base64,__FIGURE_BASE64__" width="1252" height="541" alt="Projection disk D and the three-dimensional solid cone">
</figure>

<p>For a mass element $dm$ at perpendicular distance $r$ from the $z$-axis, the contribution to the moment of inertia about that axis is $r^2\,dm$.
The density is constant, so $dm=k\,dV$ and
$$
I_z=\iiint_E k(x^2+y^2)\,dV.
$$
Use cylindrical coordinates
$$
x=r\cos\theta,\qquad y=r\sin\theta,\qquad z=z.
$$
Here $x^2+y^2=r^2$ and the volume element is $dV=r\,dr\,d\theta\,dz$.
The defining inequalities give
$$
0\le \theta\le 2\pi,\qquad 0\le z\le h,\qquad 0\le r\le z.
$$
Thus
$$
I_z
= k\int_0^{2\pi}\int_0^h\int_0^z r^2\,(r\,dr\,dz\,d\theta)
= k\int_0^{2\pi}\int_0^h\int_0^z r^3\,dr\,dz\,d\theta.
$$
The inner integral is
$$
\int_0^z r^3\,dr=\frac{z^4}{4}.
$$
Therefore
$$
I_z
= k\int_0^{2\pi}\int_0^h \frac{z^4}{4}\,dz\,d\theta
= 2\pi k\left[\frac{z^5}{20}\right]_0^h
= \frac{\pi k h^5}{10}.
$$
As a check, the volume of the cone is $\pi h^3/3$, so its mass is $M=k\pi h^3/3$.
The result becomes $I_z=\frac{3}{10}Mh^2$, which has the correct units of mass times length squared.</p>

<p class="final-box">$$
\boxed{\displaystyle I_z=\frac{\pi k h^5}{10}}
$$</p>
</main>
<script>
__KATEX_SCRIPT__
</script>
<script>
__AUTO_RENDER_SCRIPT__
</script>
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

    page = template.replace("__KATEX_STYLESHEET__", stylesheet)
    page = page.replace("__FIGURE_BASE64__", encoded_image)
    page = page.replace("__KATEX_SCRIPT__", katex_script)
    page = page.replace("__AUTO_RENDER_SCRIPT__", auto_render_script)
    output_path = ROOT / "attempt.html"
    output_path.write_text(page, encoding="utf-8", newline="\n")
    return output_path


if __name__ == "__main__":
    result = build_page()
    print("wrote", result, result.stat().st_size, "bytes")
