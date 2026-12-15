# Plan

## Classification

Single-part exercise from the cylinder group of Section 12.6: describe and sketch a surface whose
equation misses one variable. No integration and no CAS command is required.

## Sub-problems and quantities

1. Identify the missing variable and the ruling direction.
   - Quantity: the axis of the missing variable. Here $x$ is missing, so the rulings are parallel
     to the $x$-axis.
2. Find the generating curve.
   - Quantity: the trace in the $yz$-plane ($x = 0$), which is the graph $z = \sin y$: amplitude
     $1$, period $2\pi$, zeros at $y = n\pi$, maximum $1$ at $y = \pi/2 + 2\pi n$, minimum $-1$ at
     $y = 3\pi/2 + 2\pi n$, for every integer $n$.
3. Describe the surface from its traces.
   - Trace in $x = k$: the same sine curve for every $k$.
   - Trace in $y = c$: one horizontal line at height $\sin c$, parallel to the $x$-axis; these are
     exactly the rulings.
   - Trace in $z = c$: for $|c| < 1$ the two families $y = \arcsin c + 2\pi n$ and
     $y = \pi - \arcsin c + 2\pi n$; for $|c| = 1$ one ruling; for $|c| > 1$ empty.
4. Box the final description of the surface as a cylinder.

## Verification scripts

- `part1_step1.py` — cylinder structure: SymPy exact checks that the defining function is
  independent of $x$, that every trace $x = k$ is $z = \sin y$, and that every ruling
  $(t, y_0, \sin y_0)$ has zero residual; NumPy sampling of the same facts, including the
  sensitivity of the residual to displacements along $y$ and $z$.
- `part1_step2.py` — generating-curve features and the remaining trace families: SymPy period
  identity and exact values at the critical points; NumPy grid checks for the amplitude bounds,
  the $y = c$ rulings, and the $z = c$ families (including the empty case $|c| > 1$).

## Figure list

One figure, `part1_figure1.png`: a 2x2 explanatory composite, four panels in one image.

| Panel | Geometry | The one question it answers |
| --- | --- | --- |
| (a) | Filled translucent blue-violet surface with the generating slice at $x = 0$ in red and four spokes along the ruling direction | What does the whole surface look like, and where is its generating cross-section? |
| (b) | 2D generating curve $z = \sin y$ in the $yz$-plane with the extreme points marked | Which plane curve generates the cylinder? |
| (c) | Pale wireframe with the traces in the planes $x = -\frac{3}{2}$, $0$, $\frac{3}{2}$ in blue, red, teal | How do the cross-sections perpendicular to the $x$-axis vary with $k$? |
| (d) | Rulings parallel to the $x$-axis through the generating curve | Which straight lines sweep out the wall, that is, why is the surface a cylinder? |

Camera and patch: elev 24, azim 30 in every 3D panel (a flat sheet may use elev 24 to 30);
identical isotropic limits in (a), (c), (d); equal aspect in (b). The patch is
$-2.4 \le x \le 2.4$ (so the mid-plane of the missing coordinate is $x = 0$) and
$-2\pi \le y \le 2\pi$ (two full periods, centered on the origin so the signed axes through
the origin keep symmetric tails; revised from the initial $0 \le y \le 4\pi$ for that reason).

## Page build

`build_html.py` inlines `katex-inline.css` (fonts already embedded), `katex.min.js`, and
`auto-render.min.js` from the read-only shared cache, embeds the figure PNG as Base64, and writes
the standalone `attempt.html` at the directory root.
