# Plan

## Classification

Single-variable statement in three unknowns: a Section 12.6 quadric-surface exercise.
The wording "Use traces to sketch and identify" triggers the trace-based surface
identification figure family: one 3D panel with a pale wireframe and two or three
colored trace curves. No filled surface, no 2D projection panel.

## Sub-problems

1. **Standard form and identification.**
   Divide $36x^2 + y^2 + 36z^2 = 36$ by $36$ and compare with
   $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$.
   Quantity to find: the standard form, the semiaxes $a$, $b$, $c$, the center,
   the axis of symmetry, and the revolution structure.
2. **Traces.**
   Set one coordinate equal to a constant in $\{0, k\}$, derive each trace
   equation, restrict the parameter range, and identify the conic.
   Quantity to find: the trace equations
   ($z = 0$, $x = 0$, $y = 0$, $y = k$, $x = k$, $z = k$), their conic types,
   and the circle radius $r(y) = \sqrt{1 - y^2/36}$.
3. **Sketch.**
   Combine the traces into one 3D sketch and state the identification.
   Quantity to find: the final figure and the boxed identification.

## Figure list

- `attempt/part1_figure1.png` — one 3D panel, pale wireframe of
  $x^2 + \frac{y^2}{36} + z^2 = 1$ with three highlighted traces:
  red profile ellipse in the plane $x = 0$, blue equatorial circle in the
  plane $y = 0$, teal parallel circle in the plane $y = 3$.
  Question answered: what does the surface look like, and how do the
  representative traces (one profile ellipse and two shrinking parallel
  circles) expose the ellipsoid and its axis?

## Verification plan

- `attempt/part1_step1.py` — SymPy exact checks: standard-form equivalence,
  semiaxis endpoint substitution, trace equation derivation, circle radius
  formula, degenerate trace at $|k| = 6$ and $|k| = 1$.
- `attempt/part1_step2.py` — NumPy numerical checks: residual of a dense
  parametric surface sample, off-surface negative control, residual of each
  highlighted trace curve, root-found circle radius against the closed form,
  equal-extent circle test and unequal-extent ellipse test.
- `attempt/part1_figure1.py` — figure-time residual assertions for the
  wireframe grid and the three trace curves.

## HTML plan

- One column, serif body, KaTeX inlined from the shared cache
  (`katex-inline.css`, `katex.min.js`, `auto-render.min.js`),
  `renderMathInElement` with `$$`/`$` and `throwOnError: false`.
- Segment-join assembly (no post-insertion `str.replace`).
- Planned display equations: about 12 (statement, standard form, canonical
  form, semiaxes, five trace families, boxed trace summary, boxed final
  identification). Planned inline equations: throughout the prose.
- Planned figures: 1, displayed about 370 px wide, centered.
