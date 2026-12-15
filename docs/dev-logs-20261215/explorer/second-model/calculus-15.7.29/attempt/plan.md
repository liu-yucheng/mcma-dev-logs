# Plan

## Task

Express $\iiint_E f(x,y,z)\,dV$ as six iterated integrals, where
$E = \{(x,y,z) : 0 \le y \le 4 - x^2 - 4z^2\}$ is bounded by the paraboloid
$y = 4 - x^2 - 4z^2$ (vertex $(0,4,0)$, opening toward decreasing $y$) and the plane
$y = 0$.

## Sub-problems and quantities

1. Describe the solid: set notation, vertex, rim ellipse $x^2 + 4z^2 = 4$ at $y = 0$
   with semiaxes $2$ (along $x$) and $1$ (along $z$).
2. Find the three coordinate-plane projections:
   - $D_1$ on the $xz$-plane (collapse along $y$): the disk $x^2 + 4z^2 \le 4$.
   - $D_2$ on the $xy$-plane (collapse along $z$): $-2 \le x \le 2$, $0 \le y \le 4 - x^2$.
   - $D_3$ on the $yz$-plane (collapse along $x$): $-1 \le z \le 1$, $0 \le y \le 4 - 4z^2$.
3. Show that over each projection the fiber in the remaining variable is a single
   interval, so all six orders are single iterated integrals (no region splits).
4. Write the six orders: two with $y$ innermost (over $D_1$), two with $z$ innermost
   (over $D_2$), two with $x$ innermost (over $D_3$). Each order is one boxed result.
5. Consistency check: with $f \equiv 1$ every order must give the volume. Slice area at
   height $y$ is $\frac{\pi}{2}(4-y)$, so $V = 4\pi$; confirm all six orders and a
   numerical computation agree.

## Expected six orders (to be verified by script)

1. $dy\,dz\,dx$: $\displaystyle\int_{-2}^{2}\int_{-\sqrt{4-x^2}/2}^{\sqrt{4-x^2}/2}\int_0^{4-x^2-4z^2} f\,dy\,dz\,dx$
2. $dy\,dx\,dz$: $\displaystyle\int_{-1}^{1}\int_{-2\sqrt{1-z^2}}^{2\sqrt{1-z^2}}\int_0^{4-x^2-4z^2} f\,dy\,dx\,dz$
3. $dz\,dy\,dx$: $\displaystyle\int_{-2}^{2}\int_0^{4-x^2}\int_{-\sqrt{4-x^2-y}/2}^{\sqrt{4-x^2-y}/2} f\,dz\,dy\,dx$
4. $dz\,dx\,dy$: $\displaystyle\int_0^4\int_{-\sqrt{4-y}}^{\sqrt{4-y}}\int_{-\sqrt{4-x^2-y}/2}^{\sqrt{4-x^2-y}/2} f\,dz\,dx\,dy$
5. $dx\,dy\,dz$: $\displaystyle\int_{-1}^{1}\int_0^{4-4z^2}\int_{-\sqrt{4-y-4z^2}}^{\sqrt{4-y-4z^2}} f\,dx\,dy\,dz$
6. $dx\,dz\,dy$: $\displaystyle\int_0^4\int_{-\sqrt{4-y}/2}^{\sqrt{4-y}/2}\int_{-\sqrt{4-y-4z^2}}^{\sqrt{4-y-4z^2}} f\,dx\,dz\,dy$

Cross-check values for $f \equiv 1$ and for moments: $V = 4\pi$,
$\iiint_E x^2\,dV = \frac{8\pi}{3}$, $\iiint_E z^2\,dV = \frac{2\pi}{3}$,
$\iiint_E y\,dV = \frac{16\pi}{3}$, $\iiint_E x\,dV = \iiint_E z\,dV = 0$ (symmetry).

## Figure list (one figure, four panels; family "six iterated integrals")

`part1_figure1.png` answers one question: what is the solid $E$ and what are its three
coordinate-plane projections?

- Top panel: 3D solid $E$. Blue-violet translucent paraboloid, translucent tan base
  disk at $y = 0$, orange rim ellipse (the projected outline on the $xz$-plane), three
  to five dark-amber dashed rays parallel to $y$ from surface points down to the base
  plane, decisive vertex $(0,4,0)$ and rim point $(2,0,0)$ marked. Signed axes through
  the origin; camera elev 22, azim 30; isotropic limits from the data (margin 0.14);
  box aspect $(1,1,1)$.
- Bottom row: $D_1$ (ellipse $x^2 + 4z^2 = 4$), $D_2$ (parabola region
  $0 \le y \le 4 - x^2$), $D_3$ (parabola region $0 \le y \le 4 - 4z^2$), each an orange
  filled plane region with equal aspect, labeled bounds, and ticks at decisive values.

Plot coordinates swap for the 3D panel: matplotlib $(X, Y, Z)$ holds $(x, z, y)$, so the
paraboloid axis stands along the drawn vertical axis; axis labels are passed as
$("x", "z", "y")$.

## Page budget (for the final count)

- Display equations: 8 (statement surfaces, $E$ set, $D_1$-$D_3$ block, 6 boxed orders,
  slice-volume line) plus the boxed $V = 4\pi$ line.
- Inline equations: roughly 30.
- Figures: 1 embedded PNG.

## Verification scripts

- `part1_step1.py`: SymPy exact evaluation of all six orders for $f \equiv 1$, plus
  moment identities across different orders.
- `part1_step2.py`: numerical checks (nested SciPy quadrature, Monte Carlo, and a
  membership cross-check of all six nested descriptions against the direct inequality).
- `part1_step3.py`: boundary checks (vertex, rim points, generic surface points, slice
  area formula).
