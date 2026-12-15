"""Build the standalone solution page for the trace problem.

The script embeds the KaTeX stylesheet, both KaTeX scripts, and the trace figure.
It writes the finished page to ``attempt.html`` at the working-directory root.
"""

from __future__ import annotations

import base64
import re
from pathlib import Path

ATTEMPT_DIRECTORY = Path(__file__).resolve().parent
ROOT_DIRECTORY = ATTEMPT_DIRECTORY.parent
VENDOR_DIRECTORY = ATTEMPT_DIRECTORY / "vendor"

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Solution: x^2 = y^2 + 4z^2</title>
<style>
@@KATEX_CSS@@
:root {
  --text: #171717;
  --rule: #d9d9d9;
  --panel: #fafafa;
}
* {
  box-sizing: border-box;
}
html {
  background: #ffffff;
}
body {
  margin: 0;
  background: #ffffff;
  color: var(--text);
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
  margin: 1.55em 0 0.55em;
  font-size: 1.25rem;
  font-weight: 700;
  line-height: 1.3;
}
h2:first-child {
  margin-top: 0;
}
p {
  margin: 0 0 0.85em;
}
.katex-display {
  margin: 0.85em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 0.1em 0;
}
.trace-figure {
  display: block;
  width: 380px;
  max-width: 100%;
  height: auto;
  margin: 8px auto 14px auto;
}
table.trace-summary {
  width: 100%;
  margin: 0.9em 0 1.1em;
  border-collapse: collapse;
  font-size: 0.95rem;
}
table.trace-summary th,
table.trace-summary td {
  padding: 0.45em 0.6em;
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  text-align: left;
  vertical-align: middle;
}
table.trace-summary th {
  background: var(--panel);
  font-weight: 700;
}
.display-math {
  margin: 0.85em 0;
}
@media (max-width: 520px) {
  main {
    padding: 18px 16px;
  }
  table.trace-summary {
    display: block;
    overflow-x: auto;
  }
}
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>Use traces to sketch and identify the surface.</p>
<p>$$x^{2}=y^{2}+4z^{2}.$$</p>

<h2>Solution</h2>
<p>A <em>trace</em> of a surface is the curve obtained when one coordinate is held constant. To identify the surface, we find its traces in planes parallel to the three coordinate planes. Let</p>
<p>$$F(x,y,z)=x^{2}-y^{2}-4z^{2}.$$</p>
<p>The surface is the level set $F(x,y,z)=0$.</p>

<p><strong>Traces in planes $x=k$.</strong> Set $x=k$. The surface equation becomes</p>
<p>$$k^{2}=y^{2}+4z^{2}.$$</p>
<p>If $k=0$, then $y^{2}+4z^{2}=0$. A sum of two nonnegative terms is zero only when both terms are zero. Thus $y=z=0$, and the trace is the single point $(0,0,0)$.</p>
<p>If $k\neq 0$, divide the trace equation by $k^{2}$:</p>
<p>$$\frac{y^{2}}{k^{2}}+\frac{z^{2}}{k^{2}/4}=1.$$</p>
<p>This is an ellipse in the plane $x=k$. Its center is $(k,0,0)$. Its semiaxes are $|k|$ in the $y$-direction and $|k|/2$ in the $z$-direction. For example, the plane $x=\frac{3}{2}$ gives an ellipse with semiaxes $\frac{3}{2}$ and $\frac{3}{4}$.</p>

<p><strong>Traces in planes $y=k$.</strong> Set $y=k$. The surface equation becomes</p>
<p>$$x^{2}-4z^{2}=k^{2}.$$</p>
<p>If $k=0$, then $x^{2}-4z^{2}=(x-2z)(x+2z)=0$. The trace consists of the two lines $x=2z$ and $x=-2z$ in the plane $y=0$.</p>
<p>If $k\neq 0$, divide the trace equation by $k^{2}$:</p>
<p>$$\frac{x^{2}}{k^{2}}-\frac{z^{2}}{k^{2}/4}=1.$$</p>
<p>This is a hyperbola in the plane $y=k$. Its center is $(0,k,0)$, its vertices are $(\pm |k|,k,0)$, and it opens along the $x$-direction. Its asymptotes are $x=\pm 2z$. For $y=2$, for example, the trace is</p>
<p>$$\frac{x^{2}}{4}-z^{2}=1.$$</p>
<p>This hyperbola has vertices $(\pm 2,2,0)$ and asymptotes $x=\pm 2z$.</p>

<p><strong>Traces in planes $z=k$.</strong> Set $z=k$. The surface equation becomes</p>
<p>$$x^{2}-y^{2}=4k^{2}.$$</p>
<p>If $k=0$, then $x^{2}-y^{2}=(x-y)(x+y)=0$. The trace consists of the two lines $x=y$ and $x=-y$ in the plane $z=0$.</p>
<p>If $k\neq 0$, divide the trace equation by $4k^{2}$:</p>
<p>$$\frac{x^{2}}{4k^{2}}-\frac{y^{2}}{4k^{2}}=1.$$</p>
<p>This is a hyperbola in the plane $z=k$. Its center is $(0,0,k)$, its vertices are $(\pm 2|k|,0,k)$, and it opens along the $x$-direction. Its asymptotes are $x=\pm y$. For $z=1$, for example, the trace is</p>
<p>$$\frac{x^{2}}{4}-\frac{y^{2}}{4}=1.$$</p>
<p>This hyperbola has vertices $(\pm 2,0,1)$ and asymptotes $x=\pm y$.</p>

<table class="trace-summary">
<thead>
<tr><th>Plane</th><th>Trace equation</th><th>Trace type</th></tr>
</thead>
<tbody>
<tr><td>$x=k$</td><td>$y^{2}+4z^{2}=k^{2}$</td><td>ellipse for $k\neq 0$; point $(0,0,0)$ for $k=0$</td></tr>
<tr><td>$y=k$</td><td>$x^{2}-4z^{2}=k^{2}$</td><td>hyperbola for $k\neq 0$; lines $x=\pm 2z$ for $k=0$</td></tr>
<tr><td>$z=k$</td><td>$x^{2}-y^{2}=4k^{2}$</td><td>hyperbola for $k\neq 0$; lines $x=\pm y$ for $k=0$</td></tr>
</tbody>
</table>

<p>The traces assemble into the surface as follows. The ellipses $x=k$ fix its transverse proportions. Their centers lie on the $x$-axis, and their semiaxes grow in direct proportion to $|k|$. The hyperbolas open along the $x$-axis, and their asymptotes pass through the origin. The figure shows one trace from each family on a pale wireframe of the whole surface: the blue ellipse is the trace in $x=\frac{3}{2}$, the teal hyperbola is the trace in $y=2$, and the red hyperbola is the trace in $z=1$.</p>

<img class="trace-figure" src="data:image/png;base64,@@FIGURE_BASE64@@" alt="Wireframe of x squared equals y squared plus four z squared, with highlighted traces x equals three halves, y equals two, and z equals one">

<p>The wireframe contains the straight lines that join points of the elliptical sections to the origin. These lines show why both nappes meet only at the vertex.</p>

<p><strong>Identification.</strong> Write the equation in standard form:</p>
<p>$$\frac{x^{2}}{1^{2}}=\frac{y^{2}}{1^{2}}+\frac{z^{2}}{(1/2)^{2}}.$$</p>
<p>The general equation of an elliptic cone with axis along the $x$-axis is</p>
<p>$$\frac{x^{2}}{a^{2}}=\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}},\qquad a,b,c&gt;0.$$</p>
<p>Comparison gives $a=1$, $b=1$, and $c=\frac{1}{2}$. Therefore the surface is an elliptic cone with vertex $(0,0,0)$ and axis the $x$-axis. Its transverse semiaxis ratio is $|y|:|z|=1:\frac{1}{2}=2:1$, so every elliptical section is twice as wide in the $y$-direction as in the $z$-direction.</p>

<p>Homogeneity makes the cone structure exact. Replacing $(x,y,z)$ by $(tx,ty,tz)$ multiplies both sides of the equation by $t^{2}$, so each point of the surface lies on a whole line through the origin that is contained in the surface. Every point has the form</p>
<p>$$\bigl(s,\ s\cos\theta,\ \tfrac{s}{2}\sin\theta\bigr),\qquad s\in\mathbb{R},\quad 0\le\theta&lt;2\pi.$$</p>
<p>The sign of $s$ selects the nappe. Since $s$ is arbitrary, the surface is the double cone over the ellipse $y^{2}+4z^{2}=1$ in the plane $x=1$.</p>

<p>The quadratic part $x^{2}-y^{2}-4z^{2}$ has matrix $\operatorname{diag}(1,-1,-4)$. Its eigenvalues are $1,-1,-4$, so the quadratic form is nondegenerate and indefinite. The only critical point is the origin, where $\nabla F=(2x,-2y,-8z)=(0,0,0)$. A nondegenerate quadric with this signature and a nonempty elliptic section at $x=1$ is a double elliptic cone.</p>

<p>The final classification is</p>
<p>$$\boxed{\displaystyle \frac{x^{2}}{1^{2}}=\frac{y^{2}}{1^{2}}+\frac{z^{2}}{(1/2)^{2}}}$$</p>
<p>$$\boxed{\text{Elliptic cone, axis }x,\ \text{vertex }(0,0,0).}$$</p>
</main>

<script>
@@KATEX_JS@@
</script>
<script>
@@AUTO_RENDER_JS@@
</script>
<script>
(function () {
  function renderAllMath() {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "$", right: "$", display: false}
      ],
      throwOnError: false
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", renderAllMath);
  } else {
    renderAllMath();
  }
})();
</script>
</body>
</html>
"""

FONT_SOURCE_PATTERN = re.compile(
    r'src:url\(fonts/([^)]+\.woff2)\) format\("woff2"\),'
    r'url\(fonts/[^)]+\.woff\) format\("woff"\),'
    r'url\(fonts/[^)]+\.ttf\) format\("truetype"\)'
)


def inline_katex_css(raw_css: str) -> str:
    """Embed every woff2 font in the KaTeX stylesheet and drop other fallbacks."""
    def replace_font(match: re.Match[str]) -> str:
        font_name = match.group(1)
        font_path = VENDOR_DIRECTORY / "fonts" / font_name
        if not font_path.is_file():
            raise FileNotFoundError(font_path)
        encoded_font = base64.b64encode(font_path.read_bytes()).decode("ascii")
        return f'src:url(data:font/woff2;base64,{encoded_font}) format("woff2")'

    inlined_css, replacement_count = FONT_SOURCE_PATTERN.subn(replace_font, raw_css)
    if replacement_count != 20:
        raise ValueError(f"Expected 20 KaTeX font rules, found {replacement_count}.")
    if "url(fonts/" in inlined_css:
        raise ValueError("A relative KaTeX font URL remains in the stylesheet.")
    if ".woff)" in inlined_css or ".ttf)" in inlined_css:
        raise ValueError("A woff or truetype fallback remains in the stylesheet.")
    return inlined_css


def read_vendor_asset(name: str) -> str:
    """Read one UTF-8 KaTeX asset from the vendor directory."""
    path = VENDOR_DIRECTORY / name
    if not path.is_file():
        raise FileNotFoundError(path)
    return path.read_text(encoding="utf-8")


def validate_standalone_html(html_text: str, figure_base64: str) -> None:
    """Check that the page has no external resource and embeds its figure."""
    if "\r" in html_text or "\x0c" in html_text:
        raise ValueError("The page contains a carriage return or a form feed.")
    if "<link" in html_text.lower():
        raise ValueError("The page contains a link element.")
    if "<script src" in html_text.lower():
        raise ValueError("The page contains an external script element.")
    if 'src="./' in html_text or "src='./" in html_text:
        raise ValueError("The page contains a relative image source.")
    if "@@" in html_text:
        raise ValueError("An unreplaced template marker remains in the page.")
    if "data:image/png;base64," + figure_base64 not in html_text:
        raise ValueError("The trace figure is not embedded in the page.")
    if "renderMathInElement" not in html_text or "throwOnError: false" not in html_text:
        raise ValueError("The math renderer configuration is missing.")

    allowed_prefixes = (
        "http://www.w3.org/2000/svg",
        "http://www.w3.org/1998/Math/MathML",
    )
    urls = re.findall(r"https?://[^\s\"'<>]+", html_text)
    unexpected_urls = [
        url for url in urls
        if not any(url.startswith(prefix) for prefix in allowed_prefixes)
    ]
    if unexpected_urls:
        raise ValueError(f"Unexpected external URLs: {unexpected_urls[:5]}")


def main() -> None:
    """Read the assets, embed them in the template, and write attempt.html."""
    figure_path = ATTEMPT_DIRECTORY / "part1_figure1.png"
    figure_base64_path = ATTEMPT_DIRECTORY / "part1_figure1.b64.txt"
    figure_base64 = figure_base64_path.read_text(encoding="ascii").strip()
    expected_base64 = base64.b64encode(figure_path.read_bytes()).decode("ascii")
    if figure_base64 != expected_base64:
        raise ValueError("The figure Base64 file does not match the PNG file.")

    katex_css_raw = read_vendor_asset("katex.min.css")
    katex_css = inline_katex_css(katex_css_raw)
    katex_script = read_vendor_asset("katex.min.js")
    auto_render_script = read_vendor_asset("auto-render.min.js")

    for name, content in (
        ("katex.min.js", katex_script),
        ("auto-render.min.js", auto_render_script),
    ):
        if "</script" in content.lower():
            raise ValueError(f"{name} contains a closing script tag sequence.")
    if "</style" in katex_css.lower():
        raise ValueError("The KaTeX stylesheet contains a closing style tag sequence.")

    html_text = HTML_TEMPLATE
    replacements = {
        "@@KATEX_CSS@@": katex_css,
        "@@KATEX_JS@@": katex_script,
        "@@AUTO_RENDER_JS@@": auto_render_script,
        "@@FIGURE_BASE64@@": figure_base64,
    }
    for marker, content in replacements.items():
        if marker not in html_text:
            raise ValueError(f"Template marker {marker} is missing.")
        html_text = html_text.replace(marker, content)

    html_text = html_text.replace("\r\n", "\n").replace("\r", "\n")
    validate_standalone_html(html_text, figure_base64)

    output_path = ROOT_DIRECTORY / "attempt.html"
    output_path.write_text(html_text, encoding="utf-8", newline="\n")
    print("Wrote", output_path)
    print("Page size in bytes:", output_path.stat().st_size)
    print("Embedded font rules:", katex_css.count("data:font/woff2;base64,"))
    print("Embedded figure bytes:", len(base64.b64decode(figure_base64)))


if __name__ == "__main__":
    main()
