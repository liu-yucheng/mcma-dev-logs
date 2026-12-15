# Plan

1. Identify the surface. The equation has no $y$ term and the quadratic form has
   eigenvalues $1, 1, 0$. The zero eigenvector is the $y$-direction.
2. Compute the three trace families. Planes $y = k$ give circles of radius $1$.
   Planes $x = k$ and $z = k$ give pairs of lines parallel to the $y$-axis when
   $|k| < 1$, one line when $|k| = 1$, and no trace when $|k| > 1$.
3. Verify the parametrization $r(\theta, y) = (\cos\theta, y, \sin\theta)$ and its
   normal vector. The normal is horizontal and has no $y$ component.
4. Draw one 2x2 explanatory composite. Panel (a) shows a finite portion of the
   cylinder with the interior slice at $y = 0$. Panel (b) shows the circle in
   the $xz$-plane with radius and intercept labels. Panel (c) shows the parallel
   circles at $y = -1, 0, 1$. Panel (d) shows four rulings parallel to the
   $y$-axis.
5. Build a standalone page with inlined KaTeX and the embedded Base64 figure.
   The embedded PNG must byte-match `attempt/part1_figure1.png`.
6. Render the page and inspect the equations, all four panels, and the caption.
