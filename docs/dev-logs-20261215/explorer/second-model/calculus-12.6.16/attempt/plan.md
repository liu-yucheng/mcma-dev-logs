# Plan

## Task classification

Trace-based surface identification ("use traces to sketch and identify").
One surface equation, no sub-parts. Quadric in $x$, $y$, $z$ with quadratic
terms in $x$ and $y$ only and a linear term in $z$: candidate family is the
paraboloids.

## Sub-problems and quantities

1. Rewrite the equation with $z$ isolated and note the sign restriction
   $z \le 0$ (quantity: the resolved form $z = -4x^2 - 9y^2$).
2. Horizontal traces $z = k$: identify the conic for $k < 0$, the
   degenerate level $k = 0$, and the empty levels $k > 0$; derive the
   semiaxes $\sqrt{-k}/2$ and $\sqrt{-k}/3$ (quantity: trace classification
   and semiaxis formulas).
3. Vertical traces $y = 0$ and $x = 0$: identify the two parabolas
   $z = -4x^2$ and $z = -9y^2$ (quantity: trace equations).
4. Reduce to standard form and identify the surface, its vertex, its axis,
   and its opening direction (quantity: the identification result).

## Figure list

| Figure | One question it answers |
| --- | --- |
| part1_figure1.png (single 3D panel, trace-wireframe family) | Which traces does the surface have, and how do the two coordinate-plane parabolas and one horizontal ellipse reveal a downward-opening elliptic paraboloid? |

The statement's trigger is "use traces to sketch and identify", so the
figure family is the trace-based wireframe: pale gray mesh, three
highlighted trace curves (red horizontal ellipse $z=-1$, blue parabola
$y=0$, teal parabola $x=0$), signed axes through the origin, textbook
camera. One panel total; no second panel exists because no other question
needs a figure.

## Verification plan

- part1_step1.py (SymPy, exact): trace equations at symbolic level $k$;
  semiaxis intercepts; degenerate level $k=0$; empty levels $k>0$;
  coordinate-plane parabolas; standard-form identity; quadratic-form rank
  classification.
- part1_step2.py (NumPy/SciPy, numerical): residuals of sampled points on
  the surface and on each drawn trace; measured semiaxes versus
  $\sqrt{-k}/2$, $\sqrt{-k}/3$; semiaxis growth law; intersection points of
  the traces; support check $z \le 0$.
