"""Content of the solution page for exercise 12.6.15."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 15"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 15</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$-x^2 + 4y^2 - z^2 = 4$$</div>
"""

SOLUTION_HTML = r"""
<p>Dividing by $4$ gives the standard form $y^2 - x^2/4 - z^2/4 = 1$.</p>
<p>The trace in the plane $y=k$ is $x^2+z^2=4k^2-4$, a circle of radius $2\sqrt{k^2-1}$ when $|k|\ge 1$
and no trace at all when $|k|<1$. The surface therefore splits into two separate sheets, one with
$y\ge 1$ and one with $y\le -1$.</p>
<p>The traces in the planes $x=k$ and $z=k$ are $4y^2-z^2=4+k^2$ and $4y^2-x^2=4+k^2$, hyperbolas with
one branch opening toward positive $y$ and one toward negative $y$.</p>
<p>Circular sections in planes $y=k$ together with hyperbolic sections in the planes $x=k$ and $z=k$
identify the surface as a hyperboloid of two sheets. Its axis is the $y$-axis, and its two vertices are
$(0,1,0)$ and $(0,-1,0)$.</p>
{{FIGURE}}
<p>In the figure, the red trace is the circle in the plane $y=\sqrt{2}$, and the blue and teal traces
are the two branches of the hyperbolas in the planes $x=0$ and $z=0$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
