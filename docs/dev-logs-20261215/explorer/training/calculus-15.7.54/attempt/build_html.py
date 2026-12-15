"""Build the standalone solution page with inline KaTeX and embedded figures."""

import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
VENDOR = ATTEMPT / "vendor"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Average Value over a Paraboloid</title>
<style>
__KATEX_CSS__
__PAGE_CSS__
</style>
</head>
<body>
<main>
<h2>Problem</h2>
<p>The average value of a function $f(x,y,z)$ over a solid region $E$ is</p>
$$f_{\\mathrm{ave}}=\\frac{1}{V(E)}\\iiint_E f(x,y,z)\\,dV,$$
<p>where $V(E)$ is the volume of $E$. For example, if $\\rho$ is a density function, then $\\rho_{\\mathrm{ave}}$ is the average density of $E$.</p>
<p>Find the average value of the function $f(x,y,z)=x^2z+y^2z$ over the region enclosed by the paraboloid $z=1-x^2-y^2$ and the plane $z=0$.</p>

<h2>Solution</h2>
<p>The plane $z=0$ meets the paraboloid where $1-x^2-y^2=0$. This is the unit circle $x^2+y^2=1$ in the $xy$-plane. The paraboloid opens downward from its vertex $(0,0,1)$. Therefore, the solid region is</p>
$$E=\\{(x,y,z):x^2+y^2\\leq 1,\\ 0\\leq z\\leq 1-x^2-y^2\\}.$$
<p>Its projection onto the $xy$-plane is the unit disk</p>
$$D=\\{(x,y):x^2+y^2\\leq 1\\}.$$
<p>Figure 1 shows the projection $D$ and the solid $E$ above the base disk $z=0$.</p>
<figure>
<img src="data:image/png;base64,__FIGURE_ONE__" alt="The unit disk D in the xy-plane and the solid E below the paraboloid z = 1 - x^2 - y^2.">
<figcaption>Figure 1. Left: the projection $D$ is the unit disk. Right: the solid $E$ is bounded above by $z=1-x^2-y^2$ and below by the disk in the plane $z=0$.</figcaption>
</figure>
<p>Use cylindrical coordinates, $x=r\\cos\\theta$, $y=r\\sin\\theta$, and $z=z$. Then</p>
$$x^2+y^2=r^2,\\qquad dV=r\\,dz\\,dr\\,d\\theta.$$
<p>The solid is described in these coordinates by</p>
$$0\\leq\\theta\\leq 2\\pi,\\qquad 0\\leq r\\leq 1,\\qquad 0\\leq z\\leq 1-r^2.$$
<p>First compute the volume $V(E)$:</p>
$$V(E)=\\int_0^{2\\pi}\\int_0^1\\int_0^{1-r^2} r\\,dz\\,dr\\,d\\theta
=2\\pi\\int_0^1 r(1-r^2)\\,dr
=2\\pi\\left[\\frac{r^2}{2}-\\frac{r^4}{4}\\right]_0^1
=2\\pi\\left(\\frac12-\\frac14\\right)
=\\frac{\\pi}{2}.$$
<p>Next compute the numerator of the average. Since $x^2z+y^2z=(x^2+y^2)z=r^2z$,</p>
$$\\begin{aligned}
\\iiint_E (x^2z+y^2z)\\,dV
&=\\int_0^{2\\pi}\\int_0^1\\int_0^{1-r^2}(r^2z)\\,r\\,dz\\,dr\\,d\\theta\\\\
&=2\\pi\\int_0^1 r^3\\left[\\frac{z^2}{2}\\right]_0^{1-r^2}dr\\\\
&=\\pi\\int_0^1 r^3(1-r^2)^2\\,dr\\\\
&=\\pi\\int_0^1 (r^3-2r^5+r^7)\\,dr\\\\
&=\\pi\\left(\\frac14-\\frac13+\\frac18\\right)
=\\pi\\left(\\frac{6-8+3}{24}\\right)
=\\frac{\\pi}{24}.
\\end{aligned}$$
<p>Divide the triple integral by the volume to find the average value:</p>
$$f_{\\mathrm{ave}}=\\frac{1}{V(E)}\\iiint_E (x^2z+y^2z)\\,dV
=\\frac{\\pi/24}{\\pi/2}
=\\frac{1}{12}.$$
$$\\boxed{f_{\\mathrm{ave}}=\\frac{1}{12}}$$
<p>As an independent check, slice $E$ at a fixed height $z$. The cross-section is a disk with radius squared $1-z$. Its area is $\\pi(1-z)$, and</p>
$$\\iint_{\\text{disk}} (x^2+y^2)\\,dA=\\int_0^{2\\pi}\\int_0^{\\sqrt{1-z}}r^3\\,dr\\,d\\theta
=\\frac{\\pi(1-z)^2}{2}.$$
<p>Integrating these slice quantities from $z=0$ to $z=1$ gives $V(E)=\\pi/2$ and numerator $\\pi/24$, as above. Numerical quadrature gives $V(E)\\approx 1.570796326794897$ and numerator $\\approx 0.130899693899575$. Their ratio is approximately $0.083333333333333$.</p>
</main>
<script>
__KATEX_JS__
</script>
<script>
__AUTO_RENDER_JS__
</script>
<script>
(function () {
  function typeset() {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "$", right: "$", display: false}
      ],
      throwOnError: false
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", typeset);
  } else {
    typeset();
  }
}());
</script>
</body>
</html>
"""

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
h2 {
  margin: 1.35em 0 0.45em 0;
  font-size: 1.22rem;
  line-height: 1.3;
}
h2:first-child { margin-top: 0; }
p { margin: 0.72em 0; }
.katex { font-family: KaTeX_Main, "STIX Two Text", "XITS", Cambria, "Times New Roman", serif; }
.katex-display { margin: 1em 0; overflow-x: auto; overflow-y: hidden; }
figure { margin: 14px 0 18px 0; }
figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: 680px;
  max-width: 100%;
  height: auto;
}
figcaption {
  margin: 0 auto;
  max-width: 680px;
  text-align: center;
  font-size: 13px;
  line-height: 1.45;
  color: #333333;
}
"""


def read_text(path: Path) -> str:
    """Read a UTF-8 text file and normalize line endings."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")


def main() -> None:
    """Assemble the final HTML from the template and local assets."""
    css = read_text(VENDOR / "katex.min.css")
    katex_script = read_text(VENDOR / "katex.min.js")
    auto_render_script = read_text(VENDOR / "auto-render.min.js")
    png_bytes = (ATTEMPT / "part1_figure1.png").read_bytes()
    base64_text = read_text(ATTEMPT / "part1_figure1.b64.txt").strip()

    assert base64.b64decode(base64_text) == png_bytes
    assert "__" not in base64_text
    assert "</style" not in css.lower()
    assert "</script" not in katex_script.lower()
    assert "</script" not in auto_render_script.lower()
    assert "http://" not in css and "https://" not in css

    html = HTML_TEMPLATE.replace("__KATEX_CSS__", css)
    html = html.replace("__PAGE_CSS__", PAGE_CSS.strip())
    html = html.replace("__FIGURE_ONE__", base64_text)
    html = html.replace("__KATEX_JS__", katex_script)
    html = html.replace("__AUTO_RENDER_JS__", auto_render_script)

    assert "__FIGURE_ONE__" not in html
    assert "__KATEX_CSS__" not in html
    assert "__PAGE_CSS__" not in html
    assert "__KATEX_JS__" not in html
    assert "__AUTO_RENDER_JS__" not in html
    assert "\r" not in html and "\x0c" not in html
    assert "<link" not in html.lower()
    assert "<script src" not in html.lower()
    assert 'src="./' not in html
    assert 'src="http' not in html.lower()

    urls = set(re.findall(r"https?://[^\s\"'<>]+", html))
    external_urls = sorted(
        url for url in urls if not url.startswith("http://www.w3.org/")
    )
    assert not external_urls, f"Unexpected external URLs: {external_urls}"

    output = ROOT / "attempt.html"
    output.write_text(html, encoding="utf-8", newline="\n")

    body_without_scripts = html.split("<script>", 1)[0]
    display_count = len(re.findall(r"\$\$(.+?)\$\$", body_without_scripts, re.S))
    figure_count = html.count("<figure>")
    print(f"Wrote {output}")
    print(f"HTML characters: {len(html)}")
    print(f"Display equation blocks: {display_count}")
    print(f"Figures embedded: {figure_count}")
    print(f"External URLs outside allowed namespaces: {len(external_urls)}")


if __name__ == "__main__":
    main()
