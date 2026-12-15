"""Build the standalone solution page with embedded KaTeX and figure data.

The script reads the PNG and its Base64 text file, verifies that they agree,
inlines KaTeX 0.16.9 with its WOFF2 fonts, and writes attempt.html.
"""

import base64
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
CACHE = ROOT / ".build_tmp" / "katex-assets"
KATEX_BASE_URL = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
ALLOWED_URLS = (
    "http://www.w3.org/1998/Math/MathML",
    "http://www.w3.org/2000/svg",
)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sketch of the Solid Given by an Iterated Integral</title>
<style>
__KATEX_CSS__
</style>
<style>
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
  padding: 24px 28px 36px 28px;
}
h2 {
  margin: 1.25em 0 0.55em 0;
  font-size: 1.18rem;
  font-weight: 700;
  line-height: 1.3;
}
h2:first-child {
  margin-top: 0;
}
p {
  margin: 0 0 0.9em 0;
}
.display-math {
  margin: 0.85em 0;
  overflow-x: auto;
  overflow-y: hidden;
  text-align: center;
}
.display-math .katex-display {
  margin: 0.35em 0;
}
figure {
  margin: 8px auto 18px auto;
  text-align: center;
}
figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: min(100%, 640px);
  height: auto;
}
.figure-caption {
  margin: 0 0 0.2em 0;
  color: #333333;
  font-size: 0.93rem;
  line-height: 1.4;
}
.boxed-result {
  margin-top: 1.2em;
}
@media (max-width: 640px) {
  main {
    padding: 18px 16px 28px 16px;
  }
  figure img {
    width: 100%;
  }
}
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>Sketch the solid whose volume is given by the iterated integral.</p>
<div class="display-math">
$$
\int_0^1 \int_0^{1-x} \int_0^{2-2z} dy\,dz\,dx .
$$
</div>

<h2>Solution</h2>
<p>
Let $E$ be the solid. The inner integral uses limits for $y$ that depend on $z$. The middle integral uses limits for $z$ that depend on $x$. The outer integral uses constant limits for $x$. Thus the inequalities that define $E$ are
</p>
<div class="display-math">
$$
E=\left\{(x,y,z)\in\mathbb{R}^3:
0\le x\le 1,\quad 0\le z\le 1-x,\quad 0\le y\le 2-2z\right\}.
$$
</div>
<p>
Because $z\ge 0$ and $x+z\le 1$, the value $2-2z$ is nonnegative. Also $x\le 1$ follows from $x+z\le 1$ and $z\ge 0$. We can therefore write the same solid as
</p>
<div class="display-math">
$$
E=\left\{(x,y,z)\in\mathbb{R}^3:
x\ge 0,\quad z\ge 0,\quad x+z\le 1,\quad 0\le y\le 2-2z\right\}.
$$
</div>
<p>
The projection of $E$ on the $xz$-plane is
</p>
<div class="display-math">
$$
D=\left\{(x,z):
0\le x\le 1,\quad 0\le z\le 1-x\right\}.
$$
</div>
<p>
The region $D$ is the triangle with vertices $(0,0)$, $(1,0)$, and $(0,1)$. For each fixed point $(x,z)$ in $D$, the coordinate $y$ runs from the plane $y=0$ to the plane $y=2-2z$. Figure 1 shows this projection in the left panel and the resulting solid in the right panel.
</p>
<figure>
<img src="data:image/png;base64,__FIGURE1_B64__" alt="The triangular projection D in the xz-plane and the oblique rectangular pyramid E.">
<p class="figure-caption">Figure 1. The projection $D$ in the $xz$-plane and the solid $E$.</p>
</figure>
<p>
The boundary of $E$ lies in five planes:
</p>
<div class="display-math">
$$
z=0,\qquad x=0,\qquad y=0,\qquad x+z=1,\qquad y+2z=2.
$$
</div>
<p>
The face $z=0$ is the rectangle $0\le x\le 1$, $0\le y\le 2$. At $z=1$, the inequalities force $x=0$ and $y=0$, so the point $P(0,0,1)$ is a vertex. The other four faces are triangles that join $P$ to the four sides of the rectangle. Therefore $E$ is an oblique rectangular pyramid with base rectangle $[0,1]\times[0,2]$ in the plane $z=0$ and apex $P(0,0,1)$.
</p>
<p>
To sketch the solid, draw the base rectangle with vertices $(0,0,0)$, $(1,0,0)$, $(1,2,0)$, and $(0,2,0)$ in the plane $z=0$. Mark the apex $P(0,0,1)$ on the $z$-axis. Draw the four segments from $P$ to the four base vertices. Their union with the base rectangle forms the pyramid. The five vertices are
</p>
<div class="display-math">
$$
(0,0,0),\quad (1,0,0),\quad (1,2,0),\quad (0,2,0),\quad (0,0,1).
$$
</div>
<p>
As a check, the iterated integral and the pyramid volume formula give the same value:
</p>
<div class="display-math">
$$
\begin{aligned}
\operatorname{Vol}(E)
&=\int_0^1\int_0^{1-x}\int_0^{2-2z} 1\,dy\,dz\,dx \\
&=\int_0^1\int_0^{1-x}(2-2z)\,dz\,dx \\
&=\int_0^1\left[2z-z^2\right]_0^{1-x}dx \\
&=\int_0^1(1-x^2)\,dx
=\left[x-\frac{x^3}{3}\right]_0^1
=\frac{2}{3}.
\end{aligned}
$$
</div>
<p>
The base has area $1\cdot 2=2$, and the perpendicular distance from $P(0,0,1)$ to the plane $z=0$ is $1$. Hence
</p>
<div class="display-math">
$$
\frac{1}{3}(\text{base area})(\text{height})=\frac{1}{3}(2)(1)=\frac{2}{3}.
$$
</div>
<p class="boxed-result">
The sketch is the oblique rectangular pyramid described above, with the following final result.
</p>
<div class="display-math">
$$
\boxed{\;E \text{ is an oblique rectangular pyramid with base } [0,1]\times[0,2]\subset\{z=0\}
\text{ and apex } P(0,0,1).\;}
$$
</div>
<div class="display-math">
$$
\boxed{\;\operatorname{Vol}(E)=\int_0^1\int_0^{1-x}\int_0^{2-2z}dy\,dz\,dx=\frac{2}{3}.\;}
$$
</div>
</main>
<script>
__KATEX_JS__
</script>
<script>
__AUTO_RENDER_JS__
</script>
<script>
(function () {
  function renderAllMathematics() {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "$", right: "$", display: false}
      ],
      throwOnError: false
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", renderAllMathematics);
  } else {
    renderAllMathematics();
  }
})();
</script>
</body>
</html>
"""


def download_asset(relative_path: str) -> bytes:
    """Download one KaTeX asset into the temporary cache with one retry."""
    target = CACHE / relative_path
    if target.exists():
        return target.read_bytes()
    url = KATEX_BASE_URL + relative_path
    last_error = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read()
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            return data
        except Exception as error:  # noqa: BLE001 - retry a failed network request once.
            last_error = error
            if attempt == 1:
                raise
    raise RuntimeError(f"Failed to download {url}") from last_error


def inline_katex_css(css: str) -> tuple[str, int]:
    """Replace every font-face source with embedded WOFF2 data only."""
    font_face_pattern = re.compile(r"@font-face\{([^}]*)\}")
    woff2_pattern = re.compile(r"url\((fonts/[^)]+\.woff2)\)")
    embedded_count = 0

    def replace_face(match: re.Match[str]) -> str:
        nonlocal embedded_count
        body = match.group(1)
        font_match = woff2_pattern.search(body)
        if font_match is None:
            return match.group(0)
        font_path = font_match.group(1)
        encoded = base64.b64encode(download_asset(font_path)).decode("ascii")
        data_uri = f"data:font/woff2;base64,{encoded}"
        new_body = re.sub(
            r'src:url\(fonts/[^)]+\.woff2\) format\("woff2"\),'
            r'url\(fonts/[^)]+\.woff\) format\("woff"\),'
            r'url\(fonts/[^)]+\.ttf\) format\("truetype"\)',
            f'src:url({data_uri}) format("woff2")',
            body,
        )
        if new_body == body:
            raise RuntimeError(f"Could not replace the fallback sources for {font_path}")
        embedded_count += 1
        return "@font-face{" + new_body + "}"

    inlined_css = font_face_pattern.sub(replace_face, css)
    if "url(fonts/" in inlined_css or "format(\"woff\")" in inlined_css:
        raise RuntimeError("KaTeX CSS still contains an external font source")
    return inlined_css, embedded_count


def load_figure() -> str:
    """Read the figure PNG and check it against its Base64 text file."""
    png_bytes = (ATTEMPT / "part1_figure1.png").read_bytes()
    encoded_text = (ATTEMPT / "part1_figure1.b64.txt").read_text(encoding="utf-8").strip()
    if base64.b64decode(encoded_text) != png_bytes:
        raise RuntimeError("The Base64 text file and the PNG file disagree")
    return encoded_text


def validate_html(document: str) -> None:
    """Check the standalone-page requirements before writing the file."""
    lowered = document.lower()
    if "<link" in lowered:
        raise RuntimeError("The page contains a link element")
    if "<script src" in lowered:
        raise RuntimeError("The page contains an external script")
    if 'src="./' in lowered or "src='./" in lowered:
        raise RuntimeError("The page contains a relative source")
    if "\r" in document or "\x0c" in document:
        raise RuntimeError("The page contains a stray control character")
    if "renderMathInElement(document.body" not in document:
        raise RuntimeError("The page does not call renderMathInElement")
    if "DOMContentLoaded" not in document:
        raise RuntimeError("The page does not wait for the document to be ready")
    embedded_images = re.findall(
        r'<img\b[^>]*src="data:image/png;base64,', document, flags=re.IGNORECASE
    )
    if len(embedded_images) != 1:
        raise RuntimeError("The page must contain exactly one embedded figure")
    if document.count("data:image/png;base64,") != 1:
        raise RuntimeError("The figure is not embedded exactly once")
    if "url(fonts/" in document:
        raise RuntimeError("The page still contains an external KaTeX font URL")
    residual = document
    for allowed in ALLOWED_URLS:
        residual = residual.replace(allowed, "")
    if re.search(r"https?://", residual):
        raise RuntimeError("The page contains an unapproved external URL")
    if re.search(r"__[A-Z0-9_]+__", document):
        raise RuntimeError("The page contains an unreplaced template placeholder")
    if "</style" in document.lower().replace("</style>", ""):
        raise RuntimeError("The page contains an extra closing style tag")


def main() -> None:
    """Build attempt.html from the template, KaTeX assets, and figure."""
    css = download_asset("katex.min.css").decode("utf-8")
    inlined_css, embedded_fonts = inline_katex_css(css)
    katex_js = download_asset("katex.min.js").decode("utf-8")
    auto_render_js = download_asset("contrib/auto-render.min.js").decode("utf-8")
    if "</script" in katex_js.lower() or "</script" in auto_render_js.lower():
        raise RuntimeError("A KaTeX script contains a closing script tag")
    figure_b64 = load_figure()

    document = HTML_TEMPLATE
    document = document.replace("__KATEX_CSS__", inlined_css)
    document = document.replace("__KATEX_JS__", katex_js)
    document = document.replace("__AUTO_RENDER_JS__", auto_render_js)
    document = document.replace("__FIGURE1_B64__", figure_b64)
    validate_html(document)

    output_path = ROOT / "attempt.html"
    output_path.write_text(document, encoding="utf-8", newline="\n")
    print(f"wrote {output_path} with {embedded_fonts} embedded KaTeX WOFF2 fonts")
    print(f"HTML size: {len(document.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
