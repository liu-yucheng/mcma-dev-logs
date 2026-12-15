"""Content of the solution page for exercise 15.7.22."""

TITLE = "15.7 Triple Integrals, Exercise 22"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 22</span>'
)

PROBLEM_HTML = r"""
<p>Use a triple integral to find the volume of the given solid.</p>
<p>The solid enclosed by the cylinder $x^{2}+z^{2}=4$ and the planes $y=-1$ and $y+z=4$.</p>
"""

SOLUTION_HTML = r"""
<p>The cylinder $x^{2}+z^{2}=4$ runs parallel to the $y$-axis, so the solid projects onto the disk
$D=\{(x,z):x^{2}+z^{2}\le 4\}$ of radius $2$ in the $xz$-plane, drawn at the left of the figure.</p>
<p>At each point of $D$ the solid runs from the plane $y=-1$ up to the plane $y+z=4$, so
$y$ ranges from $-1$ to $4-z$. The right panel shows the cylinder wall, the two cutting planes, and the
elliptic rim where the slanted plane meets the cylinder.</p>
{{FIGURE}}
<p>Integrating first along the $y$-direction, the volume is</p>
<div class="display">$$V=\iint_D\int_{-1}^{4-z}dy\,dA
=\iint_D\left(4-z+1\right)dA=\iint_D\left(5-z\right)dA.$$</div>
<p>The disk $D$ has area $4\pi$, and $\iint_D z\,dA=0$, because $D$ is symmetric about the $z=0$ line and
the integrand $z$ changes sign there.</p>
<div class="display">$$V=5\iint_D dA-\iint_D z\,dA=5\left(4\pi\right)-0=\boxed{20\pi}$$</div>
<p>The answer does not depend on the $z$-dependent top, only on its average height $5$ above the floor
$y=-1$, which is what the symmetry step shows.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
