"""Content of the solution page for exercise 12.6.4."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 4"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 4</span>'
)

PROBLEM_HTML = """
<p>Describe and sketch the surface.</p>
<div class="display">$$4x^2 + y^2 = 4$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation $4x^2+y^2=4$ contains no $z$, so every plane $z=k$ meets the surface in the
same curve.</p>
<p>In that plane the curve is the ellipse $x^2+y^2/4=1$, with semiaxis 1 in the $x$-direction
and semiaxis 2 in the $y$-direction.</p>
<p>The trace in $x=k$ is the pair of lines $y=\pm 2\sqrt{1-k^2}$ and the trace in $y=k$ is the
pair of lines $x=\pm\frac{1}{2}\sqrt{4-k^2}$; all of them are parallel to the $z$-axis.</p>
<p>Thus $4x^2+y^2=4$ is an elliptic cylinder whose axis is the $z$-axis and whose cross
section is that ellipse, as shown in the figure.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
