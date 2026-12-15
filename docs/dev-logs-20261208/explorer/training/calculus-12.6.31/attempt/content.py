"""Content of the solution page for exercise 12.6.31."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 31"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 31</span>'
)

PROBLEM_HTML = r"""
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
<div class="display">$$x^2 + 2y - 2z^2 = 0$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation is linear in $y$ and quadratic in $x$ and $z$, and neither $x$ nor $z$ carries a
linear term, so the only work is to solve for $y$ and to put the two quadratic terms over their
squares.</p>
<div class="display">$$2y = 2z^2 - x^2 \qquad \Longleftrightarrow \qquad y = \frac{z^2}{1^2} - \frac{x^2}{(\sqrt{2})^2}$$</div>
<p>This is the standard form $y=z^2/a^2-x^2/b^2$ with $a=1$ and $b=\sqrt{2}$,
so the surface is a <em>hyperbolic paraboloid</em>, also called a saddle. Its vertex, the saddle
point, is the origin, and its axis is the $y$-axis.</p>
<p>The traces confirm the saddle. The traces in $z=k$ are the parabolas $y=k^2-\tfrac12x^2$, which
open in the negative $y$ direction, and the traces in $x=k$ are the parabolas $y=z^2-\tfrac12k^2$,
which open in the positive $y$ direction. The traces in $y=k$ are the hyperbolas
$z^2-\tfrac12x^2=k$, which are empty for $k<0$ and cross from one branch to two branches as $k$
grows through zero.</p>
<p>Thus the surface rises in the $\pm z$ directions and falls in the $\pm x$ directions, as the
sketch shows.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
