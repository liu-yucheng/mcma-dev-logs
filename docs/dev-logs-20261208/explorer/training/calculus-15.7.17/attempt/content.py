"""Content of the solution page for exercise 15.7.17."""

TITLE = "15.7 Triple Integrals, Exercise 17"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 17</span>'
)

PROBLEM_HTML = r"""
<p>Evaluate the triple integral.</p>
<div class="display">$$\iiint_E x\,dV,\ \text{where } E \text{ is bounded by the paraboloid } x=4y^2+4z^2
\text{ and the plane } x=4.$$</div>
"""

SOLUTION_HTML = r"""
<p>The paraboloid $x=4y^{2}+4z^{2}$ opens along the $x$-axis from the origin, and it meets the plane $x=4$
on the circle $4y^{2}+4z^{2}=4$, that is, on $y^{2}+z^{2}=1$.</p>
<p>Thus $E$ is the set of points with $y^{2}+z^{2}\le 1$ and $4y^{2}+4z^{2}\le x\le 4$, and its projection
onto the $yz$-plane is the unit disk $D$ drawn in the left panel of the figure.
The right panel shows the paraboloid, the cutting plane $x=4$, and the circle where the two surfaces meet.</p>
{{FIGURE}}
<p>Integrating first along the vertical $x$-direction gives</p>
<div class="display">$$\iiint_E x\,dV=\iint_D\int_{4(y^{2}+z^{2})}^{4}x\,dx\,dA
=\iint_D\left(8-8(y^{2}+z^{2})^{2}\right)dA.$$</div>
<p>Using polar coordinates $y=r\cos\theta$ and $z=r\sin\theta$ in the $yz$-plane, with $0\le r\le 1$ and
$0\le\theta\le 2\pi$, we get</p>
<div class="display">$$\iiint_E x\,dV=8\int_0^{2\pi}\int_0^{1}\left(1-r^{4}\right)r\,dr\,d\theta
=16\pi\left[\frac{r^{2}}{2}-\frac{r^{6}}{6}\right]_0^{1}=\frac{16\pi}{3}.$$</div>
<p>The same value follows from slicing $E$ at a fixed $x$, where the cross-section is a disk of radius
$\frac{1}{2}\sqrt{x}$ and area $\frac{\pi x}{4}$.</p>
<div class="display">$$\iiint_E x\,dV=\int_0^4 x\cdot\frac{\pi x}{4}\,dx=\boxed{\frac{16\pi}{3}}$$</div>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
