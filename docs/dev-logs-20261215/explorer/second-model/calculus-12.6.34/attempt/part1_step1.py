"""Step 1: reduce the equation to a standard form with SymPy.

The script completes the square in y and z, verifies the standard form by
expansion, verifies the scaled standard form with explicit semiaxes,
classifies the quadratic part, and computes the vertex.
"""

import sympy as sp

x, y, z = sp.symbols("x y z", real=True)

original = 4 * y**2 + z**2 - x - 16 * y - 4 * z + 20

# Completed-square form, to be verified against the original by expansion.
standard_lhs = 4 * (y - 2) ** 2 + (z - 2) ** 2 - x
difference = sp.expand(original - standard_lhs)
print("original - completed-square form expands to:", difference)
assert sp.simplify(difference) == 0

standard_form = sp.Eq(4 * (y - 2) ** 2 + (z - 2) ** 2, x)
print("standard form:", standard_form)

# Scaled standard form with explicit semiaxes:
# (y - 2)^2 / (1/2)^2 + (z - 2)^2 / 1^2 = x / 1
scaled_lhs = (y - 2) ** 2 / sp.Rational(1, 2) ** 2 + (z - 2) ** 2
scaled_difference = sp.expand(scaled_lhs - x - original)
print("scaled form - original expands to:", scaled_difference)
assert sp.simplify(scaled_difference) == 0
print("scaled standard form:", sp.Eq(scaled_lhs, x))

# Classification of the quadratic part in (y, z): positive definite.
quad_matrix = sp.Matrix([[4, 0], [0, 1]])
eigenvalues = list(quad_matrix.eigenvals().keys())
print("eigenvalues of the (y, z) quadratic form:", eigenvalues)
assert all(ev.is_positive for ev in eigenvalues)

poly = sp.Poly(original, x, y, z)
print("total degree:", poly.total_degree())
print("coefficient of x^2:", poly.coeff_monomial(x**2))
print("coefficient of x*y:", poly.coeff_monomial(x * y))
print("coefficient of x*z:", poly.coeff_monomial(x * z))
print("coefficient of y*z:", poly.coeff_monomial(y * z))
assert poly.coeff_monomial(x**2) == 0
assert poly.coeff_monomial(x * y) == 0
assert poly.coeff_monomial(x * z) == 0
assert poly.coeff_monomial(y * z) == 0

# Vertex: the minimum of f(y, z) = 4 (y - 2)^2 + (z - 2)^2, then x = f.
f = 4 * (y - 2) ** 2 + (z - 2) ** 2
stationary = sp.solve([sp.diff(f, y), sp.diff(f, z)], [y, z], dict=True)
print("stationary (y, z):", stationary)
y_vertex = stationary[0][y]
z_vertex = stationary[0][z]
x_vertex = f.subs({y: y_vertex, z: z_vertex})
print("vertex:", (x_vertex, y_vertex, z_vertex))
assert (x_vertex, y_vertex, z_vertex) == (0, 2, 2)

hessian = sp.hessian(f, (y, z))
print("Hessian of f at the vertex:", hessian.tolist(), "det:", hessian.det())
assert hessian[0, 0] > 0 and hessian.det() > 0

value_at_vertex = original.subs({x: 0, y: 2, z: 2})
print("original equation at (0, 2, 2):", value_at_vertex)
assert value_at_vertex == 0

print("STEP 1 PASSED")
