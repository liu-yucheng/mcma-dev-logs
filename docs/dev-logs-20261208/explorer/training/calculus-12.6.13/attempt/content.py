"""Content of the solution page for exercise 12.6.13."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 13"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 13</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$x^2 = y^2 + 4z^2$$</div>
"""

SOLUTION_HTML = """
<p>The traces of $x^2=y^2+4z^2$ in $x=k$ are $y^2+4z^2=k^2$, which is a family of ellipses.</p>
<p>The traces of $x^2=y^2+4z^2$ in $y=k$ are $x^2-4z^2=k^2$, which is a family of hyperbolas.</p>
<p>The traces of $x^2=y^2+4z^2$ in $z=k$ are $x^2-y^2=4k^2$, which is also a family of hyperbolas.</p>
<p>By comparing with the surfaces in the prerequisite, we see that $x^2=y^2+4z^2$ represents an elliptic cone,
as shown in the figure.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure small"
