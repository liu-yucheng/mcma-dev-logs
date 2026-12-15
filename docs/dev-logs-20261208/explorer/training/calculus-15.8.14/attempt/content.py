"""Content of the solution page for exercise 15.8.14."""

TITLE = "15.8 Triple Integrals in Cylindrical Coordinates, Exercise 14"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.8 Triple Integrals in Cylindrical Coordinates</a><span class="sep">&gt;</span>'
    '<span>Exercise: 14</span>'
)

PROBLEM_HTML = r"""
<p>Use a graphing device to draw the solid enclosed by the paraboloids
$z = x^2 + y^2$ and $z = 5 - x^2 - y^2$.</p>
"""

SOLUTION_HTML = r"""
<p>The two paraboloids meet where $x^2+y^2=5-x^2-y^2$, that is where $x^2+y^2=5/2$. Their
common circle lies in the plane $z=5/2$.</p>
<div class="display">$$x^2+y^2=\frac{5}{2}, \qquad z=\frac{5}{2}$$</div>
<p>Inside that circle the upper sheet is $z=5-x^2-y^2$ and the lower sheet is $z=x^2+y^2$, so the
solid is the part of space above the bowl and below the cap. Its projection onto the $xy$-plane is
the disk $x^2+y^2\le 5/2$ of radius $\sqrt{5/2}\approx 1.58$.</p>
<p>In Mathematica the two paraboloids come from a single plotting command.</p>
<div class="display">$$\texttt{Plot3D}\left[\left\{x^2+y^2,\ 5-x^2-y^2\right\},\ \{x,-2,2\},\ \{y,-2,2\},\
\texttt{PlotRange}\to\{0,5\}\right]$$</div>
<p>The device returns the picture below. The red circle is the rim where the two paraboloids meet,
and the shaded body below that rim is the solid that they enclose.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
