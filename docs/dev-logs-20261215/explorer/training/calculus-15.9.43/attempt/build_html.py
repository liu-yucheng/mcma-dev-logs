"""Build the standalone solution page with inlined KaTeX and figure data."""

import base64
import re
import urllib.request
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent.parent
ATTEMPT_DIR = WORKSPACE / "attempt"
BUILD_DIR = WORKSPACE / ".build" / "katex"
FIGURE_PNG = ATTEMPT_DIR / "part1_figure1.png"
FIGURE_BASE64 = ATTEMPT_DIR / "part1_figure1.b64.txt"
OUTPUT_HTML = WORKSPACE / "attempt.html"
KATEX_VERSION = "0.16.9"
KATEX_BASE_URL = (
    "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
)
KATEX_FILES = ("katex.min.css", "katex.min.js", "contrib/auto-render.min.js")


def download_file(url: str, target: Path) -> None:
    """Download one file only when the cached copy is absent."""
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        urllib.request.urlretrieve(url, target)


def ensure_katex_assets() -> dict[str, Path]:
    """Download the required KaTeX files and return their local paths."""
    paths: dict[str, Path] = {}
    for relative_name in KATEX_FILES:
        target = BUILD_DIR / relative_name
        download_file(KATEX_BASE_URL + relative_name, target)
        paths[relative_name] = target

    css_text = paths["katex.min.css"].read_text(encoding="utf-8")
    font_names = sorted(
        set(re.findall(r"url\(fonts/([^)]+\.woff2)\)", css_text))
    )
    for font_name in font_names:
        font_url = KATEX_BASE_URL + "fonts/" + font_name
        download_file(font_url, BUILD_DIR / "fonts" / font_name)
    return paths


def inline_katex_css(css_text: str) -> tuple[str, int]:
    """Replace KaTeX font references with data URIs and drop other formats."""
    pattern = re.compile(
        r'src:url\(fonts/([^)]+\.woff2)\) format\("woff2"\),'
        r'url\([^)]+\) format\("woff"\),'
        r'url\([^)]+\) format\("truetype"\)'
    )

    def replace_source(match: re.Match[str]) -> str:
        font_name = match.group(1)
        font_bytes = (BUILD_DIR / "fonts" / font_name).read_bytes()
        encoded_font = base64.b64encode(font_bytes).decode("ascii")
        return (
            'src:url(data:font/woff2;base64,'
            + encoded_font
            + ') format("woff2")'
        )

    inlined_css, replacement_count = pattern.subn(replace_source, css_text)
    if "url(fonts/" in inlined_css:
        raise RuntimeError("A relative KaTeX font reference remains in the CSS.")
    if 'format("woff")' in inlined_css or 'format("truetype")' in inlined_css:
        raise RuntimeError("A non-woff2 font fallback remains in the CSS.")
    return inlined_css, replacement_count


def encode_figure() -> str:
    """Write the figure Base64 text and return the verified encoded image."""
    figure_bytes = FIGURE_PNG.read_bytes()
    encoded = base64.b64encode(figure_bytes).decode("ascii")
    FIGURE_BASE64.write_text(encoded + "\n", encoding="utf-8", newline="\n")
    stored = FIGURE_BASE64.read_text(encoding="utf-8").strip()
    if stored != encoded:
        raise RuntimeError("The stored figure Base64 text does not match the PNG.")
    return encoded


def build_page() -> None:
    """Inline every resource and write the final standalone HTML file."""
    katex_paths = ensure_katex_assets()
    css_text = katex_paths["katex.min.css"].read_text(encoding="utf-8")
    inlined_css, font_count = inline_katex_css(css_text)
    katex_script = katex_paths["katex.min.js"].read_text(encoding="utf-8")
    auto_render_script = katex_paths["contrib/auto-render.min.js"].read_text(
        encoding="utf-8"
    )
    encoded_figure = encode_figure()

    template = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exercise 43: A Cylinder with a Hemispherical Dome</title>
<style>
%%KATEX_CSS%%
</style>
<style>
html {
  background: #ffffff;
}
body {
  margin: 0;
  color: #161616;
  background: #ffffff;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h1 {
  margin: 0 0 14px;
  font-size: 1.55rem;
  line-height: 1.25;
  font-weight: 700;
}
h2 {
  margin: 28px 0 10px;
  padding-bottom: 4px;
  border-bottom: 1px solid #d6d6d6;
  font-size: 1.28rem;
  line-height: 1.3;
  font-weight: 700;
}
p {
  margin: 0 0 12px;
}
.problem {
  margin: 0 0 18px;
  padding: 12px 16px;
  border-left: 3px solid #444444;
  background: #fafafa;
}
.problem p {
  margin: 0;
}
.katex-display {
  margin: 14px 0 16px;
  overflow-x: auto;
  overflow-y: hidden;
}
pre {
  margin: 12px 0 16px;
  padding: 12px 14px;
  overflow-x: auto;
  border: 1px solid #dddddd;
  background: #f8f8f8;
  font-family: "Cascadia Mono", Consolas, "Liberation Mono", monospace;
  font-size: 0.83rem;
  line-height: 1.45;
  white-space: pre;
}
code {
  font-family: "Cascadia Mono", Consolas, "Liberation Mono", monospace;
  font-size: 0.93em;
}
figure {
  margin: 10px auto 18px;
  text-align: center;
}
figure img {
  display: block;
  width: 840px;
  max-width: 100%;
  height: auto;
  margin: 8px auto 14px auto;
}
figcaption {
  margin-top: 2px;
  color: #555555;
  font-size: 0.9rem;
  line-height: 1.4;
}
@media (max-width: 600px) {
  main {
    padding: 20px 18px;
  }
  body {
    font-size: 15px;
  }
}
</style>
</head>
<body>
<main>
<h1>Exercise 43: A Cylinder with a Hemispherical Dome</h1>
<div class="problem">
<p><strong>Problem.</strong> Use a graphing device to draw a silo consisting of a cylinder with radius $3$ and height $10$, surmounted by a hemisphere.</p>
</div>

<h2>Solution</h2>
<p>Place the axis of the silo on the $z$-axis, with the flat base of the cylinder in the plane $z=0$. The cylinder is the part of the surface</p>
$$
x^2+y^2=9,\qquad 0\le z\le 10.
$$
<p>The hemisphere has radius $3$ and center $(0,0,10)$. It supplies the upper half of the sphere</p>
$$
x^2+y^2+(z-10)^2=9,\qquad z\ge 10.
$$
<p>At $z=10$, both surfaces meet the circle $x^2+y^2=9$. The highest point of the hemisphere is $z=10+3=13$. Thus the silo occupies $0\le z\le 13$ and has radius $3$.</p>

<p>A graphing device needs a parametrization for the two smooth pieces. Let $u$ be the angle around the $z$-axis and let $v$ be the height on the cylinder. The cylinder is</p>
$$
\mathbf r_1(u,v)=(3\cos u,\;3\sin u,\;v),\qquad 0\le u\le 2\pi,\quad 0\le v\le 10.
$$
<p>For the hemisphere, let $\phi$ be the angle from the upward $z$-axis at the center $(0,0,10)$. Then</p>
$$
\mathbf r_2(u,\phi)=(3\sin\phi\cos u,\;3\sin\phi\sin u,\;10+3\cos\phi),\qquad 0\le u\le 2\pi,\quad 0\le \phi\le \frac{\pi}{2}.
$$
<p>Indeed, the hemisphere satisfies $x^2+y^2=9\sin^2\phi$ and $(z-10)^2=9\cos^2\phi$, whose sum is $9$. At $\phi=\pi/2$, the hemisphere gives $z=10$ and $x^2+y^2=9$, so its rim matches the top of the cylinder. At $\phi=0$, it gives the single top point $(0,0,13)$.</p>

<p>For example, Mathematica accepts the following command. The two parametrized surfaces are plotted together, with a boxed frame and the coordinate labels.</p>
<pre><code>Show[
  ParametricPlot3D[{3 Cos[u], 3 Sin[u], v}, {u, 0, 2 Pi}, {v, 0, 10},
    PlotPoints -&gt; 80],
  ParametricPlot3D[{3 Sin[phi] Cos[u], 3 Sin[phi] Sin[u], 10 + 3 Cos[phi]},
    {u, 0, 2 Pi}, {phi, 0, Pi/2}, PlotPoints -&gt; 80],
  Axes -&gt; True, AxesLabel -&gt; {x, y, z}, Boxed -&gt; True,
  PlotRange -&gt; {{-4.2, 4.2}, {-4.2, 4.2}, {-2, 15}},
  BoxRatios -&gt; {8.4, 8.4, 17}, Lighting -&gt; "Neutral"
]</code></pre>
<p>The output is a cylinder of radius $3$ and height $10$ whose top rim joins smoothly to a hemispherical dome. The seam lies at $z=10$, the top lies at $z=13$, and the horizontal coordinate ticks include $\pm 3$. The following figure is the resulting graph.</p>

<figure>
<img src="data:image/png;base64,%%FIGURE_BASE64%%" alt="Four-panel diagram of the silo: (a) assembled CAS view, (b) exploded cylinder and hemisphere with dashed seam circle, (c) axial cross-section as a rectangle plus quarter disk, and (d) radius profile r of z.">
<figcaption>Figure 1. Four views of the same silo. (a) The assembled CAS rendering. (b) Exploded view: the cylinder is shifted down $4$ units, so the two dashed seam rims of radius $3$ and the hemisphere radius $3$ are visible; the dome top remains at $z=13$. (c) Axial cross-section in the $r$–$z$ plane: the rectangle $0\le r\le 3$, $0\le z\le 10$ rotates about the $z$-axis to form the cylinder, and the quarter disk $r^2+(z-10)^2\le 9$, $z\ge 10$ rotates to form the hemisphere. (d) Radius profile $r(z)$: $r=3$ on $0\le z\le 10$ and $r=\sqrt{9-(z-10)^2}$ on $10\le z\le 13$.</figcaption>
</figure>

<p>The graph shows the vertical cylindrical wall with constant radius $3$, the circular seam at height $10$, and the rounded cap reaching height $13$. Panels (b)–(d) isolate that decomposition: the dashed seam circle is the common rim $r=3$ at $z=10$, the cross-section splits into a rectangle and a quarter disk, and the dome radius drops from $3$ to $0$ as $z$ rises from $10$ to $13$. The parametric surfaces cover the required cylinder and hemisphere exactly, so the boxed parametrization below is the full graphing result.</p>

$$
\boxed{
\begin{gathered}
\mathbf r_1(u,v)=(3\cos u,\;3\sin u,\;v),\\
\mathbf r_2(u,\phi)=(3\sin\phi\cos u,\;3\sin\phi\sin u,\;10+3\cos\phi),\\
0\le u\le 2\pi,\quad 0\le v\le 10,\quad 0\le \phi\le \frac{\pi}{2}.
\end{gathered}
}
$$
</main>
<script>
%%KATEX_JS%%
</script>
<script>
%%AUTO_RENDER_JS%%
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

    page = template.replace("%%KATEX_CSS%%", inlined_css)
    page = page.replace("%%KATEX_JS%%", katex_script)
    page = page.replace("%%AUTO_RENDER_JS%%", auto_render_script)
    page = page.replace("%%FIGURE_BASE64%%", encoded_figure)
    if "%%" in page:
        raise RuntimeError("An unresolved template marker remains in the page.")
    control_characters = [
        index for index, character in enumerate(page)
        if ord(character) < 32 and character not in "\n\t"
    ]
    if control_characters:
        raise RuntimeError("A control character remains in the page.")
    if "<link" in page.lower() or "<script src" in page.lower():
        raise RuntimeError("An external resource tag remains in the page.")
    OUTPUT_HTML.write_text(page, encoding="utf-8", newline="\n")
    print("wrote", OUTPUT_HTML.name)
    print("embedded fonts:", font_count)
    print("html bytes:", OUTPUT_HTML.stat().st_size)


if __name__ == "__main__":
    build_page()
