"""Content of the solution page for exercise 12.6.18."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 18"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 18</span>'
)

PROBLEM_HTML = """
<p>Use traces to sketch and identify the surface.</p>
<div class="display">$$4x^2 - 16y^2 + z^2 = 16$$</div>
"""

SOLUTION_HTML = """
<p>Dividing $4x^2-16y^2+z^2=16$ by $16$ puts the equation in the standard form</p>
<div class="display">$$\\frac{x^2}{4}-y^2+\\frac{z^2}{16}=1$$</div>
<p>In the plane $y=k$ the trace is $4x^2+z^2=16+16k^2$, an ellipse with semi-axes
$2\\sqrt{1+k^2}$ and $4\\sqrt{1+k^2}$; it widens as $|k|$ grows and never shrinks to a point.</p>
<p>In the plane $x=k$ the trace is $z^2-16y^2=16-4k^2$, a hyperbola that opens along the $z$-axis
for $|k|<2$ and degenerates to the pair of lines $z=\\pm 4y$ at $x=\\pm 2$. The traces in $z=k$ are
hyperbolas of the same kind.</p>
<p>Hyperbolas in two directions and ellipses in the third, with no plane in which the surface
pinches to a single point, identify $4x^2-16y^2+z^2=16$ as a hyperboloid of one sheet, as shown in
the figure, where the traces in $y=0$ (red), $x=0$ (blue), and $z=0$ (teal) are drawn.</p>
{{FIGURE}}
<p>The narrowest cross section is the ellipse $\\frac{x^2}{4}+\\frac{z^2}{16}=1$ in the plane $y=0$,
and the surface flares outward from it without bound as $|y|$ increases.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
