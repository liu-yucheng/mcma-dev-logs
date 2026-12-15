"""Content of the solution page for exercise 15.7.31."""

TITLE = "15.7 Triple Integrals, Exercise 31"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 31</span>'
)

PROBLEM_HTML = r"""
<p>Express the integral $\iiint_E f(x,y,z)\,dV$ as an iterated integral in six different ways, where $E$ is the
solid bounded by the given surfaces.</p>
<div class="display">$$y=x^{2},\qquad z=0,\qquad y+2z=4.$$</div>
"""

SOLUTION_HTML = r"""
<p>The surface $y=x^{2}$ is a parabolic cylinder that opens toward the positive $y$-axis, the plane $z=0$ is
the floor, and the plane $y+2z=4$ closes the solid above. Solving the last equation for $z$ gives the ceiling
$z=2-\tfrac{1}{2}y$, so every point of the solid satisfies $x^{2}\le y\le 4$ and
$0\le z\le 2-\tfrac{1}{2}y$.</p>
<p>The three projections follow from those inequalities. On the $xy$-plane the shadow is the region between
the parabola and the line $y=4$; on the $yz$-plane it is the triangle with vertices $(0,0)$, $(4,0)$ and
$(0,2)$; and on the $xz$-plane it is the region under the parabola $z=2-\tfrac{1}{2}x^{2}$.</p>
{{FIGURE}}
<p>With $x$ as the outer variable the section of $E$ is the region $x^{2}\le y\le 4$ with
$0\le z\le 2-\tfrac{1}{2}y$, and either of the two remaining variables may be integrated first:</p>
<div class="display">$$\int_{-2}^{2}\int_{x^{2}}^{4}\int_{0}^{2-\frac{y}{2}}f\,dz\,dy\,dx,
\qquad
\int_{-2}^{2}\int_{0}^{2-\frac{x^{2}}{2}}\int_{x^{2}}^{4-2z}f\,dy\,dz\,dx.$$</div>
<p>With $y$ as the outer variable the section is a rectangle in $x$ and $z$ whose half width is $\sqrt{y}$:</p>
<div class="display">$$\int_{0}^{4}\int_{-\sqrt{y}}^{\sqrt{y}}\int_{0}^{2-\frac{y}{2}}f\,dz\,dx\,dy,
\qquad
\int_{0}^{4}\int_{0}^{2-\frac{y}{2}}\int_{-\sqrt{y}}^{\sqrt{y}}f\,dx\,dz\,dy.$$</div>
<p>With $z$ as the outer variable the section is the strip $x^{2}\le y\le 4-2z$, which exists only while
$0\le z\le 2$:</p>
<div class="display">$$\int_{0}^{2}\int_{-\sqrt{4-2z}}^{\sqrt{4-2z}}\int_{x^{2}}^{4-2z}f\,dy\,dx\,dz,
\qquad
\int_{0}^{2}\int_{0}^{4-2z}\int_{-\sqrt{y}}^{\sqrt{y}}f\,dx\,dy\,dz.$$</div>
<p>All six integrals describe the same solid, so any one of them may be used.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
