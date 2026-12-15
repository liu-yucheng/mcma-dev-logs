# Plan

## Task classification

Maximize a triple integral over a free region $E$.
The integrand $f(x,y,z) = 1 - x^2 - 2y^2 - 3z^2$ is a fixed continuous function.
The region is the unknown, so this is a region-selection problem, not a fixed-region computation.
Part (b) then evaluates the integral over the optimal region exactly.

## Sub-problems and quantities

1. Part (a), quantity: the region $E$.
   Key fact: $\iiint_E f\, dV$ is largest when $E$ is exactly the set where $f \ge 0$.
   Including points with $f < 0$ subtracts mass, and omitting points with $f > 0$ discards mass.
   The set $\{f \ge 0\}$ is the solid ellipsoid $x^2 + 2y^2 + 3z^2 \le 1$, centered at the origin, with semiaxes
   $a = 1$ along $x$, $b = 1/\sqrt{2}$ along $y$, $c = 1/\sqrt{3}$ along $z$.
   The boundary contributes nothing because $f = 0$ there.
2. Part (b), quantity: the exact maximum value $M = \iiint_E f\, dV$.
   Method 1 (stretch to a ball): substitute $x = u$, $y = v/\sqrt{2}$, $z = w/\sqrt{3}$, so $E$ maps to the unit ball $B$
   with constant Jacobian $\partial(x,y,z)/\partial(u,v,w) = 1/\sqrt{6}$, and the integrand becomes $1 - (u^2+v^2+w^2)$.
   Then integrate $1 - \rho^2$ over the ball in spherical coordinates with the factor $\rho^2 \sin\varphi$.
   Method 2 (ellipsoid moments): use $V_E = \frac{4\pi}{3}abc$ and $\iiint_E x^2\,dV = \frac{4\pi}{15}a^3bc$ and its
   permutations, then form $M = V_E - \iiint x^2 - 2\iiint y^2 - 3\iiint z^2$.
   CAS presentation: state the SymPy command and its output, then verify independently with a second symbolic route
   and two numerical routes.

## Expected result (checked by the scripts, not assumed)

$M = \dfrac{8\pi}{15\sqrt{6}} = \dfrac{4\sqrt{6}\,\pi}{45} \approx 0.68419$.

## Figure list

1. `attempt/part1_figure1.png` — two panels, one question:
   what does the maximizing region $E$ look like, and what are its projection and $z$-bounds?
   Left panel: the projection $D = \{x^2 + 2y^2 \le 1\}$ of $E$ onto the $xy$-plane, orange fill, equal aspect,
   vertices $(1,0)$ and $(0, 1/\sqrt{2})$ marked.
   Right panel: the translucent blue-violet ellipsoid $x^2 + 2y^2 + 3z^2 = 1$ with the orange equatorial outline
   $x^2 + 2y^2 = 1$ on the $z=0$ plane, dashed vertical drops parallel to $z$ from characteristic surface points to
   the $xy$-plane, and the vertices $(1,0,0)$ and $(0,0,1/\sqrt{3})$ marked.
   The figure family is the triple-integral solid family (2 panels: 2D projection plus 3D solid).

## Verification scripts

- `attempt/part1_step1.py`: SymPy check that $f \ge 0$ is equivalent to $x^2 + 2y^2 + 3z^2 \le 1$;
  numerical sampling check that inside points have $f \ge 0$ and outside points have $f < 0$;
  Monte Carlo comparison of the integral over $E$ against the integral over a strictly larger region
  (the unit ball, which contains $E$) to confirm that adding points with $f<0$ lowers the value.
- `attempt/part2_step1.py`: SymPy exact evaluation through the ball substitution and through the ellipsoid moments;
  assert both equal $\frac{8\pi}{15\sqrt6}$.
- `attempt/part2_step2.py`: independent numerical evaluation with SciPy triple quadrature in the order
  $z$, then $y$, then $x$ over the projected bounds, plus a Monte Carlo estimate; both must agree with the exact value.

## Quality gates for the figure

- Residual of the equatorial outline and of every drop endpoint in the ellipsoid equation must be zero to machine precision.
- Equal aspect in the 2D panel; isotropic data limits and equal box aspect in the 3D panel.
- Camera elev 22, azim 30; signed axes through the origin; no grid, title, legend, colorbar, or frame.
- Open the PNG and inspect; then render the page and inspect the embedded image.
