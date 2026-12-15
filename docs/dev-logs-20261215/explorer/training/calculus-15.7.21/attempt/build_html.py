"""Build the standalone solution page from local assets."""

from pathlib import Path

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Volume of a Solid by a Triple Integral</title>
<style>
{{KATEX_CSS}}
</style>
<style>
html { background: #ffffff; }
body {
  margin: 0;
  background: #ffffff;
  color: #161616;
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px;
}
p { margin: 0 0 0.85em 0; }
h2 {
  font-size: 1.15rem;
  font-weight: 700;
  margin: 1.2em 0 0.55em 0;
}
.problem {
  padding: 0 0 0.7em 0;
  border-bottom: 1px solid #dddddd;
}
.nowrap { white-space: nowrap; }
.solution-figure {
  margin: 8px auto 14px auto;
  text-align: center;
}
.solution-figure img {
  display: block;
  margin: 8px auto 14px auto;
  width: 650px;
  max-width: 100%;
  height: auto;
}
.katex-display {
  margin: 0.85em 0;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 2px 0;
}
.answer {
  margin: 1.05em 0 0.35em 0;
  padding: 0.15em 0;
}
@media (max-width: 720px) {
  main { padding: 18px 16px; }
  .solution-figure img { width: 100%; }
}
</style>
</head>
<body>
<main>
<p class="problem"><strong>Problem.</strong> Use a triple integral to find the volume of the solid enclosed by the cylinder $y=x^2$ and the planes $z=0$ and <span class="nowrap">$y+z=1$</span>.</p>

<h2>Solution</h2>

<p>Let $E$ be the solid. The two planes satisfy $0\le z\le 1-y$, so every point of $E$ has $y\le 1$. The cylinder $y=x^2$ is a parabolic cylinder whose rulings are parallel to the $z$-axis. The bounded piece lies on the side $y\ge x^2$. Indeed, the other side permits arbitrarily negative $y$ and therefore arbitrarily large $z=1-y$. On the bounded side, $x^2\le y\le 1$, and hence $-1\le x\le 1$. Thus
$$E=\left\{(x,y,z): -1\le x\le 1,\quad x^2\le y\le 1,\quad 0\le z\le 1-y\right\}.$$</p>

<p>The projection of $E$ onto the $xy$-plane is
$$D=\left\{(x,y): -1\le x\le 1,\quad x^2\le y\le 1\right\}.$$
Figure 1 shows $D$ on the left and the solid $E$ on the right. The curved blue-violet face is part of the cylinder $y=x^2$. The two tan faces are the planes $z=0$ and $z=1-y$. They meet along the line $y=1$, $z=0$.</p>

<figure class="solution-figure">
<img src="data:image/png;base64,{{FIGURE_1_B64}}" width="1372" height="551" alt="Projection D in the xy-plane and the solid E bounded by y = x^2, z = 0, and y + z = 1.">
</figure>

<p>Inside $E$, the variable $z$ runs from the lower plane $z=0$ to the upper plane $z=1-y$. For each fixed $y$, the cylinder gives $-\sqrt{y}\le x\le \sqrt{y}$, or equivalently we may integrate first with respect to $y$ over $x^2\le y\le 1$. We use the latter order, so the limits are
$$V=\iiint_E 1\,dV=\int_{-1}^{1}\int_{x^2}^{1}\int_{0}^{1-y} dz\,dy\,dx.$$</p>

<p>Evaluate the inner integral first:
$$\int_{0}^{1-y} dz=1-y.$$
Then
$$\int_{x^2}^{1}(1-y)\,dy
=\left[y-\frac{y^2}{2}\right]_{x^2}^{1}
=\frac{1}{2}-x^2+\frac{x^4}{2}.$$</p>

<p>The remaining integrand is even in $x$, so the outer integral is twice the integral from $0$ to $1$:
$$V=\int_{-1}^{1}\left(\frac{1}{2}-x^2+\frac{x^4}{2}\right)dx
=2\int_{0}^{1}\left(\frac{1}{2}-x^2+\frac{x^4}{2}\right)dx.$$
Integrating term by term gives
$$V=2\left[\frac{x}{2}-\frac{x^3}{3}+\frac{x^5}{10}\right]_{0}^{1}
=2\left(\frac{1}{2}-\frac{1}{3}+\frac{1}{10}\right)
=2\left(\frac{4}{15}\right)
=\frac{8}{15}.$$</p>

<p>As an independent check, integrate in the order $dx\,dy\,dz$. At height $z$, the section has $0\le y\le 1-z$ and $-\sqrt{y}\le x\le\sqrt{y}$. Thus
$$V=\int_{0}^{1}\int_{0}^{1-z}\int_{-\sqrt{y}}^{\sqrt{y}} dx\,dy\,dz
=\int_{0}^{1}\int_{0}^{1-z}2\sqrt{y}\,dy\,dz
=\int_{0}^{1}\frac{4}{3}(1-z)^{3/2}\,dz
=\frac{8}{15}.$$
Numerically, $8/15=0.533333\ldots$.</p>

<div class="answer">
$$ \boxed{\,V=\frac{8}{15}\,} $$
</div>

<p>The volume of the solid is $\frac{8}{15}$ cubic units.</p>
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
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
</script>
</body>
</html>
"""


def main() -> None:
    """Insert the inlined libraries and the figure into the page template."""
    attempt = Path("attempt")
    css = (attempt / "katex_inline.css").read_text(encoding="utf-8")
    katex = (attempt / "katex.min.js").read_text(encoding="utf-8")
    auto_render = (attempt / "auto-render.min.js").read_text(encoding="utf-8")
    figure = (attempt / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()

    page = (
        TEMPLATE.replace("{{KATEX_CSS}}", css)
        .replace("{{KATEX_JS}}", katex)
        .replace("{{AUTO_RENDER_JS}}", auto_render)
        .replace("{{FIGURE_1_B64}}", figure)
    )
    Path("attempt.html").write_text(page, encoding="utf-8", newline="\n")
    print("wrote attempt.html", len(page.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
