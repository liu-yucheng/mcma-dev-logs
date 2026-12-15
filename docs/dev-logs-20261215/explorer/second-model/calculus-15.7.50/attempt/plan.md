# Plan

## Task class

Triple integral over a first-octant solid cut from a cylinder by three planes.
Figure family: "Triple-integral solid" (mass / center of mass / moment of
inertia). Two panels: left 2D projection in orange with equal aspect, right 3D
solid with translucent tan planar faces, blue-violet cylinder wall, and labeled
bounds.

## Region

The cylinder $y^2+z^2=9$ has its axis on the $x$-axis. In the first octant its
wall caps $z$ by $0 \le z \le \sqrt{9-y^2}$ with $0 \le y \le 3$. The planes
$x=0$ and $y=3x$ bound $x$ between them: $0 \le x \le y/3$. The plane $z=0$ is
the floor.

$$E=\{(x,y,z) \mid 0 \le y \le 3,\ 0 \le z \le \sqrt{9-y^2},\ 0 \le x \le y/3\}$$

Projection on the $yz$-plane: the quarter disk
$D=\{(y,z) \mid y^2+z^2 \le 9,\ y \ge 0,\ z \ge 0\}$.

Vertices of the solid: $(0,0,0)$, $(0,0,3)$, $(0,3,0)$, $(1,3,0)$.

## Sub-problems and quantities

| Part | Quantity | Expected exact value |
| --- | --- | --- |
| (a) | $m=\iiint_E (x^2+y^2)\,dV$ | $56/5 = 11.200$ |
| (b) | $(\bar x,\bar y,\bar z)=(M_{yz},M_{xz},M_{xy})/m$ | $(855\pi/7168,\ 315\pi/448,\ 15/16) \approx (0.375,\ 2.209,\ 0.938)$ |
| (c) | $I_z=\iiint_E (x^2+y^2)\,\rho\,dV$ | $10464/175 \approx 59.794$ |

Hand derivations to verify:

- Inner $x$-integral of $\rho$: $\int_0^{y/3}(x^2+y^2)\,dx = 28y^3/81$.
- $\int_0^3 y^3\sqrt{9-y^2}\,dy = 162/5$ (via $y=3\sin t$, then $u=\cos t$).
- $\int_0^3 y^4\sqrt{9-y^2}\,dy = 729\pi/32$;
  $\int_0^{\pi/2}\sin^4 t\cos^2 t\,dt = \pi/32$.
- $\int_0^3 y^5\sqrt{9-y^2}\,dy = 5832/35$;
  $\int_0^{\pi/2}\sin^5 t\cos^2 t\,dt = 8/105$.
- $M_{yz}=\iiint x\rho\,dV = 171\pi/128$; $M_{xz}=\iiint y\rho\,dV = 63\pi/8$;
  $M_{xy}=\iiint z\rho\,dV = 21/2$.

## Figure list

1. `part1_figure1.png` (two panels, one question: *what does the solid $E$
   look like, and what is its projection onto the $yz$-plane?*)
   - Left 2D panel: quarter disk $D$ in orange fill, boundary label
     $y^2+z^2=9$, axes $y$ (horizontal) and $z$ (vertical), equal aspect.
   - Right 3D panel: tan translucent faces $x=0$ (quarter disk), $y=3x$
     (slanted wall), $z=0$ (floor triangle); blue-violet cylinder wall
     $y^2+z^2=9$; orange projected outline on $x=0$ with dashed amber rays
     parallel to $x$; decisive vertices $(1,3,0)$ and $(0,0,3)$ marked.
     Camera: elev about 22, azim about 30; equal box aspect; positive
     half-axes only (first octant).

## Verification scripts

- `part1_step1.py`: mass — SymPy exact $56/5$, SciPy `tplquad`, and a seeded
  Monte Carlo volume-density estimate.
- `part1_step2.py`: boundary checks — corners, face equations, residuals of
  the intersection curves, projection containment.
- `part2_step1.py`: moments and center of mass — SymPy exact, `tplquad`,
  Monte Carlo, plus $\bar x m = M_{yz}$ consistency.
- `part3_step1.py`: $I_z$ — SymPy exact $10464/175$, `tplquad`, Monte Carlo.
