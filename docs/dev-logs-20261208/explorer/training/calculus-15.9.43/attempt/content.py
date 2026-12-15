"""Content of the solution page for exercise 15.9.43."""

TITLE = "15.9 Triple Integrals in Spherical Coordinates, Exercise 43"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.9 Triple Integrals in Spherical Coordinates</a><span class="sep">&gt;</span>'
    '<span>Exercise: 43</span>'
)

PROBLEM_HTML = r"""
<p>Use a graphing device to draw a silo consisting of a cylinder with radius $3$ and height $10$ surmounted by a hemisphere.</p>
"""

SOLUTION_HTML = r"""
<p>The silo is the union of two surfaces. The wall is the cylinder $x^2+y^2=9$ with $0\leq z\leq 10$,
and the roof is the upper half of the sphere of radius $3$ centred at $(0,0,10)$,
that is, $x^2+y^2+(z-10)^2=9$ with $z\geq 10$.</p>
<p>A graphing device draws one surface at a time, so each piece is entered in parametric form.
For the wall take $x=3\cos t$, $y=3\sin t$, $z=s$ with $0\leq t\leq 2\pi$ and $0\leq s\leq 10$;
for the roof take $x=3\sin u\cos v$, $y=3\sin u\sin v$, $z=10+3\cos u$ with
$0\leq u\leq \pi/2$ and $0\leq v\leq 2\pi$, where $u$ is measured down from the top of the dome.</p>
{{FIGURE}}
<p>The two pieces meet on the circle $x^2+y^2=9$, $z=10$, which is the rim of the wall;
because the base of the hemisphere is that same circle, the roof closes the silo with no gap or overhang.
The dome adds $3$ units above the wall, so the silo is $13$ units tall.</p>
<p>For a check of the drawing, the same numbers give the enclosed volume
$\pi(3)^2(10)+\frac{2}{3}\pi(3)^3=90\pi+18\pi=108\pi\approx 339.3$ cubic units,
which is the volume of the cylinder plus that of a half sphere of radius $3$.</p>
"""

FIGURE = "attempt/part1_figure1.png"
FIGURE_CLASS = "figure wide"
