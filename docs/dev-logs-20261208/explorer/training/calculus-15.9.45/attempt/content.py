"""Content of the solution page for exercise 15.9.45."""
import base64
import pathlib

_STATEMENT = pathlib.Path(__file__).with_name("part1_figure2.png")
_STATEMENT_URI = base64.b64encode(_STATEMENT.read_bytes()).decode("ascii")

TITLE = "15.9 Triple Integrals in Spherical Coordinates, Exercise 45"

CRUMBS_HTML = (
    '<a href="#">Home</a><span class="sep">&gt;</span>'
    '<a href="#">Calculus, Early Transcendentals</a><span class="sep">&gt;</span>'
    '<a href="#">15.9 Triple Integrals in Spherical Coordinates</a><span class="sep">&gt;</span>'
    '<span>Exercise: 45</span>'
)

PROBLEM_HTML = (
    r'<p>The surfaces $\rho=1+\frac{1}{5}\sin m\theta\,\sin n\phi$ have been used as models for tumors. '
    r'The "bumpy sphere" with $m=6$ and $n=5$ is shown. Use a computer algebra system to find the volume it encloses.</p>'
    '<p style="text-align:center;margin:10px 0 2px">'
    '<img width="230" alt="bumpy sphere" src="data:image/png;base64,' + _STATEMENT_URI + '"></p>'
)

SOLUTION_HTML = r"""
<p>In spherical coordinates the surface is $\rho=1+\frac{1}{5}\sin 6\theta\,\sin 5\phi$,
with $\theta$ the azimuthal angle and $\phi$ measured down from the positive $z$-axis.
The extra term never exceeds $1/5$ in size, so $\rho$ stays between $0.8$ and $1.2$ and the surface never reaches the origin.
It therefore encloses the solid that lies between the origin and the surface.</p>
{{FIGURE}}
<p>The volume element is $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$, and the inner integral over $\rho$ gives $\rho^3/3$, so</p>
<div class="display">$$V=\frac{1}{3}\int_0^{2\pi}\int_0^{\pi}\left(1+\frac{1}{5}\sin 6\theta\,\sin 5\phi\right)^3\sin\phi\,d\phi\,d\theta.$$</div>
<p>Write $a=1/5$ and $s=\sin 6\theta\,\sin 5\phi$. Then the cube is $1+3as+3a^2s^2+a^3s^3$,
and the terms in $s$ and in $s^3$ contribute nothing, because each of them carries an odd power of $\sin 6\theta$,
whose mean over a full turn is zero.</p>
<p>Only the constant term and the $s^2$ term survive, and each of them separates into single integrals:
$\int_0^{2\pi}\sin^2 6\theta\,d\theta=\pi$, and two integrations by parts give
$\int_0^{\pi}\sin^2 5\phi\,\sin\phi\,d\phi=1-\frac{1}{1-4\cdot 5^2}=\frac{100}{99}$.
A computer algebra system returns the same two numbers.</p>
<p>Hence $V=\frac{1}{3}\left(4\pi+\frac{3}{25}\cdot\frac{100\pi}{99}\right)
=\frac{1}{3}\left(4\pi+\frac{4\pi}{33}\right)=\frac{136\pi}{99}\approx 4.316$.
A sphere of radius $1$ would enclose $4\pi/3\approx 4.189$, so the bumps add about three percent to the volume.</p>
"""

FIGURE = "part1_figure1.png"
FIGURE_CLASS = "figure wide"
