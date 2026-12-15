"""Symbolic verification for the surface y = z^2 (Stewart 12.6, Exercise 6).

The script checks with SymPy that:

1. The residual y - z^2 does not involve x, so the surface is invariant under
   translations parallel to the x-axis (the cylinder property).
2. The parametrization r(s, t) = (s, t^2, t) lies on the surface identically.
3. The tangent of the parametrization along s is (1, 0, 0), so the rulings are
   parallel to the x-axis.
4. The traces are the announced conics and lines: the plane z = c cuts the line
   y = c^2, the plane x = k cuts the parabola y = z^2, and the plane y = c cuts
   z = +/- sqrt(c) for c >= 0.
5. The vertex of the generating parabola is the minimum of y = z^2 at z = 0, and
   y = z^2 is nonnegative, so the surface lies in the half-space y >= 0.
6. The Gaussian curvature vanishes identically while the mean curvature does
   not, which is the signature of a cylinder.
"""

import sympy as sp

x, y, z, s, t, a, c, k = sp.symbols("x y z s t a c k", real=True)

residual = y - z ** 2

# Check 1: no x-dependence, so translations parallel to x preserve the surface.
assert sp.diff(residual, x) == 0, "the residual depends on x"
shifted = residual.subs(x, x + a)
assert sp.simplify(shifted - residual) == 0, "an x-translation changes the residual"

# Check 2: the parametrization r(s, t) = (s, t^2, t) lies on the surface.
r_height = t ** 2
r_depth = t
assert sp.simplify(r_height - r_depth ** 2) == 0, "the parametrization leaves the surface"

# Check 3: ruling direction.
r = sp.Matrix([s, t ** 2, t])
ruling = sp.diff(r, s)
assert ruling == sp.Matrix([1, 0, 0]), "unexpected ruling direction"

# Check 4: traces.
trace_plane_z = sp.simplify(residual.subs(z, c))
assert trace_plane_z == y - c ** 2, "the trace in the plane z = c is not the line y = c^2"

trace_plane_x = sp.simplify(residual.subs(x, k))
assert trace_plane_x == y - z ** 2, "the trace in the plane x = k is not the parabola y = z^2"

trace_plane_y = sp.solve(sp.Eq(c, z ** 2), z)
assert trace_plane_y == [-sp.sqrt(c), sp.sqrt(c)], "unexpected trace in the plane y = c"

# Check 5: the vertex is the minimum of y = z^2 at z = 0 and the surface has y >= 0.
critical_z = sp.solve(sp.Eq(sp.diff(z ** 2, z), 0), z)
assert critical_z == [0], "unexpected critical point of y = z^2"
assert sp.diff(z ** 2, z, 2) == 2, "unexpected second derivative of y = z^2"
assert (z ** 2).is_nonnegative, "y = z^2 takes a negative value"

# Check 6: curvature signature of a cylinder.
r_u = sp.diff(r, s)
r_v = sp.diff(r, t)
cross = r_u.cross(r_v)
unit_normal = sp.simplify(cross / cross.norm())
second_s = sp.simplify(sp.diff(r, s, 2).dot(unit_normal))
second_sv = sp.simplify(sp.diff(r, s, t).dot(unit_normal))
second_v = sp.simplify(sp.diff(r, t, 2).dot(unit_normal))
gaussian_num = sp.simplify(second_s * second_v - second_sv ** 2)
assert gaussian_num == 0, "the Gaussian curvature does not vanish"
gaussian_den = sp.simplify(r_u.dot(r_u) * r_v.dot(r_v) - r_u.dot(r_v) ** 2)
assert gaussian_den != 0, "the parametrization is degenerate"
mean_num = sp.simplify(
    r_u.dot(r_u) * second_v - 2 * r_u.dot(r_v) * second_sv + r_v.dot(r_v) * second_s
)
assert mean_num != 0, "the mean curvature vanishes, so the surface is planar"

print("all symbolic checks passed")
print("unit normal =", unit_normal)
print("L =", second_s)
print("M =", second_sv)
print("N =", second_v)
print("Gaussian curvature numerator =", gaussian_num)
print("Mean curvature numerator =", mean_num)
