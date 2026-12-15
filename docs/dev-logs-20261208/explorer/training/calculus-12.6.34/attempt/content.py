"""Content of the solution page for exercise 12.6.34."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 34"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 34</span>'
)

PROBLEM_HTML = r"""
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
<div class="display">$$4y^2 + z^2 - x - 16y - 4z + 20 = 0$$</div>
"""

SOLUTION_HTML = r"""
<p>The equation is quadratic in $y$ and in $z$ and linear in $x$. We group each variable with its
linear term, complete the square in both, and collect the constant.</p>
<div class="display">$$4(y^2-4y) + (z^2-4z) - x + 20 = 4(y-2)^2 - 16 + (z-2)^2 - 4 - x + 20 = 0$$</div>
<div class="display">$$x = 4(y-2)^2 + (z-2)^2 \qquad \Longleftrightarrow \qquad \frac{x}{1} = \frac{(y-2)^2}{(1/2)^2} + \frac{(z-2)^2}{1^2}$$</div>
<p>The equation now has one linear variable and two squared variables with the same sign, so the
surface is an <em>elliptic paraboloid</em>. Its vertex is $(0,2,2)$, and it opens along the positive
$x$-axis.</p>
<p>The traces agree. In $x=k$ with $k>0$ the trace is the ellipse
$4(y-2)^2+(z-2)^2=k$, which shrinks to the vertex at $k=0$, and for $k<0$ the trace is empty. In
$y=k$ and $z=k$ the traces are the parabolas $x=4(k-2)^2+(z-2)^2$ and $x=4(y-2)^2+(k-2)^2$, each
opening toward $+x$.</p>
<p>The sketch shows the bowl with its vertex on the plane $x=0$.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
