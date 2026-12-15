"""Content of the solution page for exercise 12.6.32."""

TITLE = "12.6 Cylinders and Quadric Surfaces, Exercise 32"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">12.6 Cylinders and Quadric Surfaces</a><span class="sep">&gt;</span>'
    '<span>Exercise: 32</span>'
)

PROBLEM_HTML = r"""
<p>Reduce the equation to one of the standard forms, classify the surface, and sketch it.</p>
<div class="display">$$y^2 = x^2 + 4z^2 + 4$$</div>
"""

SOLUTION_HTML = r"""
<p>No variable appears to the first power, so the squares are already complete and the origin is
the centre of the surface. Collecting the squared terms on the left and dividing by $4$ gives the
standard form.</p>
<div class="display">$$y^2 - x^2 - 4z^2 = 4 \qquad \Longleftrightarrow \qquad \frac{y^2}{2^2} - \frac{x^2}{2^2} - \frac{z^2}{1^2} = 1$$</div>
<p>One squared term is positive, two are negative, and the right side is $1$, so the surface is a
<em>hyperboloid of two sheets</em> with transverse axis the $y$-axis. Its two vertices lie on that
axis, at $(0,2,0)$ and $(0,-2,0)$, and the surface has no point with $|y|<2$, so the sheets never
meet.</p>
<p>The traces show the same thing. For $|k|\ge 2$ the trace in $y=k$ is the ellipse
$x^2+4z^2=k^2-4$, which shrinks to the single vertex when $|k|=2$, and for $|k|<2$ that trace is
empty. The traces in $x=k$ and in $z=k$ are the hyperbolas $y^2-4z^2=4+k^2$ and
$y^2-x^2=4k^2+4$, whose branches open along the $y$-axis.</p>
<p>The sketch shows the two sheets as an upper cup and a lower cup that open away from each other.</p>
{{FIGURE}}
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
