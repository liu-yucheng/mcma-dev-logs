"""Content of the solution page for exercise 15.7.29."""

TITLE = "15.7 Triple Integrals, Exercise 29"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 29</span>'
)

PROBLEM_HTML = r"""
<p>Express the integral $\iiint_E f(x,y,z)\,dV$ as an iterated integral in six different ways, where $E$ is the
solid bounded by the given surfaces.</p>
<div class="display">$$y=4-x^{2}-4z^{2},\qquad y=0.$$</div>
"""

SOLUTION_HTML = r"""
<p>The surface $y=4-x^{2}-4z^{2}$ is an elliptic paraboloid that opens toward the negative $y$-axis, with its
vertex at $(0,4,0)$. The solid $E$ is the part of the paraboloid between that vertex and the plane $y=0$, so
for each point $(x,z)$ inside the ellipse $x^{2}+4z^{2}\le 4$ the variable $y$ runs from $0$ up to
$4-x^{2}-4z^{2}$.</p>
<p>Each of the three projections of $E$ is the shadow left by the paraboloid on one coordinate plane. On the
$xy$-plane it is $0\le y\le 4-x^{2}$ with $-2\le x\le 2$; on the $yz$-plane it is $0\le y\le 4-4z^{2}$ with
$-1\le z\le 1$; and on the $xz$-plane it is the ellipse $x^{2}+4z^{2}\le 4$ itself, which the bracket
notation $D_1$, $D_2$, $D_3$ marks in the figure.</p>
{{FIGURE}}
<p>With $x$ as the outer variable the inner integral runs in $z$, which climbs from the lower sheet to the
upper sheet of the paraboloid:</p>
<div class="display">$$\int_{-2}^{2}\int_{0}^{4-x^{2}}\int_{-\tfrac{1}{2}\sqrt{4-x^{2}-y}}^{\tfrac{1}{2}\sqrt{4-x^{2}-y}}f\,dz\,dy\,dx,
\qquad
\int_{-2}^{2}\int_{-\tfrac{1}{2}\sqrt{4-x^{2}}}^{\tfrac{1}{2}\sqrt{4-x^{2}}}\int_{0}^{4-x^{2}-4z^{2}}f\,dy\,dz\,dx.$$</div>
<p>With $y$ as the outer variable the projection is $D_2$ in the $yz$-plane, and $x$ or $z$ may be the inner
variable:</p>
<div class="display">$$\int_{0}^{4}\int_{-\sqrt{4-y}}^{\sqrt{4-y}}\int_{-\tfrac{1}{2}\sqrt{4-x^{2}-y}}^{\tfrac{1}{2}\sqrt{4-x^{2}-y}}f\,dz\,dx\,dy,
\qquad
\int_{0}^{4}\int_{-\tfrac{1}{2}\sqrt{4-y}}^{\tfrac{1}{2}\sqrt{4-y}}\int_{-\sqrt{4-y-4z^{2}}}^{\sqrt{4-y-4z^{2}}}f\,dx\,dz\,dy.$$</div>
<p>With $z$ as the outer variable the section of $E$ at height $z$ is the region $0\le y\le 4-4z^{2}$,
$|x|\le\sqrt{4-y-4z^{2}}$, which gives the last two orders:</p>
<div class="display">$$\int_{-1}^{1}\int_{-\sqrt{4-4z^{2}}}^{\sqrt{4-4z^{2}}}\int_{0}^{4-x^{2}-4z^{2}}f\,dy\,dx\,dz,
\qquad
\int_{-1}^{1}\int_{0}^{4-4z^{2}}\int_{-\sqrt{4-y-4z^{2}}}^{\sqrt{4-y-4z^{2}}}f\,dx\,dy\,dz.$$</div>
<p>All six integrals describe the same solid, so any one of them may be used; the choice is a matter of which
order makes the integrand easy to handle.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
