"""Content of the solution page for exercise 15.7.39."""

TITLE = "15.7 Triple Integrals, Exercise 39"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 39</span>'
)

PROBLEM_HTML = r"""
<p>Find the mass and center of mass of the solid $E$ with the given density function $\rho$.</p>
<p>$E$ is the solid that lies under the plane $z=1+x+y$ and above the region in the $xy$-plane bounded by the
curves $y=\sqrt{x}$, $y=0$, and $x=1$; $\rho(x,y,z)=2$.</p>
"""

SOLUTION_HTML = r"""
<p>The base of the solid is the region $D$ under the curve $y=\sqrt{x}$ and above the $x$-axis, from $x=0$ to
$x=1$. Above each point of $D$ the solid runs from the floor $z=0$ to the plane $z=1+x+y$, so the mass is</p>
<div class="display">$$m=\iiint_E 2\,dV=2\int_{0}^{1}\int_{0}^{\sqrt{x}}\int_{0}^{1+x+y}dz\,dy\,dx
=2\int_{0}^{1}\int_{0}^{\sqrt{x}}(1+x+y)\,dy\,dx=\frac{79}{30}.$$</div>
{{FIGURE}}
<p>Each moment is the same integral over $D$ with one extra factor under the integrand. For the moment about
the $yz$-plane that factor is $x$:</p>
<div class="display">$$M_{yz}=2\int_{0}^{1}\int_{0}^{\sqrt{x}}x(1+x+y)\,dy\,dx=\frac{179}{105},
\qquad \bar{x}=\frac{M_{yz}}{m}=\frac{358}{553}\approx 0.65.$$</div>
<p>For the moment about the $xz$-plane the extra factor is $y$, so the inner integral combines $y(1+x)$ with
$y^{2}$:</p>
<div class="display">$$M_{xz}=2\int_{0}^{1}\int_{0}^{\sqrt{x}}y(1+x+y)\,dy\,dx=\frac{11}{10},
\qquad \bar{y}=\frac{M_{xz}}{m}=\frac{33}{79}\approx 0.42.$$</div>
<p>For the moment about the $xy$-plane the extra factor is $z$, so the inner integral is
$\tfrac{1}{2}(1+x+y)^{2}$:</p>
<div class="display">$$M_{xy}=2\int_{0}^{1}\int_{0}^{\sqrt{x}}\tfrac{1}{2}(1+x+y)^{2}\,dy\,dx=\frac{571}{210},
\qquad \bar{z}=\frac{M_{xy}}{m}=\frac{571}{553}\approx 1.03.$$</div>
<p>The mass is therefore $79/30$ and the center of mass is
$\left(\tfrac{358}{553}, \ \tfrac{33}{79}, \ \tfrac{571}{553}\right)\approx(0.65, 0.42, 1.03)$.
The point sits a little to the right of the centroid of $D$, because the ceiling $z=1+x+y$ is highest where
$x$ and $y$ are largest and the volume collects there.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
