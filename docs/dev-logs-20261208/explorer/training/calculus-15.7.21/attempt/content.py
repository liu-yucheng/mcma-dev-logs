"""Content of the solution page for exercise 15.7.21."""

TITLE = "15.7 Triple Integrals, Exercise 21"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 21</span>'
)

PROBLEM_HTML = r"""
<p>Use a triple integral to find the volume of the given solid.</p>
<p>The solid enclosed by the cylinder $y=x^{2}$ and the planes $z=0$ and $y+z=1$.</p>
"""

SOLUTION_HTML = r"""
<p>The parabolic cylinder $y=x^{2}$ meets the plane $y=1$ along the two lines $x=\pm 1$, so the solid
stands over the parabolic region $D=\{(x,y):-1\le x\le 1,\ x^{2}\le y\le 1\}$ of the $xy$-plane,
drawn at the left of the figure.</p>
<p>Above each point of $D$ the solid reaches from the floor $z=0$ up to the plane $y+z=1$, so the
$z$-limits are $0\le z\le 1-y$. The right panel shows the parabolic wall, the floor, and the slanted
top plane, which meet along the red curves.</p>
{{FIGURE}}
<p>With the order $dz\,dy\,dx$ the volume is</p>
<div class="display">$$V=\int_{-1}^{1}\int_{x^{2}}^{1}\int_{0}^{1-y}dz\,dy\,dx
=\int_{-1}^{1}\int_{x^{2}}^{1}\left(1-y\right)dy\,dx.$$</div>
<p>The inner integral is $\left[y-\frac{y^{2}}{2}\right]_{x^{2}}^{1}=\frac{1}{2}-x^{2}+\frac{x^{4}}{2}$,
so</p>
<div class="display">$$V=\int_{-1}^{1}\left(\frac{1}{2}-x^{2}+\frac{x^{4}}{2}\right)dx
=2\left(\frac{1}{2}-\frac{1}{3}+\frac{1}{10}\right).$$</div>
<p>Therefore the volume is</p>
<div class="display">$$V=\boxed{\frac{8}{15}}.$$</div>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
