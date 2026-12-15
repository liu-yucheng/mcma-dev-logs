"""Content of the solution page for exercise 15.7.20."""

TITLE = "15.7 Triple Integrals, Exercise 20"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 20</span>'
)

PROBLEM_HTML = r"""
<p>Use a triple integral to find the volume of the given solid.</p>
<p>The solid enclosed by the paraboloids $y=x^{2}+z^{2}$ and $y=8-x^{2}-z^{2}$.</p>
"""

SOLUTION_HTML = r"""
<p>The two paraboloids open in opposite directions along the $y$-axis, and they meet where
$x^{2}+z^{2}=8-x^{2}-z^{2}$, that is, on the circle $x^{2}+z^{2}=4$ in the plane $y=4$.</p>
<p>Thus $E$ is the set of points with $x^{2}+z^{2}\le 4$ and $x^{2}+z^{2}\le y\le 8-x^{2}-z^{2}$,
and its projection onto the $xz$-plane is the disk $D$ of radius $2$ drawn at the left of the figure.
The right panel shows the two paraboloids and the circle where they cut each other.</p>
{{FIGURE}}
<p>Because the top and the bottom of $E$ are given by the two paraboloids, the volume is</p>
<div class="display">$$V=\iiint_E dV=\iint_D\left(8-x^{2}-z^{2}-\left(x^{2}+z^{2}\right)\right)dA
=\iint_D\left(8-2\left(x^{2}+z^{2}\right)\right)dA.$$</div>
<p>In polar coordinates $x=r\cos\theta$ and $z=r\sin\theta$, with $0\le r\le 2$ and
$0\le\theta\le 2\pi$, this becomes</p>
<div class="display">$$V=\int_0^{2\pi}\int_0^{2}\left(8-2r^{2}\right)r\,dr\,d\theta
=2\pi\left[4r^{2}-\frac{r^{4}}{2}\right]_0^{2}=2\pi\left(16-8\right).$$</div>
<p>Therefore the solid has volume</p>
<div class="display">$$V=\boxed{16\pi}.$$</div>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
