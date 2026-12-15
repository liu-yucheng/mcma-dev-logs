# Plan

## Classification

Triple integral over a bounded solid with a constant density.
The task asks for the mass and the center of mass of $E$.

## Region

- The cylinder $z = 1 - y^2$ meets the plane $z = 0$ at $y = \pm 1$, so $-1 \le y \le 1$.
- Above $z = 0$ and under the cylinder: $0 \le z \le 1 - y^2$.
- Between $x = 0$ and $x + z = 1$: $0 \le x \le 1 - z$.
- $E = \{(x, y, z) : -1 \le y \le 1,\ 0 \le z \le 1 - y^2,\ 0 \le x \le 1 - z\}$.
- Equivalent four-inequality form: $x \ge 0$, $z \ge 0$, $x + z \le 1$, $z \le 1 - y^2$.

## Sub-problems and quantities

1. Describe $E$ and its projection $D$ on the $yz$-plane.
2. Mass $m = \iiint_E 4 \, dV$. Exact value expected as a fraction.
3. Moments $M_{yz} = \iiint_E 4x \, dV$, $M_{xz} = \iiint_E 4y \, dV$, $M_{xy} = \iiint_E 4z \, dV$.
   Use the symmetry $y \mapsto -y$ for $M_{xz}$.
4. Center of mass $(\bar{x}, \bar{y}, \bar{z}) = (M_{yz}/m, M_{xz}/m, M_{xy}/m)$.

## Figure list

- `part1_figure1.png`, one figure with three panels.
  - (a) Question: what are the projection $D$ and its bounds on the $yz$-plane?
  - (b) Question: how do the cylinder $z = 1 - y^2$ and the plane $x + z = 1$ meet along $x = y^2$, and which surface caps which part of the top?
  - (c) Question: what does the assembled solid look like, with all four boundary faces and the projection rays onto the plane $x = 0$?

## Verification map

- `part1_step1.py`: exact mass in two integration orders (SymPy), adaptive quadrature and fixed-seed Monte Carlo (SciPy).
- `part1_step2.py`: exact moments and center of mass (SymPy), adaptive quadrature (SciPy), balance identity $m \bar{x} = M_{yz}$ and $m \bar{z} = M_{xy}$.
- `part1_step3.py`: region equivalence on random points, midpoint voxel volume, vertex-surface membership, seam-curve residuals, center point inside $E$.
- `part1_figure1.py`: residual checks for every drawn curve, then render the figure.
