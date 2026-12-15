# Plan

## Task classification

Triple-integral setup problem (Stewart 15.7 #47): set up, without evaluating,
integral expressions for the mass, the center of mass, and the moment of
inertia about the $z$-axis of a solid with a given density.

## Sub-problems and quantities

1. Geometry: describe the solid $E$ enclosed by the parabolic cylinder
   $y = x^2$ and the planes $z = 0$ and $y + z = 1$.
   Quantity: the set description
   $E = \{(x,y,z) \mid -1 \le x \le 1,\ x^2 \le y \le 1,\ 0 \le z \le 1-y\}$,
   its projection $D$ on the $xy$-plane, its decisive vertices, and its
   boundary intersection curves.
2. Part (a): mass $m = \iiint_E \rho\,dV$ as one iterated integral in the
   order $dz\,dy\,dx$.
3. Part (b): center of mass $(\bar x, \bar y, \bar z)$; the moment integrals
   $M_{yz}, M_{xz}, M_{xy}$; the symmetry argument that gives $\bar x = 0$.
4. Part (c): moment of inertia about the $z$-axis
   $I_z = \iiint_E (x^2+y^2)\rho\,dV$.

## Key facts to verify by computation

- Cylinder $\cap$ $z=0$: parabola $y=x^2$, $z=0$ with $-1\le x\le 1$ (since
  $y\le 1$).
- Cylinder $\cap$ $y+z=1$: parabola $y=x^2$, $z=1-x^2$.
- Plane $\cap$ plane: segment $y=1$, $z=0$, $-1\le x\le 1$.
- Decisive vertices: $(-1,1,0)$, $(1,1,0)$, $(0,0,0)$, $(0,0,1)$; each must
  satisfy the claimed surface equations.
- On $D$, $1-y\ge 0$, so the inner $z$-interval is valid.
- Symmetry: $E$ and $\rho$ are even in $x$, so $M_{yz}=0$ and $\bar x=0$.

## Figure list (each figure answers one question)

1. `part1_figure1.png` (two panels): left, the projection $D$ in orange on the
   $xy$-plane; right, the solid with translucent tan planar faces, the
   blue-violet cylinder wall, labeled bounds, dashed projection rays along $z$,
   and marked vertices.
   Question answered: where is the solid, and what are the bounds for
   $x$, $y$, and $z$?
2. `part1_figure2.png` (one 3D panel): the three cutting surfaces drawn
   extended past the solid, each labeled with its equation, with the three
   intersection curves highlighted.
   Question answered: which surfaces enclose the solid, and where do they
   intersect?

## Verification scripts (as built)

- `part1_step1.py`: exact (SymPy) intersection, vertex, and bound checks plus
  a numeric sample check of the set description of $E$ (symbolic + numeric).
- `part1_step2.py`: mass $m$ by three independent numeric paths (tplquad full
  domain, 2 x tplquad half domain, SymPy exact inner integral + 1D quad);
  integrand nonnegativity sample check (numeric verification of (a)).
- `part2_step1.py`: centroid — symbolic evenness/oddness argument for
  $\bar x = 0$, symbolic $z$-integration identities, and the first moments
  $M_{xz}, M_{xy}$ by the same three numeric paths (symbolic + numeric
  verification of (b)).
- `part3_step1.py`: moment of inertia — symbolic distance-to-$z$-axis check
  and $I_z$ by the same three numeric paths (symbolic + numeric verification
  of (c)).
