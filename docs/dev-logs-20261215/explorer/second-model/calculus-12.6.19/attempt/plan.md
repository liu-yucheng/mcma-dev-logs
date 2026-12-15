# Plan

## Classification

Single-part trace-identification problem (Stewart ET 12.6 #19).
Figure job: "use traces to sketch and identify" -> trace-based surface identification.

## Sub-problems

1. Horizontal traces $y = k$: identify the conic $z^2 - x^2 = k$ for $k > 0$, $k = 0$, $k < 0$.
2. Traces in $x = k$: identify the parabola $y = z^2 - k^2$ and its opening direction.
3. Traces in $z = k$: identify the parabola $y = k^2 - x^2$ and its opening direction.
4. Identification: classify the quadric from the trace pattern (expected: hyperbolic paraboloid,
   saddle point at the origin, symmetry axis the $y$-axis).

## Verification scripts

- `part1_step1.py` (SymPy, exact): trace equations, factorization $z^2 - x^2 = (z - x)(z + x)$,
  conic classification through exact eigenvalues and canonical forms, quadric signature
  classification, substitution proof that every drawn trace lies on the surface.
- `part1_step2.py` (NumPy/SciPy, numerical): numerical eigendecomposition of the quadratic
  forms, hyperbola asymptote-ratio check, parabola vertex minimization with SciPy, saddle-point
  sign check, and residual check of every highlighted trace curve.

## Figure list

One composite figure `part1_figure1.png`, four panels (2x2 explanatory composite, the deep-dive
form sanctioned for quadric classification):

- (a) 3D pale wireframe of $y = z^2 - x^2$ with the three representative traces
  (teal $y = 0$: $z = \pm x$; red $x = 0$: $y = z^2$; blue $z = 0$: $y = -x^2$).
  Question answered: what does the surface look like, and what are its three principal traces?
- (b) 2D horizontal trace family $z^2 - x^2 = k$, $k \in \{-2, -1, 0, 1, 2\}$, in the $xz$-plane,
  equal aspect. Question answered: how does the horizontal trace switch its opening at $k = 0$?
- (c) 3D pale wireframe with the horizontal hyperbola traces at $y = \pm 1, \pm 2$ in teal.
  Question answered: how does the hyperbola family stack in space to build the saddle?
- (d) 3D view of the two signed vertical sections with their translucent planes:
  red $y = z^2$ in $x = 0$ (opens toward $+y$), blue $y = -x^2$ in $z = 0$ (opens toward $-y$).
  Question answered: which directions rise and which fall?

Total panels: 4 (within the one-to-four limit). One figure answers the whole problem;
no panel repeats another panel's question.

## Build

`build_html.py` inlines the cached KaTeX CSS/JS (fonts embedded), embeds the figure as Base64,
and writes `attempt.html` at the directory root. Then render with headless Edge and inspect.
