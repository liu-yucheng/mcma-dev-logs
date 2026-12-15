"""Content of the solution page for exercise 15.7.49."""

TITLE = "15.7 Triple Integrals, Exercise 49"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 49</span>'
)

PROBLEM_HTML = r"""
<p>Let $E$ be the solid in the first octant bounded by the cylinder $x^2+y^2=1$ and the planes
$y=z$, $x=0$, and $z=0$ with the density function $\rho(x,y,z)=1+x+y+z$.
Use a computer algebra system to find the exact values of the following quantities for $E$.<br>
(a) The mass<br>
(b) The center of mass<br>
(c) The moment of inertia about the $z$-axis</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"

SOLUTION_HTML = r"""
<p>The solid lies in the first octant, inside the cylinder $x^2+y^2=1$ and below the plane $y=z$.
Its projection onto the $xy$-plane is the quarter disk $D$ of radius $1$.</p>
{{FIGURE}}
<p>The plane cuts the solid at the height $z=y$, so a point $(x,y)$ of $D$ carries the vertical
segment $0\le z\le y$. In cylindrical coordinates the solid is $0\le\theta\le\frac{\pi}{2}$,
$0\le r\le1$, $0\le z\le r\sin\theta$, with $dV=r\,dz\,dr\,d\theta$.</p>
<p>(a) The mass is the integral of $\rho=1+x+y+z$ over the solid, and the computer algebra system
reduces it to a rational multiple of $\pi$:</p>
<div class="display">$$m=\int_0^{\pi/2}\int_0^1\int_0^{r\sin\theta}
\left(1+r\cos\theta+r\sin\theta+z\right)r\,dz\,dr\,d\theta
=\frac{3\pi}{32}+\frac{11}{24}\approx0.753.$$</div>
<p>(b) The three first moments give the center of mass:</p>
<div class="display">$$\begin{aligned}
M_{yz}&=\int_E x\rho\,dV=\frac{7}{24},\qquad
M_{xz}=\int_E y\rho\,dV=\frac{\pi}{16}+\frac{4}{15},\\
M_{xy}&=\int_E z\rho\,dV=\frac{\pi}{32}+\frac{13}{90},\end{aligned}$$</div>
<div class="display">$$\left(\bar{x},\bar{y},\bar{z}\right)=\frac{1}{m}\left(M_{yz},M_{xz},M_{xy}\right)
\approx\left(0.387,\ 0.615,\ 0.322\right).$$</div>
<p>(c) The squared distance to the $z$-axis is $x^2+y^2=r^2$, so the moment of inertia is</p>
<div class="display">$$I_z=\int_0^{\pi/2}\int_0^1\int_0^{r\sin\theta}
r^2\left(1+r\cos\theta+r\sin\theta+z\right)r\,dz\,dr\,d\theta
=\frac{\pi}{16}+\frac{17}{60}\approx0.480.$$</div>
<p>The solid is small and sits near the $y$-axis, so $\bar{y}$ is the largest coordinate of the
center of mass, and the values above are exact.</p>
"""
