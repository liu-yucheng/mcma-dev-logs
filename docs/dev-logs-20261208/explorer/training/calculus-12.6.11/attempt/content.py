"""Content of the solution page for exercise 12.6.11."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 11"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 11</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$x = y^2 + 4z^2$$</div>
"""

SOLUTION_HTML = r"""
<p>The trace in the plane $x=k$ satisfies $y^2+4z^2=k^2$. For $k>0$ it is an ellipse with semi-axes
$k$ in the $y$-direction and $k/2$ in the $z$-direction, and for $k<0$ there is no trace.</p>
<p>The trace in the plane $y=k$ is $x=k^2+4z^2$, and the trace in the plane $z=k$ is $x=y^2+4k^2$.
Both are parabolas that open toward positive $x$, and each has its vertex on the $x$-axis.</p>
<p>Elliptical sections in the planes $x=k$ together with parabolic sections in the planes $y=k$ and $z=k$
identify the surface as an elliptic paraboloid. Its vertex is the origin, its axis is the $x$-axis, and it
opens toward positive $x$ only.</p>
{{FIGURE}}
<p>In the figure, the red trace is the elliptical section $x=1$, and the blue and teal traces are the
parabolic sections $y=0$ and $z=0$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
