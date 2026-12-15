"""Build the standalone solution page with inline KaTeX and embedded figures."""

from __future__ import annotations

import base64
import re
from pathlib import Path
from urllib.request import Request, urlopen

BASE_DIRECTORY = Path(__file__).resolve().parent.parent
ATTEMPT_DIRECTORY = Path(__file__).resolve().parent
KATEX_BASE_URL = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
KATEX_CACHE = BASE_DIRECTORY / ".tmp" / "katex"
KATEX_FILES = {
    "katex.min.css": "katex.min.css",
    "katex.min.js": "katex.min.js",
    "auto-render.min.js": "contrib/auto-render.min.js",
}


def download_file(url: str, destination: Path) -> None:
    """Download one file when the local cache does not hold it."""
    if destination.exists():
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=60) as response:
        destination.write_bytes(response.read())


def inline_katex_css(css_text: str) -> str:
    """Replace each KaTeX font URL with an embedded WOFF2 data URI."""
    font_faces = re.findall(r"@font-face\{[^}]*\}", css_text)

    def replace_face(match: re.Match[str]) -> str:
        """Embed the WOFF2 font in one font-face declaration."""
        block = match.group(0)
        font_reference = re.search(r"url\((fonts/[^)]+\.woff2)\)", block)
        if font_reference is None:
            raise ValueError("A font-face declaration has no WOFF2 source.")
        font_name = Path(font_reference.group(1)).name
        font_url = KATEX_BASE_URL + "fonts/" + font_name
        font_path = KATEX_CACHE / "fonts" / font_name
        download_file(font_url, font_path)
        encoded_font = base64.b64encode(font_path.read_bytes()).decode("ascii")
        embedded_source = f'src:url(data:font/woff2;base64,{encoded_font}) format("woff2")'
        return re.sub(r"src:[^}]+", embedded_source, block)

    inlined_css = re.sub(r"@font-face\{[^}]*\}", replace_face, css_text)
    if "url(fonts/" in inlined_css:
        raise ValueError("A relative font URL remains in the KaTeX stylesheet.")
    return inlined_css


def validate_html(html_text: str, figure_count: int) -> None:
    """Check that the page is standalone and contains the planned content."""
    normalized = html_text.replace(
        "http://www.w3.org/1998/Math/MathML", ""
    ).replace("http://www.w3.org/2000/svg", "")
    if "http://" in normalized or "https://" in normalized:
        raise ValueError("An external URL remains in the page.")
    for forbidden in ("<link", "<script src", 'src="./', "src='./"):
        if forbidden in html_text:
            raise ValueError(f"A forbidden external-resource marker remains: {forbidden}")
    for character in html_text:
        if ord(character) < 32 and character not in "\n\t":
            raise ValueError("A control character remains in the page.")
    if "renderMathInElement" not in html_text or "throwOnError: false" not in html_text:
        raise ValueError("The KaTeX render call is missing.")
    if html_text.count("@font-face") != 20:
        raise ValueError("The inlined KaTeX stylesheet is incomplete.")
    if html_text.count("data:font/woff2;base64,") < 20:
        raise ValueError("The embedded KaTeX fonts are incomplete.")

    main_match = re.search(r"<main>.*?</main>", html_text, flags=re.DOTALL)
    if main_match is None:
        raise ValueError("The main solution column is missing.")
    main_html = main_match.group(0)
    if main_html.count("<img") != figure_count:
        raise ValueError("The embedded figure count differs from the plan.")
    display_count = main_html.count("$$") // 2
    inline_count = len(re.findall(r"(?<!\$)\$(?!\$)[^$]+(?<!\$)\$(?!\$)", main_html))
    print("Display equations:", display_count)
    print("Inline equations:", inline_count)
    print("Embedded figures:", main_html.count("<img"))
    print("Inlined font faces:", html_text.count("data:font/woff2;base64,"))


def main() -> None:
    """Read the figure and KaTeX sources, then write the final page."""
    css_path = KATEX_CACHE / "katex.min.css"
    script_path = KATEX_CACHE / "katex.min.js"
    auto_render_path = KATEX_CACHE / "auto-render.min.js"
    for local_name, remote_path in KATEX_FILES.items():
        download_file(KATEX_BASE_URL + remote_path, KATEX_CACHE / local_name)

    css_text = inline_katex_css(css_path.read_text(encoding="utf-8"))
    katex_script = script_path.read_text(encoding="utf-8").replace("</script", "<\\/script")
    auto_render_script = auto_render_path.read_text(encoding="utf-8").replace(
        "</script", "<\\/script"
    )

    figure_path = ATTEMPT_DIRECTORY / "part1_figure1.png"
    figure_base64_path = ATTEMPT_DIRECTORY / "part1_figure1.b64.txt"
    figure_bytes = figure_path.read_bytes()
    base64_text = figure_base64_path.read_text(encoding="ascii").strip()
    if base64.b64encode(figure_bytes).decode("ascii") != base64_text:
        raise ValueError("The Base64 text does not match the PNG figure.")

    template = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Triple integral solution</title>
<style>
%%KATEX_CSS%%
:root {
  --ink: #1a1a1a;
  --muted: #4b4b4b;
  --rule: #d9d9d9;
  --accent: #4650ff;
  --problem-background: #f7f8ff;
}
html {
  background: #ffffff;
}
body {
  margin: 0;
  background: #ffffff;
  color: var(--ink);
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
p {
  margin: 0 0 0.85em;
}
.problem {
  margin: 2px 0 24px;
  padding: 14px 18px 6px;
  background: var(--problem-background);
  border-left: 3px solid var(--accent);
}
.problem p:last-child {
  margin-bottom: 0.75em;
}
h2 {
  margin: 1.35em 0 0.55em;
  padding-bottom: 0.22em;
  border-bottom: 1px solid var(--rule);
  font-size: 1.25rem;
  font-weight: 600;
  letter-spacing: 0.01em;
}
.katex-display {
  margin: 0.7em 0 0.9em;
}
figure {
  margin: 12px auto 20px;
  padding: 0;
  text-align: center;
}
figure img {
  display: block;
  width: min(100%, 660px);
  height: auto;
  margin: 8px auto 14px auto;
}
figcaption {
  max-width: 660px;
  margin: 0 auto;
  color: var(--muted);
  font-size: 14px;
  line-height: 1.45;
  text-align: left;
}
.answer-note {
  color: var(--muted);
}
@media (max-width: 560px) {
  main {
    padding: 18px 16px;
  }
  body {
    font-size: 15px;
  }
}
</style>
</head>
<body>
<main>
<div class="problem">
<p><strong>Problem.</strong> Evaluate the triple integral.</p>
$$
\iiint_E x\,dV,
$$
<p>where $E$ is bounded by the paraboloid $x=4y^2+4z^2$ and the plane $x=4$.</p>
</div>

<h2>Solution</h2>

<p>Let $D$ be the projection of $E$ onto the $yz$-plane. The two boundary surfaces meet where both equations hold:</p>
$$
4y^2+4z^2=4 \quad\Longleftrightarrow\quad y^2+z^2=1.
$$
<p>Thus $D$ is the closed unit disk $y^2+z^2\le 1$. For each point of $D$, the paraboloid gives the lower limit of $x$, and the plane gives the upper limit. Therefore</p>
$$
E=\{(x,y,z): y^2+z^2\le 1,\; 4(y^2+z^2)\le x\le 4\}.
$$
<p>The projection boundary is the circle $y^2+z^2=1$, and the plane cuts the paraboloid exactly along this circle. Figure 1 shows the projection $D$ on the left and the solid $E$ on the right. The tan disk is the plane $x=4$, and the blue-violet surface is the paraboloid.</p>

<figure>
<img src="data:image/png;base64,%%FIGURE%%" alt="The unit disk D in the yz-plane and the solid E between the paraboloid x = 4 y squared + 4 z squared and the plane x = 4.">
<figcaption><strong>Figure 1.</strong> The projection $D$ is the unit disk in the $yz$-plane. The solid $E$ lies between the paraboloid $x=4y^2+4z^2$ and the plane $x=4$.</figcaption>
</figure>

<p>Use cylindrical coordinates about the $x$-axis. Set $y=r\cos\theta$, $z=r\sin\theta$, and leave $x$ unchanged. Then $y^2+z^2=r^2$, and the volume element is $dV=r\,dx\,dr\,d\theta$. The projection $D$ becomes $0\le r\le 1$ and $0\le\theta\le 2\pi$. For each $(r,\theta)$, the $x$-limits are $4r^2\le x\le 4$.</p>
<p>Since the inner limits depend only on $r$, Fubini's theorem gives</p>
$$
I=\iiint_E x\,dV=\int_0^{2\pi}\int_0^1\int_{4r^2}^{4} x\,r\,dx\,dr\,d\theta.
$$
<p>Evaluate the integral in $x$ first:</p>
$$
\int_{4r^2}^{4} x\,dx
=\left[\frac{x^2}{2}\right]_{4r^2}^{4}
=\frac{16}{2}-\frac{16r^4}{2}
=8(1-r^4).
$$
<p>Substitute this result and integrate in $r$ and $\theta$:</p>
$$
I=\int_0^{2\pi}\int_0^1 8r(1-r^4)\,dr\,d\theta
=16\pi\int_0^1 (r-r^5)\,dr
=16\pi\left(\frac{1}{2}-\frac{1}{6}\right)
=\frac{16\pi}{3}.
$$

<p><strong>Independent check.</strong> At a fixed $x$ between $0$ and $4$, the slice of $E$ is $y^2+z^2\le x/4$, a disk of radius $\sqrt{x}/2$ and area $\pi x/4$. Slicing perpendicular to the $x$-axis gives</p>
$$
\int_0^4 x\left(\frac{\pi x}{4}\right)dx
=\frac{\pi}{4}\left[\frac{x^3}{3}\right]_0^4
=\frac{16\pi}{3}.
$$
<p>The two evaluations agree. Therefore</p>
$$
\boxed{\displaystyle \iiint_E x\,dV=\frac{16\pi}{3}}.
$$
</main>
<script>
%%KATEX_SCRIPT%%
</script>
<script>
%%AUTO_RENDER_SCRIPT%%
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
    html_text = template.replace("%%KATEX_CSS%%", css_text)
    html_text = html_text.replace("%%FIGURE%%", base64_text)
    html_text = html_text.replace("%%KATEX_SCRIPT%%", katex_script)
    html_text = html_text.replace("%%AUTO_RENDER_SCRIPT%%", auto_render_script)
    validate_html(html_text, figure_count=1)

    output_path = BASE_DIRECTORY / "attempt.html"
    output_path.write_text(html_text, encoding="utf-8", newline="\n")
    print("Wrote:", output_path)
    print("Bytes:", output_path.stat().st_size)


if __name__ == "__main__":
    main()
