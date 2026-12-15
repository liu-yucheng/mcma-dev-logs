"""Content of the solution page for exercise 15.7.46."""

TITLE = "15.7 Triple Integrals, Exercise 46"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 46</span>'
)

PROBLEM_HTML = r"""
<p>Assume that the solid has constant density $k$. Find the moment of inertia about the $z$-axis of the solid
cone $\sqrt{x^2+y^2} \le z \le h$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"

SOLUTION_HTML = r"""
<p>The solid is the cone $z=\sqrt{x^2+y^2}$ from its apex at the origin up to the cap $z=h$,
and it projects onto the $xy$-plane as the disk $D$ of radius $h$.</p>
<p>A vertical line at distance $r$ from the $z$-axis enters the solid at the cone wall, where $z=r$,
and leaves it at the cap, where $z=h$. Thus cylindrical coordinates describe the solid by
$0\le\theta\le2\pi$, $0\le r\le h$ and $r\le z\le h$.</p>
{{FIGURE}}
<p>The moment of inertia about the $z$-axis integrates the density times the squared distance to that axis.
The distance is $r$, and the volume element is $dV=r\,dz\,dr\,d\theta$, so</p>
<div class="display">$$I_z=\iiint_E k\left(x^2+y^2\right)dV=\int_0^{2\pi}\int_0^h\int_r^h k r^2\cdot r\,dz\,dr\,d\theta.$$</div>
<p>The inner integral contributes the height $h-r$ of the vertical slice, and the integration over $\theta$
contributes the factor $2\pi$, so</p>
<div class="display">$$I_z=2\pi k\int_0^h\left(hr^3-r^4\right)dr
=2\pi k\left(\frac{h^5}{4}-\frac{h^5}{5}\right)=\frac{\pi k h^5}{10}.$$</div>
<p>The answer grows like $h^5$, because the mass grows like $h^3$ and that mass lies at a distance of order $h$
from the axis. Thus $\boxed{I_z=\dfrac{\pi k h^5}{10}}$.</p>
"""
