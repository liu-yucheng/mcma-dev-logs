"""Content of the solution page for exercise 12.6.5."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 5"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 5</span>'
)

PROBLEM_HTML = """
<p>Describe and sketch the surface.</p>
<div class="display">$$z = 1 - y^2$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation $z=1-y^2$ contains no $x$, so the trace in every plane $x=k$ is the same
parabola, drawn in red in the figure.</p>
<p>That parabola opens downward, its vertex is $(0,0,1)$, and it meets the plane $z=0$ at
$y=\pm 1$.</p>
<p>The trace in $y=k$ is the horizontal line $z=1-k^2$, and the trace in $z=k$ is the pair of
lines $y=\pm\sqrt{1-k}$; these lines are all parallel to the $x$-axis.</p>
<p>Thus $z=1-y^2$ is a parabolic cylinder whose rulings are parallel to the $x$-axis,
as shown in the figure.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
