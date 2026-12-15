"""Content of the solution page for exercise 15.7.30."""

TITLE = "15.7 Triple Integrals, Exercise 30"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.7 Triple Integrals</a><span class="sep">&gt;</span>'
    '<span>Exercise: 30</span>'
)

PROBLEM_HTML = r"""
<p>Express the integral $\iiint_E f(x,y,z)\,dV$ as an iterated integral in six different ways, where $E$ is the
solid bounded by the given surfaces.</p>
<div class="display">$$y^{2}+z^{2}=9,\qquad x=-2,\qquad x=2.$$</div>
"""

SOLUTION_HTML = r"""
<p>The surface $y^{2}+z^{2}=9$ is a circular cylinder of radius $3$ whose axis is the $x$-axis, and the planes
$x=-2$ and $x=2$ cut a length of it. The solid $E$ is therefore a short drum: every point of it satisfies
$y^{2}+z^{2}\le 9$ and $-2\le x\le 2$, and the order of integration only decides which variable is described
first.</p>
<p>Because the cylinder runs parallel to the $x$-axis, two of its projections are the same rectangle. On the
$xy$-plane the shadow is $-2\le x\le 2$, $-3\le y\le 3$; on the $xz$-plane it is $-2\le x\le 2$,
$-3\le z\le 3$, which is the same rectangle relabelled; and on the $yz$-plane it is the disk $y^{2}+z^{2}\le 9$
that the drum stands on.</p>
{{FIGURE}}
<p>With $x$ as the outer variable the section of $E$ is that disk, and the remaining two variables may come in
either order:</p>
<div class="display">$$\int_{-2}^{2}\int_{-3}^{3}\int_{-\sqrt{9-y^{2}}}^{\sqrt{9-y^{2}}}f\,dz\,dy\,dx,
\qquad
\int_{-2}^{2}\int_{-3}^{3}\int_{-\sqrt{9-z^{2}}}^{\sqrt{9-z^{2}}}f\,dy\,dz\,dx.$$</div>
<p>With $y$ as the outer variable the section is a rectangle in $x$ and $z$, whose height shrinks as $|y|$
grows; the two orders differ only in which of $x$ and $z$ is integrated first:</p>
<div class="display">$$\int_{-3}^{3}\int_{-2}^{2}\int_{-\sqrt{9-y^{2}}}^{\sqrt{9-y^{2}}}f\,dz\,dx\,dy,
\qquad
\int_{-3}^{3}\int_{-\sqrt{9-y^{2}}}^{\sqrt{9-y^{2}}}\int_{-2}^{2}f\,dx\,dz\,dy.$$</div>
<p>With $z$ as the outer variable the same rectangle appears once more, now with the width set by $z$:</p>
<div class="display">$$\int_{-3}^{3}\int_{-2}^{2}\int_{-\sqrt{9-z^{2}}}^{\sqrt{9-z^{2}}}f\,dy\,dx\,dz,
\qquad
\int_{-3}^{3}\int_{-\sqrt{9-z^{2}}}^{\sqrt{9-z^{2}}}\int_{-2}^{2}f\,dx\,dy\,dz.$$</div>
<p>All six integrals describe the same drum, so the choice between them depends only on the integrand.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
