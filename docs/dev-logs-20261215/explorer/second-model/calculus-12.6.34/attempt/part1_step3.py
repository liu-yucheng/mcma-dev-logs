"""Step 3: trace classification with SymPy.

The script substitutes each coordinate-plane family into the standard form,
classifies the resulting conic, verifies the semiaxis ratio, verifies that
both vertical families are parabolas opening toward +x, and checks exact
representative points on each trace.
"""

import sympy as sp

x, y, z, k, c = sp.symbols("x y z k c", real=True)

standard_lhs = 4 * (y - 2) ** 2 + (z - 2) ** 2 - x

# --- Horizontal traces: x = k -----------------------------------------------
horizontal = sp.expand(standard_lhs.subs(x, k))
sum_of_squares = sp.expand(horizontal + k)  # 4 (y-2)^2 + (z-2)^2
print("horizontal trace at x = k:", sp.Eq(sum_of_squares, k))
assert sp.simplify(sum_of_squares - (4 * (y - 2) ** 2 + (z - 2) ** 2)) == 0

y_semiaxis = sp.sqrt(k) / 2
z_semiaxis = sp.sqrt(k)
ratio = sp.simplify(z_semiaxis / y_semiaxis)
print("y semiaxis: sqrt(k)/2, z semiaxis: sqrt(k), ratio:", ratio)
assert ratio == 2

# At k = 4 the trace is (y - 2)^2 / 1 + (z - 2)^2 / 4 = 1; verify equivalence.
ellipse_k4_lhs = (y - 2) ** 2 / 1 + (z - 2) ** 2 / 4
equivalence = sp.expand(4 * ellipse_k4_lhs - sum_of_squares)
print("ellipse form at k = 4 matches trace equation:", sp.simplify(equivalence))
assert sp.simplify(equivalence) == 0

# At k = 0 the trace degenerates to the vertex point: for real y and z each
# square is nonnegative, so the sum vanishes exactly when both squares vanish.
sol_y = sp.solveset(sp.Eq(4 * (y - 2) ** 2, 0), y, domain=sp.S.Reals)
sol_z = sp.solveset(sp.Eq((z - 2) ** 2, 0), z, domain=sp.S.Reals)
print("real zeros: 4 (y-2)^2 ->", sol_y, "; (z-2)^2 ->", sol_z)
assert sol_y == sp.FiniteSet(2) and sol_z == sp.FiniteSet(2)
min_value = sum_of_squares.subs({y: 2, z: 2})
print("value of the trace expression at (2, 2):", min_value)
assert min_value == 0

# At k < 0 the trace is empty: for k = -1 the left side plus 1 is a sum of
# squares whose minimum value at (2, 2) is 1 > 0, so no real point solves it.
trace_negative = sp.expand(sum_of_squares + 1)  # trace equation at k = -1
print("trace at k = -1 rewritten:", sp.simplify(trace_negative))
minimum_value = trace_negative.subs({y: 2, z: 2})
print("minimum value of the trace expression at k = -1:", minimum_value)
assert minimum_value == 1
hessian_negative = sp.hessian(trace_negative, (y, z))
assert hessian_negative.det() > 0 and hessian_negative[0, 0] > 0
print("empty trace for k < 0: sum of squares = k < 0 has no real solution")

# --- Vertical trace family 1: y = c ------------------------------------------
vertical_y = sp.expand(standard_lhs.subs(y, c))
solved_x = sp.solve(sp.Eq(vertical_y, 0), x)[0]
print("trace y = c solves to x =", sp.factor(solved_x))
expected_x = (z - 2) ** 2 + 4 * (c - 2) ** 2
assert sp.simplify(sp.expand(solved_x - expected_x)) == 0
poly_in_z = sp.Poly(expected_x, z)
print("trace y = c: leading coefficient in z^2:", poly_in_z.coeff_monomial(z**2),
      "degree:", poly_in_z.degree())
assert poly_in_z.degree() == 2 and poly_in_z.coeff_monomial(z**2) > 0

# --- Vertical trace family 2: z = c ------------------------------------------
vertical_z = sp.expand(standard_lhs.subs(z, c))
solved_x2 = sp.solve(sp.Eq(vertical_z, 0), x)[0]
print("trace z = c solves to x =", sp.factor(solved_x2))
expected_x2 = 4 * (y - 2) ** 2 + (c - 2) ** 2
assert sp.simplify(sp.expand(solved_x2 - expected_x2)) == 0
poly_in_y = sp.Poly(expected_x2, y)
print("trace z = c: leading coefficient in y^2:", poly_in_y.coeff_monomial(y**2),
      "degree:", poly_in_y.degree())
assert poly_in_y.degree() == 2 and poly_in_y.coeff_monomial(y**2) > 0

# Both vertical families open toward +x: x = a (.)^2 + const with a > 0.
print("both vertical families are parabolas opening toward +x")

# --- Exact representative points ---------------------------------------------
original = 4 * y**2 + z**2 - x - 16 * y - 4 * z + 20
points = [(0, 2, 2),   # vertex
          (4, 3, 2),   # horizontal trace x = 4, endpoint of the y-semiaxis
          (4, 2, 4),   # horizontal trace x = 4, endpoint of the z-semiaxis
          (1, sp.Rational(5, 2), 2),   # horizontal trace x = 1
          (4, 1, 2),   # vertical trace y = 1: x = (2-2)^2 + 4(1-2)^2 = 4
          (8, 1, 0),   # vertical trace z = 0: x = 4(1-2)^2 + (0-2)^2 = 8
          (9, 2, -1)]  # horizontal trace x = 9, lower endpoint of z-semiaxis
for point in points:
    value = original.subs({x: point[0], y: point[1], z: point[2]})
    print("original equation at %s: %s" % (tuple(map(str, point)), value))
    assert value == 0

print("STEP 3 PASSED")
