"""Exact verification of the trace analysis for the surface x = y^2 - z^2.

The script checks four claims with SymPy.

1. The level x = 0 factors into the pair of lines y = z and y = -z.
2. The trace in the plane x = k reduces to a standard hyperbola, with the
   transverse axis along y for k > 0 and along z for k < 0.
3. The traces in the planes y = k and z = k reduce to standard parabolas, and
   the stated vertices lie on the surface.
4. The quadratic form of F(x, y, z) = x - y^2 + z^2 has rank 2 with signature
   (1, 1) and x enters linearly, which identifies a hyperbolic paraboloid.
"""

import sympy as sp

x, y, z, k = sp.symbols("x y z k", real=True)
F = x - y**2 + z**2

# Claim 1: the critical level x = 0 gives two lines.
trace_zero = sp.factor(y**2 - z**2)
assert trace_zero == (y - z) * (y + z), f"factorization failed: {trace_zero}"
lines = sp.solve(sp.Eq(trace_zero, 0), y)
assert set(lines) == {z, -z}, f"critical trace is not the pair y = +/- z: {lines}"
print("claim 1 OK: y^2 - z^2 =", trace_zero, "so the trace x = 0 is y = z and y = -z")

# Claim 2: the trace in x = k is a hyperbola in standard form.
# For k > 0 divide y^2 - z^2 = k by k and compare with y^2/a^2 - z^2/b^2 = 1.
k_pos, k_neg = sp.symbols("k_pos k_neg", positive=True)
hyper_pos = sp.simplify((y**2 - z**2) / k_pos - 1)
expected_pos = y**2 / k_pos - z**2 / k_pos - 1
assert sp.simplify(hyper_pos - expected_pos) == 0, "k > 0 trace does not reduce to y^2/k - z^2/k = 1"
# For k < 0 write k = -m with m > 0: y^2 - z^2 = -m, so z^2/m - y^2/m = 1.
m = sp.symbols("m", positive=True)
trace_neg = y**2 - z**2 + m  # the trace equation y^2 - z^2 = k = -m in homogeneous form
standard_neg = m * (z**2 / m - y**2 / m - 1)  # standard form multiplied by m
assert sp.simplify(trace_neg + standard_neg) == 0, (
    "k < 0 trace does not reduce to z^2/m - y^2/m = 1")
print("claim 2 OK: x = k traces are hyperbolas y^2/k - z^2/k = 1 (k > 0, opens along y)")
print("           and z^2/(-k) - y^2/(-k) = 1 (k < 0, opens along z)")

# Claim 3: the parabolic traces and their vertices.
trace_y = sp.expand(F.subs(y, k))
parab_y = sp.expand((x - k**2) + z**2)
assert sp.simplify(trace_y - parab_y) == 0, "y = k trace is not x - k^2 = -z^2"
trace_z = sp.expand(F.subs(z, k))
parab_z = sp.expand((x + k**2) - y**2)
assert sp.simplify(trace_z - parab_z) == 0, "z = k trace is not x + k^2 = y^2"
vertex_y = (k**2, k, 0)
vertex_z = (-k**2, 0, k)
assert sp.simplify(F.subs({x: vertex_y[0], y: vertex_y[1], z: vertex_y[2]})) == 0, (
    f"vertex {vertex_y} is not on the surface")
assert sp.simplify(F.subs({x: vertex_z[0], y: vertex_z[1], z: vertex_z[2]})) == 0, (
    f"vertex {vertex_z} is not on the surface")
print("claim 3 OK: y = k trace is x = k^2 - z^2 (opens toward -x, vertex (k^2, k, 0))")
print("           z = k trace is x = y^2 - k^2 (opens toward +x, vertex (-k^2, 0, k))")

# Claim 4: classification through the quadratic form of F.
# The symmetric matrix of the quadratic part is half the Hessian of F.
variables = (x, y, z)
hessian = sp.hessian(F, variables)
quad_matrix = sp.Rational(1, 2) * hessian
eigs = sorted(quad_matrix.eigenvals(multiple=True))
rank = quad_matrix.rank()
signature_pos = sum(1 for value in eigs if value > 0)
signature_neg = sum(1 for value in eigs if value < 0)
assert rank == 2, f"quadratic form rank {rank} is not 2"
assert (signature_pos, signature_neg) == (1, 1), (
    f"signature {(signature_pos, signature_neg)} is not (1, 1)")
linear_part = sp.Matrix([sp.diff(F, v) for v in (x, y, z)]).subs({x: 0, y: 0, z: 0})
assert linear_part[0] == 1 and linear_part[1] == 0 and linear_part[2] == 0, (
    "x does not enter F linearly with coefficient 1")
print("claim 4 OK: quadratic form eigenvalues", eigs, "rank 2, signature (1, 1)")
print("           x enters linearly -> indefinite rank-2 paraboloid = hyperbolic paraboloid")

print("all exact checks passed")
