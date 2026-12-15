# Plan

## Sub-problems

1. Part (a): describe the wedge E in set notation and express its volume as
   one iterated triple integral with correct bounds.
   - Quantity: the iterated integral $V = \iiint_E dV$.
   - Key facts: the cylinder $y^2+z^2=1$ has rulings parallel to the $x$-axis.
     The planes give $y \le x \le 1$.
     The projection on the $yz$-plane is the quarter disk
     $y^2+z^2 \le 1$, $y,z \ge 0$.
   - Canonical order: $dx\,dz\,dy$ with the quarter-disk projection.
     Equivalent order $dz\,dy\,dx$ kept as a cross-check.
2. Part (b): evaluate the integral exactly.
   - Quantity: the exact value of $V$.
   - Route: the Table of Integrals entry
     $\int\sqrt{a^2-u^2}\,du=\frac{u}{2}\sqrt{a^2-u^2}+\frac{a^2}{2}\sin^{-1}\frac{u}{a}+C$
     for the first piece, plus the substitution $u=1-y^2$ for the second.
   - Expected result: $V = \pi/4 - 1/3$.

## Figure list

1. attempt/part1_figure1.png — two panels, triple-integral-solid family.
   - Question answered: what solid do the bounds describe, what is its
     projection on the $yz$-plane, and how do the plane $y=x$, the plane $x=1$
     and the cylinder $y^2+z^2=1$ bound it?
   - Left panel: 2D quarter-disk projection $D$ on the $yz$-plane, orange
     fill, equal aspect, axes labeled $y$ and $z$.
   - Right panel: 3D solid with translucent tan planar faces ($y=0$, $z=0$,
     $x=1$, $y=x$), blue-violet cylinder patch, dashed projection rays along
     $-x$ onto the $yz$-plane, orange projected outline, labeled bounds, and
     the decisive vertices $(1,1,0)$ and $(0,0,1)$.
   - Camera: the reference azimuth range 28–34 hides the face $y=x$
     (outward normal $(-1,1,0)/\sqrt2$ points away from that camera).
     The prompt rule "the face that the sentence discusses must not be hidden"
     therefore moves the camera to elev 24, azim 62, inside the sanctioned
     50–65 escape range. From that pose both named planes and the cylinder are
     visible and the $yz$-plane stays behind the solid.

## Verification plan

- attempt/part1_step1.py: SymPy — the two set descriptions of E agree on a
  rational sample, the vertices lie on the named faces, and two independent
  integration orders give $\pi/4-1/3$.
- attempt/part1_step2.py: SciPy tplquad over the part (a) bounds, Monte Carlo
  in the unit cube, and quad on the reduced integral.
- attempt/part2_step1.py: SymPy — the Table of Integrals antiderivative
  differentiates back to $\sqrt{1-y^2}$, both pieces evaluate, and the full
  triple integral returns $\pi/4-1/3$.
- attempt/part2_step2.py: quad, trapezoid on a fine grid, and mpmath at 50
  digits all match $\pi/4-1/3$.
- Figure residuals are asserted inside attempt/part1_figure1.py.
