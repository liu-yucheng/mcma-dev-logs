"""Content of the solution page for exercise 15.7.28."""

TITLE = "15.7 Triple Integrals, Exercise 28"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 28</span>'
)

PROBLEM_HTML = r"""
<p>Sketch the solid whose volume is given by the iterated integral.</p>
<div class="display">$$\int_{0}^{2}\int_{0}^{2-y}\int_{0}^{4-y^{2}}dx\,dz\,dy.$$</div>
"""

SOLUTION_HTML = r"""
<p>The differentials are written in the order $dx\,dz\,dy$, so the innermost integral belongs to $x$. Reading
the limits from the outside in gives $0\le y\le 2$, then $0\le z\le 2-y$, then $0\le x\le 4-y^{2}$.</p>
<div class="display">$$E=\{(x,y,z):\ 0\le y\le 2,\ \ 0\le z\le 2-y,\ \ 0\le x\le 4-y^{2}\}.$$</div>
<p>For a fixed value of $y$ the section of $E$ is the rectangle $0\le z\le 2-y$, $0\le x\le 4-y^{2}$, so the
solid is a stack of rectangles that shrinks to the single point $(0,2,0)$ at the far end. Its ceiling is the
plane $z=2-y$, its curved side is the parabolic cylinder $x=4-y^{2}$, and its three flat sides lie in the
coordinate planes.</p>
<p>The three projections follow from the same limits. On the $xy$-plane the projection is the parabolic
region $0\le x\le 4-y^{2}$, $0\le y\le 2$; on the $yz$-plane it is the triangle $0\le z\le 2-y$; and on the
$xz$-plane it is the whole rectangle $0\le x\le 4$, $0\le z\le 2$, because the height $2-y$ reaches $2$ at
$y=0$ for every $x$.</p>
{{FIGURE}}
<p>The plane $z=2-y$ meets the cylinder $x=4-y^{2}$ along the curve $x=4-y^{2}$, $z=2-y$, which runs from
$(4,0,2)$ down to $(0,2,0)$. That curve closes the boundary of the solid, and the figure shows the two
surfaces, the curve, and the three projections.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
