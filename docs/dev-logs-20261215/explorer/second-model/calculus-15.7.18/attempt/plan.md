# Plan

## Sub-problems

1. Characterize the solid $E$ from the four bounding surfaces plus the first-octant
   restriction. Write $E$ in set notation with bounds in which no inner limit uses a
   variable that is not yet integrated out.
2. Project $E$ onto the $xy$-plane along the $z$-axis and identify the projection region.
3. Set up the iterated integral in the order $dz\,dx\,dy$ and evaluate it exactly.
4. Verify the value symbolically and numerically, then build the standalone page.

## Quantities

- Bounds: $0 \le y \le 3$, $0 \le x \le y/3$, $0 \le z \le \sqrt{9 - y^2}$.
- Projection on the $xy$-plane: triangle $D$ with vertices $(0,0)$, $(1,3)$, $(0,3)$.
- Target: $\iiint_E z\,dV$. Hand value: $27/8$.
- Secondary sanity quantities: volume of $E$ equals $3$; mean value of $z$ on $E$
  equals $9/8$.

## Figure list

- `attempt/part1_figure1.png` — two panels, one question: "What does the solid $E$
  look like, what is its projection $D$ on the $xy$-plane, and how do the three bounds
  read off the geometry?"
  - Left panel: 2D projection triangle $D$ in orange with equal aspect, edges labeled
    $y = 3x$ and $y = 3$, vertex $(1,3)$ marked.
  - Right panel: 3D solid $E$ — translucent tan planar faces ($z=0$ triangle, $x=0$
    quarter disk, $y=3x$ face), blue-violet quarter-cylinder wall $y^2+z^2=9$,
    blue-violet boundary edges, decisive vertices $(1,3,0)$ and $(0,0,3)$ marked,
    dashed rays parallel to $z$ from the cylinder-plane intersection curve down to the
    orange projected outline on the $xy$-plane.

## Verification script list

- `attempt/part1_step1.py` — three exact SymPy iterated orders, SciPy adaptive
  quadrature, Gauss-Legendre quadrature of the reduced integral, seeded Monte Carlo,
  volume and mean checks, boundary vertex checks.

## Style notes

- First-octant solid: draw only the three positive half-axes from the origin, no
  negative tails.
- Camera: elev about 22, azim about 30; equal box aspect; isotropic limits.
- Reference plotting module copied verbatim into `attempt/plot_style.py`.
