"""Content of the solution page for exercise 15.7.54."""

TITLE = "15.7 Triple Integrals, Exercise 54"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 54</span>'
)

PROBLEM_HTML = r"""
<p>The {\bf average value} of a function $f(x,y,z)$ over a solid region $E$ is defined to be
$$f_{\mathrm{ave}}=\frac{1}{V(E)}\iiint_E f(x,y,z)\,dV,$$
where $V(E)$ is the volume of $E$. For instance, if $\rho$ is a density function, then
$\rho_{\mathrm{ave}}$ is the average density of $E$.<br>
Find the average value of the function $f(x,y,z)=x^2z+y^2z$ over the region enclosed by the
paraboloid $z=1-x^2-y^2$ and the plane $z=0$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"

SOLUTION_HTML = r"""
<p>The region sits under the paraboloid and above the plane $z=0$, and it projects onto the unit
disk $D$ in the $xy$-plane.</p>
{{FIGURE}}
<p>A vertical line through a point at distance $r$ from the $z$-axis runs from $z=0$ up to the
paraboloid, where $z=1-r^2$. In cylindrical coordinates the region is therefore
$0\le\theta\le2\pi$, $0\le r\le1$, $0\le z\le1-r^2$, with $dV=r\,dz\,dr\,d\theta$.</p>
<p>The volume comes first, because the average value divides by it:</p>
<div class="display">$$V(E)=\int_0^{2\pi}\int_0^1\int_0^{1-r^2}r\,dz\,dr\,d\theta
=2\pi\int_0^1r\left(1-r^2\right)dr=\frac{\pi}{2}.$$</div>
<p>On the region $x^2+y^2=r^2$, so the function is $f=x^2z+y^2z=r^2z$, and the integral of $f$ is</p>
<div class="display">$$\iiint_E f\,dV=\int_0^{2\pi}\int_0^1\int_0^{1-r^2}r^2z\cdot r\,dz\,dr\,d\theta
=2\pi\int_0^1\frac{r^3\left(1-r^2\right)^2}{2}\,dr
=2\pi\left(\frac{1}{4}-\frac{1}{3}+\frac{1}{8}\right)=\frac{\pi}{24}.$$</div>
<p>The average value is the quotient of the two results, so
$f_{\mathrm{ave}}=\dfrac{\pi/24}{\pi/2}=\dfrac{1}{12}\approx0.083$. The average is far below the
largest value of $f$ on the region, because $f$ is small near the axis and near the rim.</p>
"""
