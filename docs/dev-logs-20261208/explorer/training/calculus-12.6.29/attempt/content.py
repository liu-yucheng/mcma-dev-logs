"""Content of the solution page for exercise 12.6.29."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 29"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 29</span>'
)

PROBLEM_HTML = """
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
<div class="display">$$y^2 = x^2 + \\frac{1}{9}z^2$$</div>
"""

SOLUTION_HTML = """
<p>The equation has no linear terms and no constant term, so no translation or rotation is needed;
writing the coefficients as denominators puts it in the standard form</p>
<div class="display">$$\\frac{x^2}{1}+\\frac{z^2}{9}=y^2$$</div>
<p>In the plane $y=k$ the trace is $x^2+\\frac{z^2}{9}=k^2$, an ellipse with semi-axes $|k|$ in the
$x$-direction and $3|k|$ in the $z$-direction; the trace shrinks to the single point $(0,0,0)$ when
$k=0$.</p>
<p>In the plane $x=k$ the trace is $y^2-\\frac{z^2}{9}=k^2$, a hyperbola with its axis along the
$y$-axis for every $k\\neq 0$, and the traces in $z=k$ are hyperbolas of the same kind.</p>
<p>One family of traces shrinks to a point and the other two are hyperbolas, which identifies
$y^2=x^2+\\frac{1}{9}z^2$ as an elliptic cone with vertex at the origin and axis the $y$-axis, as
shown in the figure.</p>
{{FIGURE}}
<p>The two nappes meet only at the vertex, and every cross section is three times as wide in the
$z$-direction as in the $x$-direction.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
