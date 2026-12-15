# Plan

## Task class

Quadric-surface identification from traces (Stewart, Section 12.6).
One surface, no lettered sub-parts, so the page has one part and one boxed result.

## Sub-problems and the quantity found in each

1. Reduce $4x^2 - 16y^2 + z^2 = 16$ to standard form; read off the type of
   quadric, its axis, and its semiaxes.
2. Compute the three trace families ($y = k$, $x = k$, $z = k$), including the
   degenerate line traces at $k = \pm 2$ and $k = \pm 4$, and use them to justify
   the sketch.
3. Sketch the surface with its decisive traces and box the identification.

## Verification map (two independent checks per result)

- `part1_step1.py` — SymPy exact checks: standard-form equivalence, exact trace
  families, exact degenerate line traces, tangent-plane identification of the
  degenerate values, and the parametrization-coverage identity that proves the
  surface is one connected sheet.
- `part1_step2.py` — NumPy/SciPy numerical checks: residual of 200000 random
  parametrized surface points, residuals of the three highlighted traces and of
  the four degenerate line traces, numerical confirmation of the trace
  classification at representative $k$ values, asymptotic-cone approach test, and
  a constrained minimization that finds the waist vertices $(\pm 2, 0, 0)$.

## Figure list

| File | Family | The one question it answers |
| --- | --- | --- |
| `part1_figure1.png` | Trace-based surface identification: one 3D panel, pale wireframe plus highlighted traces | What does the surface look like, and how do the waist ellipse $y = 0$ and the two coordinate-plane hyperbolas reveal a hyperboloid of one sheet with axis the $y$-axis? |

Highlighted traces in the figure (one representative per family, three families):

- Red: the waist ellipse $4x^2 + z^2 = 16$ in the plane $y = 0$.
- Blue: the hyperbola $z^2/16 - y^2 = 1$ in the plane $x = 0$ (opens along $z$).
- Teal: the hyperbola $x^2/4 - y^2 = 1$ in the plane $z = 0$ (opens along $x$).
