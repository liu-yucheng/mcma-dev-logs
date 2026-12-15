# Plan

## Sub-problems and quantities

1. **Geometry.** Identify the solid $E$: show the four planes enclose a bounded
   tetrahedron, find its four vertices, and write $E$ as a system of
   inequalities. Quantity: the vertex list and the inequality description.
2. **Six iterated integrals.** For each of the six orders of integration,
   project $E$ onto the coordinate plane of the two outer variables and read
   the inner limits from the bottom/top (or back/front) boundary surfaces.
   Quantity: six iterated integrals for a general $f$.
3. **Verification.** Check all six orders agree, symbolically and numerically:
   with $f=1$ (volume $2/3$) and with $f=xyz$ (exact rational value), plus
   SciPy quadrature and a Monte Carlo sample.

## Figure list

| Figure | Panels | One question it answers |
| --- | --- | --- |
| `part1_figure1.png` | 4: 3D solid on top, projections $D_1, D_2, D_3$ below | What does the tetrahedron $E$ look like, and what are its three coordinate-plane projections $D_1$ (on $z=0$), $D_2$ (on $y=0$), $D_3$ (on $x=0$) that generate the six orders? |

Family: "Six iterated integrals" — one 3D solid on top, one row of three 2D
projections below, per the figure-family table. The 3D panel shows the
$xy$-projection outline in orange on the ground plane with dashed rays
parallel to $z$.

## Working steps

1. `part1_step1.py` — vertices by triple intersection (SymPy), face membership,
   boundedness by interval bounds and by linear programming (SciPy).
2. `part1_step2.py` — the six orders; symbolic volume for each order ($2/3$),
   symbolic $\iiint xyz\,dV$ for each order (one rational value), determinant
   volume formula cross-check.
3. `part1_step3.py` — independent numerical checks: SciPy `tplquad` for two
   integrands, Monte Carlo over the bounding box, and random-point membership
   test of the inner bounds of every order.
4. `part1_figure1.py` — the composite figure, built with `plot_style.py`.
5. `build_html.py` — standalone `attempt.html` with inlined KaTeX from the
   shared cache and the Base64 figure.
