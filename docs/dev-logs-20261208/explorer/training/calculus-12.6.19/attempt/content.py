"""Content of the solution page for exercise 12.6.19."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 19"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 19</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$y = z^2 - x^2$$</div>
"""

SOLUTION_HTML = """
<p>In the plane $x=k$ the trace is $y=z^2-k^2$, a parabola that opens toward the positive
$y$-axis with its vertex at $\\left(k,-k^2,0\\right)$.</p>
<p>In the plane $z=k$ the trace is $y=k^2-x^2$, a parabola that opens toward the negative
$y$-axis with its vertex at $\\left(0,k^2,k\\right)$. The two families of parabolas open in
opposite directions, so the surface rises along the $z$-axis and falls along the $x$-axis.</p>
<p>In the plane $y=k$ the trace is $z^2-x^2=k$, a hyperbola for $k\\neq 0$ that degenerates to the
pair of lines $z=\\pm x$ at $k=0$.
The traces drawn in the figure are the ones in $x=0$ (red), $y=0$ (teal), and $z=0$ (blue).</p>
<p>Hyperbolas in one direction and parabolas in the other two identify $y=z^2-x^2$ as a hyperbolic
paraboloid, or saddle, whose axis is the $y$-axis, as shown in the figure.</p>
{{FIGURE}}
<p>The saddle point is the origin, where the two parabolic traces reach their vertices; the surface
falls away from that point in the $x$-direction and rises in the $z$-direction.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
