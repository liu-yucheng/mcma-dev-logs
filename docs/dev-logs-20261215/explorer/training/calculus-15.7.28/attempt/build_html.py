"""Build the standalone solution page with embedded KaTeX and figure data."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
VENDOR = ATTEMPT / "vendor"

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sketching the Solid Given by an Iterated Integral</title>
<style>
%%KATEX_CSS%%
</style>
<style>
html, body {
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: #171717;
}
body {
  font-family: Cambria, "Times New Roman", Georgia, serif;
  font-size: 15.5px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}
main {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px 28px 36px 28px;
}
h1 {
  font-family: Georgia, Cambria, "Times New Roman", serif;
  font-size: 1.42rem;
  font-weight: 700;
  line-height: 1.25;
  margin: 0 0 0.7rem 0;
  color: #111111;
}
.statement {
  border-left: 3px solid #d7d7d7;
  padding-left: 16px;
  margin-bottom: 22px;
}
.statement p {
  margin: 0.25rem 0 0.55rem 0;
}
.solution > p {
  margin: 0.72rem 0;
}
.solution h1 {
  margin-top: 0;
  margin-bottom: 0.75rem;
}
.display-math {
  margin: 0.95rem 0;
  overflow-x: auto;
  overflow-y: hidden;
}
.katex-display {
  margin: 0.85em 0;
}
figure {
  margin: 0;
}
.figure-image {
  display: block;
  width: 100%;
  max-width: 100%;
  height: auto;
  margin: 8px auto 14px auto;
}
.answer-box {
  margin: 1rem 0 0.85rem 0;
  padding: 2px 0;
  overflow-x: auto;
}
.answer-box .katex-display {
  margin: 0.15em 0;
}
.note {
  color: #333333;
}
ul.boundaries {
  margin: 0.45rem 0 0.8rem 1.25rem;
  padding: 0;
}
ul.boundaries li {
  margin: 0.24rem 0;
}
@media (max-width: 640px) {
  main {
    padding: 18px 16px 28px 16px;
  }
  .figure-image {
    width: 100%;
  }
}
</style>
</head>
<body>
<main>
  <section class="statement" aria-label="Problem statement">
    <h1>Problem</h1>
    <p>Sketch the solid whose volume is given by the iterated integral.</p>
    <div class="display-math">
      $$\\int_0^2 \\int_0^{2-y} \\int_0^{4-y^2} dx\\,dz\\,dy.$$
    </div>
  </section>

  <section class="solution" aria-label="Solution">
    <h1>Solution</h1>

    <p>The order of integration is $dx\\,dz\\,dy$, so we read the limits from the
    inside out. For fixed $y$ and $z$, the inner limits give</p>

    <div class="display-math">
      $$0\\le x\\le 4-y^2.$$
    </div>

    <p>The middle limits restrict $z$ to $0\\le z\\le 2-y$, and the outer limits restrict
    $y$ to $0\\le y\\le 2$. Thus the projection of the solid onto the $yz$-plane is the
    closed triangle</p>

    <div class="display-math">
      $$D_{yz}=\\{(y,z):0\\le y\\le 2,\\;0\\le z\\le 2-y\\}.$$
    </div>

    <p>Its vertices are $(0,0)$, $(2,0)$, and $(0,2)$. For each point $(y,z)$ in this
    triangle, the solid extends from $x=0$ to the curved surface $x=4-y^2$. The figure
    below shows the projection in panel (a), the separate bounding surfaces that cut out
    the solid in panel (b), and the assembled solid in panel (c).</p>

    <figure>
      <img class="figure-image" alt="Three panels. Panel (a): the triangular projection D_yz in the yz-plane bounded by the axes and z = 2 - y. Panel (b): the bounding surfaces of E shown separately, namely the translucent blue-violet parabolic cylinder x = 4 - y^2, the plane z = 2 - y, and the coordinate planes x = 0, y = 0, and z = 0, with marked intersection curves, the collapse point at y = 2, and each surface labeled. Panel (c): the assembled solid E in the first octant bounded by x = 0, y = 0, z = 0, the top plane z = 2 - y, and the blue-violet parabolic cylinder x = 4 - y^2."
           src="data:image/png;base64,%%FIGURE_B64%%">
    </figure>

    <p>Because the inner upper limit $4-y^2$ does not contain $z$, each slice by a plane
    $y=\\text{constant}$ is the rectangle</p>

    <div class="display-math">
      $$0\\le x\\le 4-y^2,\\qquad 0\\le z\\le 2-y.$$
    </div>

    <p>At $y=0$ this rectangle has side lengths $4$ and $2$. Both side lengths decrease as
    $y$ increases, and at $y=2$ the slice collapses to the single point $(0,2,0)$. Panel
    (b) shows the separate surfaces that cut out the solid, and panel (c) shows the
    assembled solid. The solid lies in the first octant and is bounded by the following
    surfaces:</p>

    <ul class="boundaries">
      <li>the curved face $x=4-y^2$, which is part of a parabolic cylinder with rulings
      parallel to the $z$-axis;</li>
      <li>the plane $x=0$, which cuts out the triangle $D_{yz}$;</li>
      <li>the base $z=0$, which is the region $0\\le y\\le 2$, $0\\le x\\le 4-y^2$ in
      the $xy$-plane;</li>
      <li>the top plane $z=2-y$;</li>
      <li>the back rectangle $y=0$, where $0\\le x\\le 4$ and $0\\le z\\le 2$.</li>
    </ul>

    <p>Therefore the solid is</p>

    <div class="answer-box">
      $$\\boxed{\\;E=\\{(x,y,z):0\\le y\\le 2,\\;0\\le z\\le 2-y,\\;0\\le x\\le 4-y^2\\}.\\;}$$
    </div>

    <p class="note">As a consistency check, the slice area is $(4-y^2)(2-y)$, so the
    volume is</p>

    <div class="display-math">
      $$\\int_0^2(4-y^2)(2-y)\\,dy
      =\\int_0^2\\left(8-4y-2y^2+y^3\\right)dy
      =12-\\frac{16}{3}=\\frac{20}{3},$$
    </div>

    <p class="note">which equals the value of the given iterated integral and confirms that
    the limits describe the solid shown above.</p>
  </section>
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


def build_page() -> str:
    """Insert the KaTeX assets and figure data into the page template."""
    katex_css = (VENDOR / "katex.min.css").read_text(encoding="utf-8")
    katex_js = (VENDOR / "katex.min.js").read_text(encoding="utf-8")
    auto_render_js = (VENDOR / "auto-render.min.js").read_text(encoding="utf-8")
    figure_base64 = (ATTEMPT / "part1_figure1.b64.txt").read_text(encoding="ascii").strip()

    page = PAGE_TEMPLATE.replace("%%KATEX_CSS%%", katex_css)
    page = page.replace("%%KATEX_JS%%", katex_js)
    page = page.replace("%%AUTO_RENDER_JS%%", auto_render_js)
    page = page.replace("%%FIGURE_B64%%", figure_base64)
    return page


def main() -> None:
    """Write the final standalone HTML file."""
    destination = ROOT / "attempt.html"
    destination.write_text(build_page(), encoding="utf-8", newline="\n")
    print(f"Wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
