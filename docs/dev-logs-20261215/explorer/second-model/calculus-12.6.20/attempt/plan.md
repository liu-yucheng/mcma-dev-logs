# Plan

## Task classification

- Type: quadric-surface identification by traces (Section 12.6 wording "use traces to sketch and identify").
- Figure family: trace-based surface identification, one 3D panel with a pale wireframe, two or three highlighted trace curves, and black axes through the origin.

## Sub-problems and quantities

1. Traces in the planes $x = k$ (parallel to the $yz$-plane): reduce $y^2 - z^2 = k$ for $k > 0$, $k < 0$, and $k = 0$.
   Quantity: conic type, transverse-axis direction, and the degenerate level $k = 0$.
2. Traces in the planes $y = k$ (parallel to the $xz$-plane) and in the planes $z = k$ (parallel to the $xy$-plane).
   Quantity: parabola type, vertex coordinates, and opening direction of each family.
3. Identification of the quadric from the trace pattern.
   Quantity: name of the surface, standard form, vertex (saddle point), axis, and symmetry.

## Figure list

| File | Family | Question it answers |
| --- | --- | --- |
| `part1_figure1.png` | Trace-based identification, one 3D panel | What does the surface $x = y^2 - z^2$ look like, and how do the three trace families (one hyperbola and the two parabolas through the vertex) generate the saddle shape? |

Highlighted traces in the figure:

- Red: the hyperbola $y^2 - z^2 = 1$ in the plane $x = 1$ (one representative of the $x = k$ family).
- Blue: the parabola $x = -z^2$ in the plane $y = 0$ (one representative of the $y = k$ family, through the vertex, opening toward $-x$).
- Teal: the parabola $x = y^2$ in the plane $z = 0$ (one representative of the $z = k$ family, through the vertex, opening toward $+x$).

## Verification scripts

| Script | Method | Confirms |
| --- | --- | --- |
| `part1_step1.py` | SymPy exact | Factorization $y^2 - z^2 = (y - z)(y + z)$, trace reductions to standard hyperbola and parabola forms, quadratic-form classification of the quadric |
| `part1_step2.py` | NumPy numerical | Trace residual sampling on the surface, saddle Hessian eigenvalues $(2, -2)$, opening directions along $y = 0$ and $z = 0$ |

The figure script also asserts that every highlighted curve satisfies $x - y^2 + z^2 = 0$ to machine precision.
