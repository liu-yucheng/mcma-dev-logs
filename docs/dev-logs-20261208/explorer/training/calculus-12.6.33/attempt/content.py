"""Content of the solution page for exercise 12.6.33."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 33"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 33</span>'
)

PROBLEM_HTML = r"""
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
<div class="display">$$4x^2 + y^2 + 4z^2 - 4y - 24z + 36 = 0$$</div>
"""

SOLUTION_HTML = r"""
<p>The three squared terms carry the coefficients $4$, $1$, $4$, and the linear terms sit in $y$
and in $z$. We group each variable with its linear term and complete the square.</p>
<div class="display">$$4x^2 + (y^2-4y) + 4(z^2-6z) + 36 = 4x^2 + (y-2)^2 - 4 + 4(z-3)^2 - 36 + 36 = 0$$</div>
<div class="display">$$4x^2 + (y-2)^2 + 4(z-3)^2 = 4 \qquad \Longleftrightarrow \qquad x^2 + \frac{(y-2)^2}{2^2} + \frac{(z-3)^2}{1^2} = 1$$</div>
<p>All three coefficients on the left are positive and the right side is $1$, so the surface is an
<em>ellipsoid</em>. Its centre is $(0,2,3)$, and its semi-axes are $1$ in the $x$ direction, $2$ in
the $y$ direction, and $1$ in the $z$ direction.</p>
<p>The traces are ellipses in every direction: in $x=k$ with $|k|\le 1$ the trace is the ellipse
$(y-2)^2/4+(z-3)^2=1-k^2$, and the traces in $y=k$ and $z=k$ are ellipses of the same kind. At
$k=\pm1$ in $x$, and at the matching extreme values of $y$ and $z$, each trace shrinks to a single
point, which is where the ellipsoid is tangent to its bounding box.</p>
<p>The sketch shows the ellipsoid displaced from the origin, with its centre marked.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
