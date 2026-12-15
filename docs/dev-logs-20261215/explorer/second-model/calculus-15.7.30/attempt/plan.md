# Plan

## Classification

Six iterated integrals over a solid bounded by a cylinder and two planes.
Figure family: "six iterated integrals", four panels, one figure:
one 3D solid on top and one row of three 2D projections $D_1$, $D_2$, $D_3$ below.

## Sub-problems

1. Describe the solid $E$ in set notation and identify the cylinder, the caps, and the symmetry.
2. Find the three coordinate-plane projections $D_{xy}$, $D_{xz}$, $D_{yz}$.
3. Write the six iterated integrals, one for each permutation of $(x,y,z)$ as inner, middle, and outer variable, grouped by the role of $x$, and state the projection domain of each.

## Quantities

- $E=\{(x,y,z): -2\le x\le 2,\ y^{2}+z^{2}\le 9\}$, a can of radius $3$ and length $4$ along the $x$-axis.
- $D_{xy}=[-2,2]\times[-3,3]$ (rectangle), $D_{xz}=[-2,2]\times[-3,3]$ (same rectangle), $D_{yz}=\{(y,z): y^{2}+z^{2}\le 9\}$ (disk).
- Inner $z$ bounds $z=\pm\sqrt{9-y^{2}}$; inner $y$ bounds $y=\pm\sqrt{9-z^{2}}$; inner $x$ bounds $x=\pm 2$.
- Volume check value $V=36\pi$; second check value $\iiint_E (y^{2}+z^{2})\,dV=162\pi$.

## Figure list

1. `attempt/part1_figure1.py` builds one composite `attempt/part1_figure1.png` with four panels.
   - Top 3D panel answers: "What is the solid $E$?" It shows the cylinder wall in translucent blue-violet, the two tan end caps, and the teal generating disk slice (ring plus spokes) at the mid-plane $x=0$, with signed axes through the origin and two decisive rim points marked.
   - Bottom left panel $D_1$ answers: "What is the projection of $E$ onto the $xy$-plane, used when $x$ is outer or middle and $z$ is inner?" It is the rectangle $[-2,2]\times[-3,3]$.
   - Bottom middle panel $D_2$ answers: "What is the projection of $E$ onto the $xz$-plane, used when $x$ is outer or middle and $y$ is inner?" It is the same rectangle shape $[-2,2]\times[-3,3]$.
   - Bottom right panel $D_3$ answers: "What is the projection of $E$ onto the $yz$-plane, used when $x$ is innermost?" It is the disk $y^{2}+z^{2}\le 9$ of radius $3$.

## Verification plan

- `attempt/part1_step1.py` (SymPy, exact): integrate $f=1$ and $f=y^{2}+z^{2}$ through all six written orders, assert $36\pi$ and $162\pi$; verify the bounds lie on $y^{2}+z^{2}=9$, are real exactly for $|y|\le 3$ and $|z|\le 3$, and the semicircle identity $\int_{-3}^{3}\sqrt{9-y^{2}}\,dy=9\pi/2$.
- `attempt/part1_step2.py` (SciPy and NumPy, numerical): evaluate all six orders with `nquad`, estimate the volume and the moment by Monte Carlo sampling in the bounding box $[-2,2]\times[-3,3]\times[-3,3]$.
