"""Content of the solution page for exercise 12.6.3."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 3"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 3</span>'
)

PROBLEM_HTML = """
<p>Describe and sketch the surface.</p>
<div class="display">$$x^2 + z^2 = 1$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation $x^2+z^2=1$ contains no $y$, so the trace in every plane $y=k$ is the same
circle $x^2+z^2=1$ of radius 1.</p>
<p>The trace in $x=k$, with $|k|\le 1$, is the pair of lines $z=\pm\sqrt{1-k^2}$, and the
trace in $z=k$ is the pair of lines $x=\pm\sqrt{1-k^2}$.</p>
<p>Both families are parallel to the $y$-axis, so the surface is swept by the circle
$x^2+z^2=1$ moving along that axis; the figure shows that circle in red.</p>
<p>Thus $x^2+z^2=1$ is a circular cylinder of radius 1 whose axis is the $y$-axis,
as shown in the figure.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
