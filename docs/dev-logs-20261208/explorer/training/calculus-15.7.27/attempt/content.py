"""Content of the solution page for exercise 15.7.27."""

TITLE = "15.7 Triple Integrals, Exercise 27"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 27</span>'
)

PROBLEM_HTML = r"""
<p>Sketch the solid whose volume is given by the iterated integral.</p>
<div class="display">$$\int_0^1\int_0^{1-x}\int_0^{2-2z}dy\,dz\,dx.$$</div>
"""

SOLUTION_HTML = r"""
<p>The inner limits run $y$ from $0$ to $2-2z$, so for each fixed pair $(x,z)$ the solid runs from the
plane $y=0$ backward to the slanted plane $y+2z=2$.</p>
<p>The middle limits run $z$ from $0$ to $1-x$, and the outer limits run $x$ from $0$ to $1$.
Hence the solid stands over the triangle $T$ with vertices $(0,0)$, $(1,0)$, and $(0,1)$ in the
$xz$-plane, drawn at the left of the figure.</p>
{{FIGURE}}
<p>Over the edge $z=0$ of $T$ the height in the $y$-direction is $2$, and over the edge $x+z=1$ it
falls to $0$, so the top of the solid is the slanted plane $y+2z=2$.</p>
<p>Thus the solid is the pentahedron with the five faces $x=0$, $z=0$, $x+z=1$, $y=0$, and $y+2z=2$.
The middle panel shows how these planes cut each other, and the right panel shows the solid they bound.</p>
<p>Equivalently, the solid is the set of points $\{(x,y,z):0\le x\le 1,\ 0\le z\le 1-x,\
0\le y\le 2-2z\}$, which is the region that the three pairs of limits describe.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
