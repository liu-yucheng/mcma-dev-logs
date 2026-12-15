"""Content of the solution page for exercise 15.7.55."""

TITLE = "15.7 Triple Integrals, Exercise 55"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 55</span>'
)

PROBLEM_HTML = """
<p>(a) Find the region $E$ for which the triple integral</p>
<div class="display">$$\\iiint_E (1-x^2-2y^2-3z^2)\\,dV$$</div>
<p>is a maximum.</p>
<p>(b) Use a computer algebra system to calculate the exact maximum value of the triple integral in part (a).</p>
"""

SOLUTION_HTML = r"""
<p>The integral adds the value of $f(x,y,z)=1-x^2-2y^2-3z^2$ over the region $E$.
A point where $f>0$ raises the total and a point where $f<0$ lowers it,
so the maximum is reached when $E$ holds every point with $f\geq 0$ and no other point.</p>
<p>The integrand is zero exactly on the ellipsoid $x^2+2y^2+3z^2=1$,
positive inside it, and negative outside it.
Hence the region that maximizes the integral is the solid ellipsoid</p>
<div class="display">$$E=\left\{(x,y,z)\ \middle|\ x^2+2y^2+3z^2\leq 1\right\}.$$</div>
<p>The trace of this solid in the plane $z=0$ is the ellipse $x^2+2y^2=1$ with semi-axes $1$ and $1/\sqrt{2}$,
as the left panel shows, and the solid itself is the ellipsoid in the right panel.
{{FIGURE}}
Any point added outside the ellipsoid would contribute a negative amount, so $E$ is maximal.</p>
<p>For part (b) set $u=x$, $v=\sqrt{2}\,y$, and $w=\sqrt{3}\,z$.
The Jacobian of this substitution is $1/\sqrt{6}$, and the ellipsoid becomes the unit ball $B\colon u^2+v^2+w^2\leq 1$, so</p>
<div class="display">$$\iiint_E (1-x^2-2y^2-3z^2)\,dV=\frac{1}{\sqrt{6}}\iiint_B (1-u^2-v^2-w^2)\,dV.$$</div>
<p>Spherical coordinates in the $uvw$-space, with $r$ the distance to the origin and $\varphi$ the angle from the positive $w$-axis,
turn the last integral into</p>
<div class="display">$$\frac{1}{\sqrt{6}}\int_0^{2\pi}\int_0^{\pi}\int_0^1 (1-r^2)\,r^2\sin\varphi\,dr\,d\varphi\,d\theta
=\frac{1}{\sqrt{6}}\cdot 4\pi\left[\frac{r^3}{3}-\frac{r^5}{5}\right]_0^1=\frac{8\pi}{15\sqrt{6}}.$$</div>
<p>Therefore the exact maximum value is $\dfrac{8\pi}{15\sqrt{6}}=\dfrac{4\pi\sqrt{6}}{45}\approx 0.684$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
