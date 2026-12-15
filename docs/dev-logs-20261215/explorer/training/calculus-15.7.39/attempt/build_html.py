"""Build the standalone solution page with inlined styles, scripts, and figure."""

import base64
from pathlib import Path
import re


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
__KATEX_CSS__
</style>
<style>
:root {
  color-scheme: light;
}
html {
  background: #ffffff;
}
body {
  margin: 0;
  background: #ffffff;
  color: #161616;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 16px;
  line-height: 1.55;
}
.page {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
h2 {
  margin: 1.35em 0 0.45em;
  font-size: 1.28rem;
  font-weight: 700;
  letter-spacing: 0.01em;
}
p {
  margin: 0.72em 0;
}
strong {
  font-weight: 700;
}
.katex {
  font-size: 1.02em;
}
.katex-display {
  margin: 0.85em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 2px 0;
}
.solution-figure {
  margin: 10px 0 18px;
  text-align: center;
}
.solution-figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: 640px;
  max-width: 100%;
  height: auto;
}
.note {
  margin-top: 1.1em;
  color: #333333;
}
@media (max-width: 720px) {
  .page {
    padding: 18px 16px;
  }
}
</style>
</head>
<body>
<main class="page">
<p><strong>Problem.</strong> Find the mass and center of mass of the solid $E$ with the given density function $\\rho$.</p>

<p>The solid $E$ lies under the plane $z=1+x+y$ and above the region in the $xy$-plane bounded by the curves $y=\\sqrt{x}$, $y=0$, and $x=1$. The density is</p>

$$\\rho(x,y,z)=2.$$

<h2>Solution</h2>

<p><strong>1. Describe the base and the solid.</strong> The curves $y=\\sqrt{x}$ and $y=0$ meet at $(0,0)$. The curves $y=\\sqrt{x}$ and $x=1$ meet at $(1,1)$. The curves $y=0$ and $x=1$ meet at $(1,0)$. Since $\\sqrt{x}\\ge 0$ on $[0,1]$, the base region is</p>

$$D=\\left\\{(x,y):0\\le x\\le 1,\\ 0\\le y\\le\\sqrt{x}\\right\\}.$$

<p>For each fixed $(x,y)$ in $D$, a vertical line enters $E$ at $z=0$ and leaves at $z=1+x+y$. Thus</p>

$$E=\\left\\{(x,y,z):0\\le x\\le 1,\\ 0\\le y\\le\\sqrt{x},\\ 0\\le z\\le 1+x+y\\right\\}.$$

<p>Figure 1 shows the base region $D$ in the $xy$-plane and the solid $E$ in the first octant. The curved wall is $x=y^2$, and the upper face lies in the plane $z=1+x+y$.</p>

<figure class="solution-figure">
<img src="data:image/png;base64,__FIGURE1_B64__" alt="Left: the base region D between y equals zero, x equals one, and y equals the square root of x. Right: the solid E under the plane z equals one plus x plus y, with curved wall x equals y squared.">
</figure>

<p><strong>2. Mass.</strong> The mass of a solid with density $\\rho$ is the triple integral of $\\rho$ over the solid:</p>

$$m=\\iiint_E \\rho(x,y,z)\\,dV.$$

<p>Insert the density and the bounds of $E$. Integrate in the order $z$, then $y$, then $x$:</p>

$$\\begin{aligned}
m&amp;=\\int_0^1\\int_0^{\\sqrt{x}}\\int_0^{1+x+y}2\\,dz\\,dy\\,dx\\\\
&amp;=2\\int_0^1\\int_0^{\\sqrt{x}}(1+x+y)\\,dy\\,dx\\\\
&amp;=2\\int_0^1\\left((1+x)\\sqrt{x}+\\frac{x}{2}\\right)dx\\\\
&amp;=2\\int_0^1\\left(x^{1/2}+x^{3/2}+\\frac{x}{2}\\right)dx\\\\
&amp;=2\\left(\\frac{2}{3}+\\frac{2}{5}+\\frac{1}{4}\\right)\\\\
&amp;=2\\cdot\\frac{79}{60}\\\\
&amp;=\\frac{79}{30}.
\\end{aligned}$$

$$\\boxed{\\displaystyle m=\\frac{79}{30}}$$

<p><strong>3. First moments.</strong> The three first moments about the coordinate planes are</p>

$$M_{yz}=\\iiint_E x\\rho\\,dV,\\qquad
M_{xz}=\\iiint_E y\\rho\\,dV,\\qquad
M_{xy}=\\iiint_E z\\rho\\,dV.$$

<p>For $M_{yz}$, insert $\\rho=2$ and integrate $z$ from $0$ to $1+x+y$:</p>

$$\\begin{aligned}
M_{yz}&amp;=2\\int_0^1\\int_0^{\\sqrt{x}}x(1+x+y)\\,dy\\,dx\\\\
&amp;=2\\int_0^1\\left(x^{3/2}+x^{5/2}+\\frac{x^2}{2}\\right)dx\\\\
&amp;=2\\left(\\frac{2}{5}+\\frac{2}{7}+\\frac{1}{6}\\right)\\\\
&amp;=\\frac{179}{105}.
\\end{aligned}$$

<p>For $M_{xz}$, insert $\\rho=2$ and integrate $z$ from $0$ to $1+x+y$:</p>

$$\\begin{aligned}
M_{xz}&amp;=2\\int_0^1\\int_0^{\\sqrt{x}}y(1+x+y)\\,dy\\,dx\\\\
&amp;=2\\int_0^1\\left(\\frac{(1+x)x}{2}+\\frac{x^{3/2}}{3}\\right)dx\\\\
&amp;=\\int_0^1\\left(x+x^2+\\frac{2}{3}x^{3/2}\\right)dx\\\\
&amp;=\\frac{1}{2}+\\frac{1}{3}+\\frac{4}{15}\\\\
&amp;=\\frac{11}{10}.
\\end{aligned}$$

<p>For $M_{xy}$, the $z$-integral is $\\int_0^{1+x+y} z\\,dz=(1+x+y)^2/2$. The factor $2$ in $\\rho=2$ cancels this $1/2$. Thus</p>

$$\\begin{aligned}
M_{xy}&amp;=\\int_0^1\\int_0^{\\sqrt{x}}(1+x+y)^2\\,dy\\,dx\\\\
&amp;=\\int_0^1\\int_0^{\\sqrt{x}}\\left((1+x)^2+2(1+x)y+y^2\\right)dy\\,dx\\\\
&amp;=\\int_0^1\\left((1+x)^2\\sqrt{x}+(1+x)x+\\frac{x^{3/2}}{3}\\right)dx\\\\
&amp;=\\int_0^1\\left(x^{1/2}+\\frac{7}{3}x^{3/2}+x^{5/2}+x+x^2\\right)dx\\\\
&amp;=\\frac{2}{3}+\\frac{14}{15}+\\frac{2}{7}+\\frac{1}{2}+\\frac{1}{3}\\\\
&amp;=\\frac{571}{210}.
\\end{aligned}$$

<p><strong>4. Center of mass.</strong> For a solid with mass $m>0$, the coordinates of the center of mass are</p>

$$\\bar{x}=\\frac{M_{yz}}{m},\\qquad
\\bar{y}=\\frac{M_{xz}}{m},\\qquad
\\bar{z}=\\frac{M_{xy}}{m}.$$

<p>Divide each first moment by $m=79/30$:</p>

$$\\bar{x}=\\frac{179/105}{79/30}
=\\frac{179\\cdot 30}{105\\cdot 79}
=\\frac{358}{553},$$

$$\\bar{y}=\\frac{11/10}{79/30}
=\\frac{11\\cdot 30}{10\\cdot 79}
=\\frac{33}{79},$$

$$\\bar{z}=\\frac{571/210}{79/30}
=\\frac{571\\cdot 30}{210\\cdot 79}
=\\frac{571}{553}.$$

$$\\boxed{\\displaystyle
\\left(\\bar{x},\\bar{y},\\bar{z}\\right)
=\\left(\\frac{358}{553},\\ \\frac{33}{79},\\ \\frac{571}{553}\\right)
}$$

<p class="note">Independent adaptive triple quadrature gives $m\\approx 2.63333$ and
$(\\bar{x},\\bar{y},\\bar{z})\\approx(0.64738,\\ 0.41772,\\ 1.03255)$. These values agree with the exact fractions above.</p>
</main>
<script>
__KATEX_JS__
</script>
<script>
__AUTO_RENDER_JS__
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


def validate_output(html_text: str) -> None:
    """Check that the built page is standalone and includes the expected content."""
    for placeholder in (
        "__KATEX_CSS__",
        "__KATEX_JS__",
        "__AUTO_RENDER_JS__",
        "__FIGURE1_B64__",
    ):
        assert placeholder not in html_text, "A template placeholder remains."
    assert "\x0c" not in html_text, "A form-feed character remains."
    assert "\r" not in html_text, "A carriage-return character remains."
    assert "<link" not in html_text.lower(), "A link element remains."
    assert "<script src" not in html_text.lower(), "An external script remains."
    assert 'src="./' not in html_text, "A relative image source remains."
    assert "https://" not in html_text, "An HTTPS resource URL remains."
    allowed_namespaces = (
        "www.w3.org/1998/Math/MathML",
        "www.w3.org/2000/svg",
    )
    for match in re.finditer(r"http://[^\s\"'<>)]+", html_text):
        url = match.group(0)
        assert any(namespace in url for namespace in allowed_namespaces), (
            f"Unexpected HTTP URL remains: {url}"
        )
    assert html_text.count("data:image/png;base64,") == 1
    assert html_text.count('<img src="data:image/png;base64,') == 1
    assert html_text.count('<figure class="solution-figure">') == 1
    assert "renderMathInElement(document.body" in html_text
    assert "throwOnError: false" in html_text


def main() -> None:
    """Read the assets, insert them into the template, and write attempt.html."""
    figure_path = Path("attempt/part1_figure1.png")
    figure_base64_path = Path("attempt/part1_figure1.b64.txt")
    figure_bytes = figure_path.read_bytes()
    figure_text = figure_base64_path.read_text(encoding="ascii").strip()
    assert base64.b64encode(figure_bytes).decode("ascii") == figure_text

    katex_css = Path("attempt/katex.min.css").read_text(encoding="utf-8")
    katex_script = Path("attempt/katex.min.js").read_text(encoding="utf-8")
    auto_render_script = Path("attempt/auto-render.min.js").read_text(encoding="utf-8")

    html_text = HTML_TEMPLATE.replace("__KATEX_CSS__", katex_css)
    html_text = html_text.replace("__FIGURE1_B64__", figure_text)
    html_text = html_text.replace("__KATEX_JS__", katex_script)
    html_text = html_text.replace("__AUTO_RENDER_JS__", auto_render_script)
    validate_output(html_text)

    output_path = Path("attempt.html")
    output_path.write_text(html_text, encoding="utf-8", newline="\n")
    print("Wrote", output_path, "with", len(html_text), "characters.")
    print("Display math delimiters:", html_text.count("$$") // 2)
    print("Embedded PNG figures:", html_text.count("data:image/png;base64,"))


if __name__ == "__main__":
    main()
