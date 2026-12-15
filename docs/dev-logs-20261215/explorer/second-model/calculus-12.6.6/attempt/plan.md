# Plan

## Classification

Section 12.6 treats cylinders and quadric surfaces.
The wording is "describe and sketch" without a trace focus.
Figure family: plain surface sketch, so one 3D panel with a filled translucent blue-violet surface and a fine dark mesh.
The equation misses the coordinate $x$, so the surface is a translational surface (a cylinder).
Per the cylinder rule, the generating cross-section is drawn as a contrasting wireframe slice at the missing coordinate $x = 0$, the symmetric mid-plane of the patch, with a few spokes (rulings parallel to the $x$-axis).

## Sub-problems

1. Describe the surface $y = z^{2}$.
   Quantity to find: the type of surface, the generating curve, the ruling direction, the vertex, the opening direction, and the traces.

## Figure list

- `part1_figure1.png` (3D, one panel).
  Question answered: "What does the surface $y = z^{2}$ look like, and how do the generating parabola and its rulings generate it?"
  Geometry: filled translucent patch $x \in [-2, 2]$, $z \in [-1.7, 1.7]$, $y = z^{2}$; red generating parabola at $x = 0$; four teal rulings parallel to the $x$-axis; signed black axes through the origin.

## Verification plan

- `part1_step1.py` (SymPy, symbolic): residual $y - z^{2}$ is independent of $x$; the parametrization $(s, t^{2}, t)$ satisfies the equation identically; the tangent along $s$ is $(1, 0, 0)$; the traces in the planes $z = c$, $x = k$, and $y = c$; the minimum of $y = z^{2}$ sits at $z = 0$; the Gaussian curvature vanishes identically and the mean curvature does not.
- `part1_step2.py` (NumPy and SciPy, numerical): random surface points satisfy the equation to machine precision; the residual is unchanged under translations parallel to the $x$-axis; points moved along $(1, 0, 0)$ stay on the surface; a constrained numerical minimum of $y$ over the surface sits at the origin; the plane $y = -1$ misses the surface; fixed-$x$ cross-sections reproduce $y = z^{2}$.

## Build plan

- `part1_figure1.py` writes `part1_figure1.png` and `part1_figure1.b64.txt`.
- `build_html.py` inlines the cached KaTeX CSS with embedded woff2 fonts, `katex.min.js`, and `auto-render.min.js`, embeds the figure as a Base64 data URI, and writes `attempt.html` at the directory root.
- Render `attempt.html` with headless Edge, inspect the screenshot, and iterate.
