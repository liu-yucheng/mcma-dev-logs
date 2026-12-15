# Plan

## Sub-problems

1. Reduce to a standard form. Complete the square in $y$ (coefficient $4$) and in $z$; keep the linear $x$ term on one side. Quantity: the standard-form equation.
2. Classify. Read the structure (linear in $x$, equal-sign quadratic part in $y$ and $z$). Quantity: the quadric type, the vertex, the axis line, the opening direction, and the semiaxes of the horizontal sections.
3. Traces. Set one coordinate constant at a time: planes $x = k$, $y = c$, $z = c$. Quantity: the trace equation, the conic type, and the parameter range of each family.
4. Sketch. Quantity: one composite figure that supports the classification and delivers the sketch.

## Verification scripts

- `part1_step1.py` (SymPy, exact): expand the completed-square form back to the original left-hand side; verify the scaled standard form with explicit semiaxes; read the eigenvalues of the quadratic form; solve the first-order conditions for the vertex; evaluate the original equation at the vertex.
- `part1_step2.py` (NumPy, numerical): sample the parametrization $x = t^2$, $y = 2 + (t/2)\cos\theta$, $z = 2 + t\sin\theta$ and check the original residual; measure the trace semiaxes at $x = 1, 4, 9$ on a dense grid; confirm that no surface point has $x < 0$; confirm that the plane $x = 0$ meets the surface only at the vertex.
- `part1_step3.py` (SymPy, exact): derive the three trace families; verify the semiaxis ratio $\sqrt{k} / (\sqrt{k}/2) = 2$; verify that both vertical families are parabolas that open toward $+x$; check exact representative points on each trace.

## Figure list

- `part1_figure1.png` — one composite figure, four panels, one PNG.
  - (a) Filled blue-violet surface, axes through the origin, vertex marked. Question answered: what does the surface look like as a sketch?
  - (b) 2D horizontal trace family in the $yz$-view with equal aspect, semiaxes marked on the outer ellipse. Question answered: how large is the horizontal cross-section at level $x = k$, and what is the axis ratio?
  - (c) 3D pale wireframe with the elliptical traces at $x = 1, 4, 9$ highlighted. Question answered: how do the parallel elliptical slices stack along the axis?
  - (d) 3D pale wireframe with the two vertical sections $z = 2$ and $y = 2$ and the axis ray. Question answered: which direction does the paraboloid open?

## Camera and style

- One shared textbook camera for the three 3D panels: `elev = 24`, `azim = 32`.
- Equal box aspect through `fit_3d` with the module default `zoom = 1.38`; isotropic limits with margin $0.10$.
- Palette, helpers, and save/trim discipline from `plot_style.py`, copied verbatim.
