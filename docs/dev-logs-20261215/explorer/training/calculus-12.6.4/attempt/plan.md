# Solution plan

## Classification

The task asks for the description and sketch of one quadric surface. The equation
does not contain `z`, so the surface is a cylinder parallel to the `z`-axis.
Dividing by 4 gives an ellipse with semiaxes 1 along `x` and 2 along `y`.

## Sub-problems

1. Identify the free variable and the repeated traces at fixed `z`.
2. Reduce `4x^2 + y^2 = 4` to the standard ellipse form `x^2/1^2 + y^2/2^2 = 1`.
3. State the axis and the opening direction of the cylinder.
4. Sketch one finite portion of the cylinder and state that it extends in both
   directions along the `z`-axis.

## Figures

- `attempt/part1_figure1.png`: one 2x2 explanatory composite. Panel (a) shows a
  finite portion of the elliptic cylinder with the interior slice at `z = 0`.
  Panel (b) shows the ellipse `x^2 + y^2/4 = 1` in the `xy`-plane with semiaxes
  `a = 1` and `b = 2`. Panel (c) shows the parallel elliptic sections at
  `z = -1, 0, 1`. Panel (d) shows four rulings parallel to the `z`-axis.

## Verification

- `attempt/part1_step1.py`: exact standard form, free variable, eigenvalues, and
  the parametrization `(cos u, 2 sin u, v)`.
- `attempt/part1_step2.py`: numerical residuals, invariance along `z`, and
  intercept checks at selected trace lines.
- `attempt/part1_figure1.py`: plots and saves the 2x2 composite figure.
- `attempt/build_html.py`: embeds KaTeX, the CSS, and the Base64 figure into one
  standalone HTML file. The embedded PNG must byte-match
  `attempt/part1_figure1.png`.
