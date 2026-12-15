"""Content of the solution page for exercise 12.6.17."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 17"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 17</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$36x^2 + y^2 + 36z^2 = 36$$</div>
"""

SOLUTION_HTML = """
<p>Dividing $36x^2+y^2+36z^2=36$ by $36$ puts the equation in the standard form</p>
<div class="display">$$x^2+\\frac{y^2}{36}+z^2=1$$</div>
<p>In the plane $x=k$ the equation becomes $y^2+36z^2=36-36k^2$, which is an ellipse with semi-axes
$6\\sqrt{1-k^2}$ and $\\sqrt{1-k^2}$ for $|k|<1$; the traces in $z=k$ form the same family.</p>
<p>In the plane $y=k$ the trace is $36x^2+36z^2=36-k^2$, which is a circle of radius
$\\frac{1}{6}\\sqrt{36-k^2}$ for $|k|<6$.
The traces drawn in the figure are the ones in $x=0$ (red), $y=0$ (blue), and $z=0$ (teal).</p>
<p>Every trace is a bounded conic, and the traces in $y=k$ alone are circles, so the surface is an
ellipsoid of revolution about the $y$-axis, as shown in the figure.</p>
{{FIGURE}}
<p>The ellipsoid meets the coordinate axes at $x=\\pm 1$, $y=\\pm 6$, and $z=\\pm 1$,
so it is six times longer along $y$ than along $x$ or $z$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
