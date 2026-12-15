"""Content of the solution page for exercise 12.6.6."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 6"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 6</span>'
)

PROBLEM_HTML = """
<p>Describe and sketch the surface.</p>
<div class="display">$$y = z^2$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation $y=z^2$ contains no $x$, so the trace in every plane $x=k$ is the same
parabola, drawn in red in the figure.</p>
<p>That parabola lies in the $yz$-plane, has its vertex at the origin, and opens in the
positive $y$-direction.</p>
<p>The trace in $z=k$ is the horizontal line $y=k^2$, and the trace in $y=k$, with $k\ge 0$,
is the pair of lines $z=\pm\sqrt{k}$; these lines are all parallel to the $x$-axis.</p>
<p>Thus $y=z^2$ is a parabolic cylinder whose rulings are parallel to the $x$-axis,
as shown in the figure.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
