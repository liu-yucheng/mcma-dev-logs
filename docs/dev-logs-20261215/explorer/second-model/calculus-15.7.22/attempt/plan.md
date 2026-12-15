# Plan

## Task

Use a triple integral to find the volume of the solid enclosed by the cylinder
$x^2+z^2=4$ and the planes $y=-1$ and $y+z=4$.

## Classification

Triple-integral volume of a solid bounded by one cylinder (rulings parallel to
the $y$-axis) and two planes. Figure family: triple-integral solid with a
companion 2D projection (2 panels), plus one 2D slice panel for the independent
check. Total: 2 figures, 3 panels.

## Sub-problems and quantities

1. Describe the solid. Projection $D$ on the $xz$-plane is the disk
   $x^2+z^2\le 4$; the $y$-bounds over $D$ are $-1$ (bottom plane) and $4-z$
   (slanted plane). Quantity: the set description
   $E=\{(x,z)\in D:\ -1\le y\le 4-z\}$ and the proof that $4-z>-1$ on all of $D$.
2. Set up and evaluate the triple integral in the order $y$, $z$, $x$.
   Quantity: $V$.
3. Independent check by slicing perpendicular to the $y$-axis: whole disk for
   $-1\le y\le 2$, circular segment for $2\le y\le 6$. Quantity: $V$ again.
4. Coordinate and numerical confirmations: cylindrical form with axis along
   $y$, SymPy exact evaluation, SciPy adaptive quadrature, Monte Carlo sampling.
   Quantity: $V=20\pi$ expected in every check.

## Figure list (one question each)

- `part1_figure1.png` (2 panels): "What is the solid, and what is its
  projection onto the $xz$-plane?" Left: projection disk $D$ in the $xz$-plane
  with the $y$-bounds over it. Right: the solid with translucent tan plane
  faces, blue-violet cylinder wall, the projection circle on the $y=0$ plane,
  and dashed rays parallel to the $y$-axis from characteristic rim points.
- `part1_figure2.png` (1 panel): "What does a cross-section at a fixed
  $y$ between 2 and 6 look like?" The disk cut by the line $z=4-y$ (shown for
  $y=3$, so the cut line is $z=1$).

## Verification map

- `part1_step1.py`: symbolic gap check $5-z\ge 3$ on $D$ (boundary
  minimization), symbolic inner integral $\int_{-1}^{4-z}dy=5-z$, numeric
  sampling of every boundary surface against the defining inequalities.
- `part1_step2.py`: exact iterated integral equals $20\pi$ (SymPy);
  SciPy `tplquad` agrees to quadrature tolerance.
- `part1_step3.py`: slice integral equals $20\pi$ (SymPy, two exact
  integrals); cylindrical-coordinate integral equals $20\pi$ (SymPy);
  numeric piecewise slice-area integration agrees.
- `part1_step4.py`: Monte Carlo volume in the bounding box
  $[-2,2]\times[-1,6]\times[-2,2]$, two seeds, compared with $20\pi$.
