# Plan — 12.6.36

## Task classification

Single-part quadric-surface problem.
Jobs: complete the square, reduce to a standard form, classify, sketch.
Figure family: "plain surface sketch or classification", extended by the
sanctioned 2x2 explanatory composite for quadric classification problems.

## Sub-problems and quantities

1. Reduction: complete the square in $x$, $y$, $z$.
   Quantity: the shifted equation $(x-1)^2-(y-1)^2+(z+2)^2=2$.
   Check: `part1_step1.py`.
2. Classification: read the signs and the semiaxes.
   Quantities: hyperboloid of one sheet, center $(1,1,-2)$, axis parallel to
   the $y$-axis through the center, semiaxes $\sqrt{2}$.
   Check: `part1_step2.py` (gradient center, inertia, waist radius two ways).
3. Traces and geometry: circle traces $y=k$ with radius $\sqrt{2+(k-1)^2}$;
   axial hyperbola $(x-1)^2-(y-1)^2=2$ in the plane $z=-2$ with vertices
   $(1\pm\sqrt2,1,-2)$ and asymptotes $x-1=\pm(y-1)$; congruent axial
   hyperbola in $x=1$; degenerate line sections in $x=1\pm\sqrt2$ and
   $z=-2\pm\sqrt2$.
   Check: `part1_step3.py`.
4. Rulings: two line families parametrized by $(\theta,t)$.
   Check: `part1_step4.py` (symbolic identity, numeric residual, parameter
   recovery on random surface points).

## Figure list

- `part1_figure1.png` — one 2x2 composite PNG, panels (a) to (d).
  (a) What does the surface look like as a filled textbook sketch?
  (b) Which generating hyperbola with which asymptotes produces the surface
      in the axial plane $z=-2$?
  (c) How do the circular cross-sections $y=-1$, $y=1$, $y=3$ grow around the
      waist circle?
  (d) How do the two ruling families of straight lines lie on the surface?

## Build

- `plot_style.py` — reference module copied verbatim from the prompt.
- `part1_figure1.py` — composite figure; writes the PNG and the Base64 text.
- `build_html.py` — inlines the cached KaTeX files, embeds the figure, writes
  `../attempt.html`, and self-checks the standalone rules.
