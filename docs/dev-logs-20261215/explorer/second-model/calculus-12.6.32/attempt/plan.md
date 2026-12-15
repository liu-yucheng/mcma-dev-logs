# Plan for 12.6 Exercise 32

## Task

Reduce $y^2 = x^2 + 4z^2 + 4$ to a standard form, classify the surface, sketch it.

## Sub-problems and quantities

1. Reduce to a standard form. Quantity: an equation of the form
   $\frac{y^2}{a^2} - \frac{x^2}{b^2} - \frac{z^2}{c^2} = 1$ with exact semiaxes.
   Expected classification: hyperboloid of two sheets, transverse axis the $y$-axis.
2. Justify the shape with traces. Quantities: the section curve in each family of
   planes $y = k$, $x = k$, $z = k$, with parameter restrictions.
3. Describe the sketch. Quantities: vertices $(0, \pm 2, 0)$, asymptotic cone
   $y^2 = x^2 + 4z^2$, ellipse growth $\sqrt{k^2 - 4}$.

## Verification steps

- `part1_step1.py`: SymPy exact check of the reduction, the vertices, and the
  bound $|y| \ge 2$.
- `part1_step2.py`: SymPy exact check of every trace equation and sample points.
- `part1_step3.py`: NumPy sampling of the parametrization
  $x = 2\sinh u \cos\theta$, $z = \sinh u \sin\theta$, $y = \pm 2\cosh u$,
  residual check against the original equation, and a negative check for $|y| < 2$.

## Figure list

| Figure | File | One question it answers |
| --- | --- | --- |
| 1 (2x2 composite) | `part1_figure1.png` | What does the surface look like, and what do its sections show? |

Panels of Figure 1, each one question:

- (a) What does the filled surface look like? Both sheets, vertices marked.
- (b) What is the generating section $x = 0$, and where does the surface start?
- (c) What are the horizontal sections? Elliptical traces at $y = \pm 3$, $\pm 4$.
- (d) What are the central vertical sections $z = 0$ and $x = 0$? Hyperbolas
  opening along $\pm y$.

## HTML build

`build_html.py` inlines KaTeX from the shared read-only cache, embeds the figure
as Base64, and writes `attempt.html` at the directory root.
