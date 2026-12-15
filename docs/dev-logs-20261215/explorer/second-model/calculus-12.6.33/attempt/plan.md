# Plan

## Sub-problems

1. Reduce $4x^2 + y^2 + 4z^2 - 4y - 24z + 36 = 0$ to a standard quadric form by
   completing the square in $y$ and in $z$ (there is no linear $x$ term).
   - Quantity to find: the equivalent standard-form equation.
2. Classify the reduced surface.
   - Quantity to find: the quadric type, its center, and its semiaxes with directions.
3. Sketch the surface.
   - Quantity to find: a textbook-style 3D sketch showing the center, the offset
     from the origin, and the semiaxis proportions.

## Key quantities (expected, to be verified by scripts)

- Completed-square form: $4x^2 + (y-2)^2 + 4(z-3)^2 = 4$.
- Standard form: $x^2 + \dfrac{(y-2)^2}{4} + (z-3)^2 = 1$.
- Classification: ellipsoid, center $(0, 2, 3)$, semiaxes $a = 1$ along $x$,
  $b = 2$ along $y$, $c = 1$ along $z$.
- Extents: $-1 \le x \le 1$, $0 \le y \le 4$, $2 \le z \le 4$; the surface touches
  the plane $y = 0$ at the single point $(0, 0, 3)$.
- Traces through the center: plane $z = 3$ gives an ellipse with semiaxes
  $1, 2$; plane $y = 2$ gives a circle of radius $1$; plane $x = 0$ gives an
  ellipse with semiaxes $2, 1$.

## Figure list

| File | Family | One question it answers |
| --- | --- | --- |
| attempt/part1_figure1.png | Plain quadric sketch: one 3D panel, filled translucent blue-violet surface with fine dark mesh, black axes through the origin | What does the reduced surface look like in space: where is its center, which direction is it elongated, and how do the semiaxes compare? |

The statement wording is "reduce, classify, and sketch" with no trace focus, so
the figure family is the filled surface sketch, not the trace wireframe.

## Verification scripts

- attempt/part1_step1.py: SymPy identity check of both reduced forms against
  the original left side; NumPy sampling of the parametrized surface into the
  original equation.
- attempt/part1_step2.py: SymPy exact semiaxis extents, central traces,
  tangency with $y = 0$, and endpoint checks; NumPy sampled extents and trace
  bounds as the independent numerical check.
