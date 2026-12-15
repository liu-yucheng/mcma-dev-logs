"""Content of the solution page for exercise 12.6.14."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 14"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 14</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$25x^2 + 4y^2 + z^2 = 100$$</div>
"""

SOLUTION_HTML = r"""
<p>Dividing by $100$ gives the standard form $x^2/4 + y^2/25 + z^2/100 = 1$, so every point of the
surface obeys $|x|\le 2$, $|y|\le 5$, and $|z|\le 10$.</p>
<p>The trace in the plane $z=k$ is $x^2/4 + y^2/25 = 1 - k^2/100$ for $|k|\le 10$, a family of ellipses
that shrinks to a point at $k=\pm 10$. The traces in the planes $y=k$ and $x=k$ are ellipses as well,
defined for $|k|\le 5$ and for $|k|\le 2$.</p>
<p>Every trace is an ellipse, so the surface is closed in all three directions. It is an ellipsoid
centred at the origin, with semi-axes $2$, $5$, and $10$ along the $x$, $y$, and $z$-axes.</p>
{{FIGURE}}
<p>In the figure, the red trace is the ellipse in the plane $z=0$, and the blue and teal traces are the
tall ellipses in the planes $y=0$ and $x=0$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
