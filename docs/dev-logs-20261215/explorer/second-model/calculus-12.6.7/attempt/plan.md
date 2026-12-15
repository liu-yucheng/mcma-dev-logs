# Plan

## Task classification

Single-part quadric-surface problem of the "describe and sketch" type.
The equation $xy = 1$ omits $z$, so the surface is a cylinder with generators
parallel to the $z$-axis; the generating curve is the hyperbola $xy = 1$ in the
plane $z = 0$. In rotated coordinates it has the standard form
$u^2 - v^2 = 2$, so the surface is a hyperbolic cylinder.

## Sub-problems and quantities

1. Cylinder structure: show that $z$ is absent, so every generator
   $\{(t_0, 1/t_0, z) : z \in \mathbb{R}\}$ lies in the surface.
2. Generating curve: identify the trace in $z = 0$ as the rectangular
   hyperbola $y = 1/x$; find its branches, vertices $(\pm 1, \pm 1)$
   (minimum of $x^2 + x^{-2}$), and asymptotes $x = 0$, $y = 0$.
3. Standard form: rotate by $45^{\circ}$, $u = (x+y)/\sqrt{2}$,
   $v = (x-y)/\sqrt{2}$; derive $u^2 - v^2 = 2$ (hyperbolic cylinder).
4. Traces: horizontal planes $z = k$ give the same hyperbola for every $k$;
   vertical planes $x = c \neq 0$ give generator lines $y = 1/c$;
   planes $x = 0$ and $y = 0$ give no trace (asymptote planes).
5. Sketch: two congruent walls parallel to the $z$-axis over the two
   hyperbola branches.

## Figure list

One composite PNG `part1_figure1.png` (2x2 explanatory composite, 4 panels).
Each panel answers exactly one question:

- (a) filled translucent surface with the generating slice at $z = 0$:
  "What does the full surface look like in 3D?"
- (b) 2D generating cross-section at $z = 0$ with asymptotes and vertices:
  "What curve generates the surface?"
- (c) pale wireframe plus horizontal traces at $z = -1.2, 0, 1.2$:
  "What does a horizontal plane cut from the surface?"
- (d) pale wireframe plus generators parallel to the $z$-axis and the two
  vertex feet $(\pm 1, \pm 1, 0)$: "How is the surface swept?"

## Verification plan

- `part1_step1.py` (SymPy): $z$-invariance, rotated standard form
  $u^2 - v^2 = 2$, vertex minimization, section lines, empty asymptote
  planes, limits for the asymptotes, central symmetry.
- `part1_step2.py` (NumPy/SciPy): 20 000 sampled surface points satisfy
  $|xy - 1| < 10^{-12}$, rotated residual check, section identity under
  translation, generator segments, numerical vertex $x^* = 1$ and minimum
  distance $\sqrt{2}$, asymptote behavior.
- Every highlighted curve in the figure is checked to lie on $xy = 1$
  inside the plotting script before the PNG is saved.

## Build

`build_html.py` inlines KaTeX (CSS with embedded fonts, `katex.min.js`,
`auto-render.min.js`) and the Base64 figure, writes `attempt.html`, and
gates on the standalone rules plus byte identity of the embedded image.
