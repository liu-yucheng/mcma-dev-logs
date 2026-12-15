# Plan — calculus-15.8.26 (Stewart 15.8, Exercise 26)

## Task

Use cylindrical coordinates.

(a) Find the volume of the solid that the cylinder $r = a\cos\theta$ cuts out
of the sphere of radius $a$ centered at the origin.

(b) Illustrate the solid of part (a) by graphing the sphere and the cylinder
on the same screen.

## Sub-problems and quantities

1. (a) Identify both surfaces in cylindrical coordinates.
   Convert the cylinder to Cartesian form: $x^2+y^2=ax$, that is, the vertical
   cylinder over the disk $(x-a/2)^2+y^2\le(a/2)^2$.
2. (a) Describe the solid $E$ = (solid cylinder) $\cap$ (sphere) as a type-1
   region in cylindrical coordinates over the projection $D$; write the set
   notation and the iterated integral with the Jacobian factor $r$.
3. (a) Evaluate the integral exactly; the boxed result is
   $V=\frac{2a^3}{9}(3\pi-4)$.
4. (b) Parametrize the sphere, the trimmed cylinder wall, and the rim curves
   (Viviani's curve); produce the same-screen CAS illustration plus the
   deep-dive panels; verify all plotted geometry by residuals.

## Figures (one question each)

- Figure 1 (part a; two panels; family "triple-integral solid"):
  left — What is the projection $D$ of the solid on the $xy$-plane?
  right — What does the solid $E$ look like, with its two spherical caps
  (blue-violet), the cylinder wall (teal), the projection along $z$ onto
  $z=0$, and the decisive vertex $(a,0,0)$?
- Figure 2 (part b; 2x2 CAS composite):
  (a) What do the sphere and the cylinder look like graphed on the same
  screen (boxed CAS style, red intersection loops)?
  (b) How does the cylinder carve the two caps out of the sphere
  (decomposition of the boundary)?
  (c) What is the meridian cross-section of the solid by the plane $y=0$?
  (d) Why does the whole trace disk $D$ of the cylinder lie inside the
  equatorial disk of the sphere, so that the $z$-limits are valid on all of
  $D$?

## Verification scripts

- part1_step1.py: SymPy confirms $r=a\cos\theta \Leftrightarrow x^2+y^2=ax$;
  the disk $D$ lies inside $r\le a$ with extreme point $(a,0)$; the height
  $a^2-r^2$ is nonnegative on $D$.
- part1_step2.py: SymPy exact evaluation of the iterated integral; SciPy
  dblquad in polar and in Cartesian coordinates; Monte Carlo count; SciPy
  quad of the closed-form theta integrand.
- part2_step1.py: SymPy reduction of the sphere equation on the wall to
  $z^2=a^2\sin^2 t$; NumPy residuals for the loops, the wall band, and the
  caps; the double point $(a,0,0)$ with perpendicular tangents; the meridian
  section equals the half-disk $0\le x\le a$.
