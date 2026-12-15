"""Content of the solution page for exercise 12.6.12."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 12"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 12</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$9x^2 - y^2 + z^2 = 0$$</div>
"""

SOLUTION_HTML = r"""
<p>The trace in the plane $y=k$ is $9x^2+z^2=k^2$, which for $k\neq0$ is an ellipse with semi-axes
$|k|/3$ in the $x$-direction and $|k|$ in the $z$-direction. At $k=0$ the trace shrinks to the origin.</p>
<p>The trace in the plane $x=k$ is $y^2-z^2=9k^2$, a hyperbola for $k\neq0$ whose branches open in the
$y$-direction. The trace in the plane $z=k$ is $y^2-9x^2=k^2$, also a hyperbola opening in the
$y$-direction.</p>
<p>Elliptical sections in the planes $y=k$ and hyperbolic sections in the planes $x=k$ and $z=k$
identify the surface as an elliptic cone. Written as $y^2=9x^2+z^2$, the equation shows that the cone
has its vertex at the origin and its axis on the $y$-axis.</p>
{{FIGURE}}
<p>In the figure, the red trace is the elliptical section $y=9/10$, and the two blue traces are the
degenerate sections $y=\pm z$ in the plane $x=0$, which are rulings that pass through the vertex.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
