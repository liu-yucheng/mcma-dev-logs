# Working plan

## Classification

The equation is a quadratic equation in three variables. Its quadratic form has matrix
$\operatorname{diag}(1,-1,-4)$, with one positive eigenvalue and two negative eigenvalues.
The expected surface family is a double elliptic cone with its axis along the $x$-axis and its
vertex at the origin.

## Deductions and verification scripts

1. Set $x=k$. Verify that the trace is the ellipse
   $y^{2}+4z^{2}=k^{2}$ for $k\ne 0$ and the single point $(0,0,0)$ for $k=0$.
   Script: `part1_step1.py`.
2. Set $y=k$. Verify that the trace is the hyperbola $x^{2}-4z^{2}=k^{2}$ for $k\ne 0$
   and the pair of lines $x=\pm 2z$ for $k=0$. Script: `part1_step2.py`.
3. Set $z=k$. Verify that the trace is the hyperbola $x^{2}-y^{2}=4k^{2}$ for $k\ne 0$
   and the pair of lines $x=\pm y$ for $k=0$. Script: `part1_step3.py`.
4. Reduce the equation to standard form, check the quadratic-form signature, and verify the
   parametric representation numerically. Script: `part1_step4.py`.

## Figure plan

- `part1_figure1.png`: one trace-based 3D panel. It answers one question: how do the three
  trace families assemble into a double cone with axis $x$?
- Geometry: a pale gray wireframe of $x^{2}=y^{2}+4z^{2}$, with the three selected traces
  $x=\frac{3}{2}$ (blue ellipse), $y=2$ (teal hyperbola), and $z=1$ (red hyperbola).
- Axes pass through the origin because the surface is centered there.
- No extra panel is needed. Additional panels would repeat the same shape information.
