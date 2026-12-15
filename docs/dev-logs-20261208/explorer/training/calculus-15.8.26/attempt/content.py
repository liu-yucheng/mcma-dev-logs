"""Content of the solution page for exercise 15.8.26."""

TITLE = "15.8 Triple Integrals in Cylindrical Coordinates, Exercise 26"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.8 Triple Integrals in Cylindrical Coordinates</a><span class="sep">&gt;</span>'
    '<span>Exercise: 26</span>'
)

PROBLEM_HTML = r"""
<p>Use cylindrical coordinates.</p>
<p>(a) Find the volume of the solid that the cylinder $r=a\cos\theta$ cuts out of the sphere of radius $a$ centered at the origin.</p>
<p>(b) Illustrate the solid of part (a) by graphing the sphere and the cylinder on the same screen.</p>
"""

SOLUTION_HTML = r"""
<p>In cylindrical coordinates $r$ is the distance from the $z$-axis and $\theta$ is the polar angle,
so $r=a\cos\theta$ is the circle $x^2+y^2=ax$, that is, $\left(x-\frac{a}{2}\right)^2+y^2=\left(\frac{a}{2}\right)^2$.
The cylinder therefore has radius $a/2$ and its axis is the vertical line through $(a/2,0)$, and it touches the $z$-axis.</p>
<p>The sphere is $r^2+z^2=a^2$, and the solid is the part of it that lies over the disk $0\leq r\leq a\cos\theta$,
$-\pi/2\leq\theta\leq\pi/2$. The vertical chord of the sphere over a point of that disk has length $2\sqrt{a^2-r^2}$, so</p>
<div class="display">$$V=\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta} 2\sqrt{a^2-r^2}\,r\,dr\,d\theta.$$</div>
{{FIGURE}}
<p>Because $\left(a^2-r^2\right)^{3/2}=a^3\left|\sin\theta\right|^3$ at the upper limit,
the inner integral is $\frac{2a^3}{3}\left(1-\left|\sin\theta\right|^3\right)$, and the integrand is even in $\theta$. Hence</p>
<div class="display">$$V=2\int_0^{\pi/2}\frac{2a^3}{3}\left(1-\sin^3\theta\right)d\theta
=\frac{4a^3}{3}\left[\theta+\cos\theta-\frac{\cos^3\theta}{3}\right]_0^{\pi/2}
=\frac{4a^3}{3}\left(\frac{\pi}{2}-\frac{2}{3}\right).$$</div>
<p>The solid therefore has volume $V=\dfrac{2\pi a^3}{3}-\dfrac{8a^3}{9}=\dfrac{2a^3(3\pi-4)}{9}\approx 1.206\,a^3$,
which is a little less than a third of the volume of the whole sphere.</p>
<p>The figure graphs both surfaces for $a=1$, as part (b) asks.
The two red curves are the circles $z=\pm\sin\theta$ on which the sphere and the cylinder meet,
and they bound the patch of the sphere that the cylinder cuts out.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
