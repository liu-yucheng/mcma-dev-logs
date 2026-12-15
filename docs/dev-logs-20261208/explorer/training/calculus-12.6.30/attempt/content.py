"""Content of the solution page for exercise 12.6.30."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 30"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 30</span>'
)

PROBLEM_HTML = """
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
<div class="display">$$4x^2 - y + 2z^2 = 0$$</div>
"""

SOLUTION_HTML = """
<p>Solving the equation for $y$ and writing the coefficients as denominators puts it in the standard
form</p>
<div class="display">$$\\frac{y}{1}=\\frac{x^2}{1/4}+\\frac{z^2}{1/2}$$</div>
<p>The semi-axes are $a=\\frac{1}{2}$ in the $x$-direction, $b=\\frac{1}{\\sqrt{2}}$ in the
$z$-direction, and $c=1$ in the $y$-direction.</p>
<p>In the plane $y=k$ the trace is $4x^2+2z^2=k$, an ellipse with semi-axes $\\frac{1}{2}\\sqrt{k}$
and $\\sqrt{k/2}$ for $k>0$, and no points at all for $k<0$.</p>
<p>In the planes $x=k$ and $z=k$ the traces are the parabolas $y=4k^2+2z^2$ and $y=4x^2+2k^2$, which
open toward the positive $y$-axis.</p>
<p>Ellipses that shrink to a point in one family and parabolas that open the same way in the other
two identify $4x^2-y+2z^2=0$ as an elliptic paraboloid with vertex at the origin and axis the
$y$-axis, as shown in the figure.</p>
{{FIGURE}}
<p>The whole surface lies in the half-space $y\\geq 0$, and the bowl widens without bound as $y$
increases.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
