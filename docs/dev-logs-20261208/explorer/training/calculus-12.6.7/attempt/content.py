"""Content of the solution page for exercise 12.6.7."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 7"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 7</span>'
)

PROBLEM_HTML = """
<p>Describe and sketch the surface.</p>
<div class="display">$$xy = 1$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation $xy=1$ contains no $z$, so the trace in every plane $z=k$ is the same
hyperbola, drawn in red in the figure.</p>
<p>In the $xy$-plane that hyperbola has one branch in the first quadrant and one branch in the
third quadrant, and its asymptotes are the coordinate axes.</p>
<p>The trace in $x=k$, with $k\neq 0$, is the vertical line $y=1/k$, and the trace in $y=k$ is
the vertical line $x=1/k$; the plane $x=0$ meets the surface in no point.</p>
<p>Thus $xy=1$ is a hyperbolic cylinder whose rulings are parallel to the $z$-axis,
as shown in the figure.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
