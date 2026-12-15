# Plan

## Task type

Quadric classification (Stewart 12.6). One part. Statement asks: reduce to a
standard form, classify the surface, sketch it. No "use traces" wording, so the
primary rendering is the filled blue-violet surface family; the geometry (a
cone with rulings and degenerating circular traces) invites the 2x2
explanatory composite sanctioned for quadric classification problems.

## Sub-problems

1. Complete the square in $x$, $y$, $z$ and reduce the equation to a standard form.
   Quantity: the standard form. Expected: constants cancel and the equation
   becomes $(x-2)^2 - (y+1)^2 + (z-1)^2 = 0$.
2. Classify the surface: compare with the standard cone
   $\frac{(y+1)^2}{1} = \frac{(x-2)^2}{1} + \frac{(z-1)^2}{1}$.
   Quantity: name of surface, vertex, axis, nappes, semi-vertical angle.
   Expected: cone with vertex $(2,-1,1)$, axis the line through the vertex
   parallel to the $y$-axis, two nappes opening in the $\pm y$ directions,
   half-angle $45^\circ$.
3. Traces that justify the sketch.
   - Plane $y=k$: $(x-2)^2+(z-1)^2=(k+1)^2$, circles centered $(2,k,1)$ with
     radius $|k+1|$; degenerate point at $k=-1$ (the vertex).
   - Plane $x=2$: two lines $z-1=\pm(y+1)$ through the vertex.
   - Plane $z=1$: two lines $x-2=\pm(y+1)$ through the vertex.
4. Sketch: one composite figure, four panels, each answering one question.

## Verification plan (two independent checks per final result)

- `part1_step1.py` (SymPy, exact): expand the standard form and compare with
  the original polynomial; substitute shifted variables; solve the original
  equation for $y$ and match the two nappes.
- `part1_step2.py` (NumPy, numerical): sample points on the parametrized
  surface (both nappes) and confirm the original equation holds to machine
  precision; confirm off-surface control points fail; confirm the measured
  radius of each horizontal cross-section equals $|k+1|$.
- `part1_step3.py` (NumPy, numerical): confirm the trace circles, the line
  traces in $x=2$ and $z=1$, and sample rulings lie on the surface; confirm
  each ruling makes $45^\circ$ with the axis.

## Figure list

One figure: `part1_figure1.png`, a 2x2 explanatory composite about the single
surface $(y+1)^2=(x-2)^2+(z-1)^2$.

- Panel (a): What does the whole surface look like?
  Filled translucent blue-violet double cone with fine dark mesh, vertex
  marked $V(2,-1,1)$, dashed symmetry axis, signed axes through the origin.
- Panel (b): What is the generating cross-section in the plane $x=2$?
  2D panel with equal aspect: two lines $z-1=\pm(y+1)$ crossing at $V$.
- Panel (c): How do horizontal traces behave?
  Pale wireframe of the cone plus red horizontal trace circles
  $y=-2,0$ (radius 1), $y=1$ (radius 2), $y=2$ (radius 3), all centered on the
  symmetry axis and degenerating at the vertex.
- Panel (d): What are the rulings of the cone?
  Pale wireframe plus teal rulings from the vertex to the rim circles
  $y=2$ and $y=-4$ (radius 3); the two in-plane rulings (planes $x=2$, $z=1$)
  drawn thicker to match panel (b).

## HTML build

`build_html.py` reads the cached KaTeX assets (CSS with embedded fonts, main
script, auto-render script), the figure base64 file, and assembles
`attempt.html` with a single-pass placeholder substitution. Render with
headless Edge and inspect the screenshot.
