"""Content of the solution page for exercise 12.6.16."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 16"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 16</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$4x^2 + 9y^2 + z = 0$$</div>
"""

SOLUTION_HTML = r"""
<p>Solved for $z$ the equation reads $z=-4x^2-9y^2$, so the surface lies in the half-space $z\le 0$ and
meets the plane $z=0$ only at the origin.</p>
<p>The trace in the plane $z=k$ is $4x^2+9y^2=-k$, an ellipse with semi-axes $\frac{1}{2}\sqrt{-k}$ and
$\frac{1}{3}\sqrt{-k}$ when $k<0$, and a single point when $k=0$.</p>
<p>The traces in the planes $x=k$ and $y=k$ are the parabolas $z=-4k^2-9y^2$ and $z=-9k^2-4x^2$. Both
open downward, and each has its vertex on the negative $z$-axis.</p>
<p>Elliptical sections in planes $z=k$ together with parabolic sections in the planes $x=k$ and $y=k$
identify the surface as an elliptic paraboloid. Its vertex is the origin, its axis is the $z$-axis, and
it opens toward negative $z$.</p>
{{FIGURE}}
<p>In the figure, the red trace is the ellipse in the plane $z=-1$, and the blue and teal traces are the
parabolic sections in the planes $y=0$ and $x=0$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
