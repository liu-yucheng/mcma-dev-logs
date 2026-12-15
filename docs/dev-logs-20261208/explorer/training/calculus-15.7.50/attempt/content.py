"""Content of the solution page for exercise 15.7.50."""

TITLE = "15.7 Triple Integrals, Exercise 50"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 50</span>'
)

PROBLEM_HTML = r"""
<p>If $E$ is the solid $E$ bounded by the cylinder $y^2+z^2=9$ and the planes $x=0$, $y=3x$,
and $z=0$ in the first octant with density function $\rho(x,y,z)=x^2+y^2$, find the following
quantities, correct to three decimal places.<br>
(a) The mass<br>
(b) The center of mass<br>
(c) The moment of inertia about the $z$-axis</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"

SOLUTION_HTML = r"""
<p>The cylinder $y^2+z^2=9$ supplies the wall, and the plane $y=3x$ closes the solid at
$x=y/3$. The pair $(y,z)$ therefore fills the quarter disk of radius $3$, and the variable $x$
runs from $0$ to $y/3$.</p>
{{FIGURE}}
<p>Polar coordinates in the $yz$-plane, $y=s\cos\varphi$ and $z=s\sin\varphi$, describe the solid by
$0\le s\le3$, $0\le\varphi\le\frac{\pi}{2}$ and $0\le x\le\frac{s\cos\varphi}{3}$, with
$dV=s\,dx\,ds\,d\varphi$.</p>
<p>(a) The mass is the integral of $\rho=x^2+y^2$:</p>
<div class="display">$$m=\int_0^{\pi/2}\int_0^3\int_0^{s\cos\varphi/3}
\left(x^2+s^2\cos^2\varphi\right)s\,dx\,ds\,d\varphi=\frac{56}{5}=11.200.$$</div>
<p>(b) The first moments are $M_{yz}=\frac{171\pi}{128}$, $M_{xz}=\frac{63\pi}{8}$ and
$M_{xy}=\frac{21}{2}$, so the center of mass is</p>
<div class="display">$$\left(\bar{x},\bar{y},\bar{z}\right)=\frac{1}{m}\left(M_{yz},M_{xz},M_{xy}\right)
\approx\left(0.375,\ 2.209,\ 0.938\right).$$</div>
<p>(c) The squared distance to the $z$-axis is $x^2+y^2$, which is also the density, so the
integrand is $\left(x^2+y^2\right)^2$:</p>
<div class="display">$$I_z=\int_0^{\pi/2}\int_0^3\int_0^{s\cos\varphi/3}
\left(x^2+s^2\cos^2\varphi\right)^2 s\,dx\,ds\,d\varphi
=\frac{10464}{175}\approx59.794.$$</div>
<p>The solid is thin in the $x$-direction, which keeps $\bar{x}$ below $0.4$, and it hugs the
cylinder wall, which pushes $\bar{y}$ close to $2.2$.</p>
"""
