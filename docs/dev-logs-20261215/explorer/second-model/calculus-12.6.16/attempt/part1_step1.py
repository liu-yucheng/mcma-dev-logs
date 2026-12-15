"""Symbolic verification for Exercise 12.6.16: 4x^2 + 9y^2 + z = 0.

The script checks, with SymPy and exact arithmetic:

1. The horizontal traces z = k: ellipse with semiaxes sqrt(-k)/2 and
   sqrt(-k)/3 for k < 0, the single point (0, 0, 0) for k = 0, and no real
   trace for k > 0.
2. The coordinate-plane traces z = -4x^2 (plane y = 0) and z = -9y^2
   (plane x = 0).
3. The standard-form identity -z = x^2/(1/2)^2 + y^2/(1/3)^2.
4. The quadratic-form classification: rank 2 quadratic part with a linear
   term only in z identifies the paraboloid family with axis parallel to
   the z-axis.
"""

import sympy as sp

x, y, z, k, c = sp.symbols("x y z k c", real=True)
surface = 4 * x**2 + 9 * y**2 + z

# ---------------------------------------------------------------- check 1
# Horizontal trace: substitute z = k and classify.
trace_level = sp.Eq(surface.subs(z, k), 0)
print("Horizontal trace equation: 4x^2 + 9y^2 + k = 0 ->", trace_level)

# x- and y-intercepts of the level curve (the semiaxis endpoints).
x_intercepts = sp.solve(sp.Eq(surface.subs(z, k).subs(y, 0), 0), x)
y_intercepts = sp.solve(sp.Eq(surface.subs(z, k).subs(x, 0), 0), y)
print("x-intercepts:", x_intercepts)
print("y-intercepts:", y_intercepts)

semiaxis_x = sp.sqrt(-k) / 2
semiaxis_y = sp.sqrt(-k) / 3
assert sp.simplify(x_intercepts[1] - semiaxis_x) == 0, "x semiaxis mismatch"
assert sp.simplify(y_intercepts[1] - semiaxis_y) == 0, "y semiaxis mismatch"
assert x_intercepts[0] == -x_intercepts[1] and y_intercepts[0] == -y_intercepts[1], \
    "intercepts must be symmetric about the z-axis"
print("PASS: semiaxes are sqrt(-k)/2 and sqrt(-k)/3.")

# Degenerate level k = 0. The y-solveset over the reals is {+/-2i|x|/3}
# intersected with the reals; its members are real only when x = 0.
# Substituting x = 0 collapses it to {0}, and 4x^2 = 0 gives x = 0.
level_y = sp.solveset(sp.Eq(4 * x**2 + 9 * y**2, 0), y, domain=sp.S.Reals)
print("Level k = 0 y-solveset over the reals:", level_y)
assert level_y.subs(x, 0) == sp.FiniteSet(0), "level k = 0 must reduce to y = 0"
assert sp.solveset(sp.Eq(4 * x**2, 0), x, domain=sp.S.Reals) == sp.FiniteSet(0)
print("PASS: the level z = 0 is the single point (0, 0, 0).")

# Empty levels k > 0: no real solutions. Sample k = 1.
level_positive = sp.solveset(sp.Eq(4 * x**2 + 9 * y**2 + 1, 0), y,
                             domain=sp.S.Reals)
print("Level k = 1 y-solveset over the reals:", level_positive)
assert level_positive == sp.S.EmptySet, "k > 0 levels must be empty"
print("PASS: levels z = k with k > 0 are empty.")

# ---------------------------------------------------------------- check 2
# Coordinate-plane traces.
trace_yz = sp.solve(sp.Eq(surface.subs(x, 0), 0), z)[0]
trace_xz = sp.solve(sp.Eq(surface.subs(y, 0), 0), z)[0]
assert sp.simplify(trace_yz + 9 * y**2) == 0, "yz-plane trace mismatch"
assert sp.simplify(trace_xz + 4 * x**2) == 0, "xz-plane trace mismatch"
print("PASS: traces are z = -9y^2 (plane x = 0) and z = -4x^2 (plane y = 0).")

# Each is a downward parabola with vertex at the origin: second derivative
# is negative and the value at 0 is 0.
assert sp.diff(trace_xz, x, 2) == -8 < 0 and trace_xz.subs(x, 0) == 0
assert sp.diff(trace_yz, y, 2) == -18 < 0 and trace_yz.subs(y, 0) == 0
print("PASS: both parabolas open downward and pass through the origin.")

# ---------------------------------------------------------------- check 3
# Standard form: -z = x^2/(1/2)^2 + y^2/(1/3)^2 is equivalent to the
# original equation.
standard_form = x**2 / sp.Rational(1, 4) + y**2 / sp.Rational(1, 9) + z
difference = sp.expand(standard_form - surface)
assert difference == 0, "standard form does not match the equation"
print("PASS: 4x^2 + 9y^2 + z = 0  <=>  -z = x^2/(1/2)^2 + y^2/(1/3)^2.")

# ---------------------------------------------------------------- check 4
# Quadratic-form classification. The quadratic part has matrix diag(4, 9, 0).
quadratic_matrix = sp.Matrix([[4, 0, 0], [0, 9, 0], [0, 0, 0]])
rank = quadratic_matrix.rank()
eigenvalues = sorted(quadratic_matrix.eigenvals().keys())
print("Quadratic-form rank:", rank, "| eigenvalues:", eigenvalues)
assert rank == 2, "rank 2 quadratic part is required for a paraboloid"
assert eigenvalues == [0, 4, 9], "unexpected inertia"
# One zero eigenvalue plus a nonzero linear part identifies the paraboloid
# family, provided the linear part acts along the null direction:
# then the axis of the paraboloid is parallel to that direction.
null_directions = quadratic_matrix.nullspace()
assert len(null_directions) == 1 and null_directions[0] == sp.Matrix([0, 0, 1]), \
    "the null direction must be the z-axis"
linear_coefficients = sp.Matrix([0, 0, 1])  # the equation contains the term +z
assert linear_coefficients.dot(null_directions[0]) == 1, \
    "the linear term must act along the axis direction for a paraboloid"
# The restriction of the quadratic form to the plane perpendicular to the
# axis is diag(4, 9); by Sylvester's criterion (4 > 0, det = 36 > 0) it is
# positive definite, so every horizontal cross-section is an ellipse and
# the surface is an elliptic (not hyperbolic) paraboloid.
principal_block = quadratic_matrix[:2, :2]
assert principal_block[0, 0] == 4 > 0 and principal_block.det() == 36 > 0
print("PASS: rank-2 quadratic form, linear term along the null direction,")
print("      positive definite elliptic block => elliptic paraboloid with")
print("      axis parallel to the z-axis.")

print("\nAll symbolic checks passed.")
