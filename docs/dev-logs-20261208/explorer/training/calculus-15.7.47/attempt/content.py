"""Content of the solution page for exercise 15.7.47."""

TITLE = "15.7 Triple Integrals, Exercise 47"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 47</span>'
)

PROBLEM_HTML = r"""
<p>Set up, but do not evaluate, integral expressions for (a) the mass, (b) the center of mass,
and (c) the moment of inertia about the $z$-axis.<br>
The solid enclosed by the cylinder $y=x^2$ and the planes $z=0$ and $y+z=1$; \quad
$\rho(x,y,z)=\sqrt{x^2+y^2}$</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"

SOLUTION_HTML = r"""
<p>The boundary of the solid has three pieces: the parabolic wall $y=x^2$, the floor $z=0$,
and the roof $y+z=1$. The roof meets the floor on the line $y=1$, and the wall meets that line
at $x=\pm1$, so the projection is the plane region $D$ with $-1\le x\le1$ and $x^2\le y\le1$.</p>
{{FIGURE}}
<p>A vertical line through a point of $D$ enters the solid at $z=0$ and leaves it at the roof,
where $z=1-y$. The solid is therefore described by $-1\le x\le1$, $x^2\le y\le1$, $0\le z\le1-y$,
and the volume element is $dV=dz\,dy\,dx$.</p>
<p>(a) With the density $\rho=\sqrt{x^2+y^2}$, the mass is</p>
<div class="display">$$m=\int_{-1}^{1}\int_{x^{2}}^{1}\int_{0}^{1-y}\sqrt{x^2+y^2}\,dz\,dy\,dx.$$</div>
<p>(b) The center of mass is $\left(\bar{x},\bar{y},\bar{z}\right)=\frac{1}{m}\left(M_{yz},M_{xz},M_{xy}\right)$,
and each first moment uses the same three limits:</p>
<div class="display">$$\begin{aligned}
M_{yz}&=\int_{-1}^{1}\int_{x^{2}}^{1}\int_{0}^{1-y}x\sqrt{x^2+y^2}\,dz\,dy\,dx,\\
M_{xz}&=\int_{-1}^{1}\int_{x^{2}}^{1}\int_{0}^{1-y}y\sqrt{x^2+y^2}\,dz\,dy\,dx,\\
M_{xy}&=\int_{-1}^{1}\int_{x^{2}}^{1}\int_{0}^{1-y}z\sqrt{x^2+y^2}\,dz\,dy\,dx.
\end{aligned}$$</div>
<p>(c) The squared distance from a point of the solid to the $z$-axis is $x^2+y^2$, and the density
supplies one more factor $\sqrt{x^2+y^2}$, so</p>
<div class="display">$$I_z=\int_{-1}^{1}\int_{x^{2}}^{1}\int_{0}^{1-y}\left(x^2+y^2\right)^{3/2}dz\,dy\,dx.$$</div>
<p>The exercise asks for the expressions only, so no antiderivative is computed here.</p>
"""
