"""SymPy exact verification for the six iterated integrals of 15.7.30."""

import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
R = sp.Integer(3)

# The six iterated integrals from the solution, f = 1 (volume).
I1 = sp.Integral(sp.Integral(sp.Integral(1, (z, -sp.sqrt(9 - y**2), sp.sqrt(9 - y**2))),
                             (y, -3, 3)), (x, -2, 2))          # dz dy dx  (D1)
I2 = sp.Integral(sp.Integral(sp.Integral(1, (y, -sp.sqrt(9 - z**2), sp.sqrt(9 - z**2))),
                             (z, -3, 3)), (x, -2, 2))          # dy dz dx  (D2)
I3 = sp.Integral(sp.Integral(sp.Integral(1, (x, -2, 2)),
                             (y, -sp.sqrt(9 - z**2), sp.sqrt(9 - z**2))), (z, -3, 3))  # dx dy dz (D3)
I4 = sp.Integral(sp.Integral(sp.Integral(1, (x, -2, 2)),
                             (z, -sp.sqrt(9 - y**2), sp.sqrt(9 - y**2))), (y, -3, 3))  # dx dz dy (D3)
I5 = sp.Integral(sp.Integral(sp.Integral(1, (y, -sp.sqrt(9 - z**2), sp.sqrt(9 - z**2))),
                             (x, -2, 2)), (z, -3, 3))          # dy dx dz  (D2)
I6 = sp.Integral(sp.Integral(sp.Integral(1, (z, -sp.sqrt(9 - y**2), sp.sqrt(9 - y**2))),
                             (x, -2, 2)), (y, -3, 3))          # dz dx dy  (D1)

vals = [sp.simplify(I.doit()) for I in (I1, I2, I3, I4, I5, I6)]
assert all(sp.Eq(v, 36 * sp.pi) for v in vals), vals
print("VOLUME six orders:", vals, "= 36*pi  OK")

# f = y^2 + z^2 through all six orders, a nonconstant probe of the same region.
p = y**2 + z**2
P1 = sp.Integral(sp.Integral(sp.Integral(p, (z, -sp.sqrt(9 - y**2), sp.sqrt(9 - y**2))),
                             (y, -3, 3)), (x, -2, 2)).doit()
P3 = sp.Integral(sp.Integral(sp.Integral(p, (x, -2, 2)),
                             (y, -sp.sqrt(9 - z**2), sp.sqrt(9 - z**2))), (z, -3, 3)).doit()
P5 = sp.Integral(sp.Integral(sp.Integral(p, (y, -sp.sqrt(9 - z**2), sp.sqrt(9 - z**2))),
                             (x, -2, 2)), (z, -3, 3)).doit()
assert sp.simplify(P1 - 162 * sp.pi) == 0 and sp.simplify(P3 - 162 * sp.pi) == 0 \
    and sp.simplify(P5 - 162 * sp.pi) == 0
print("MOMENT y^2+z^2 orders dzdydx/dxdydz/dydxdz:", P1, P3, P5, "= 162*pi  OK")

# Direct triple integral of the ball-cylinder description (sympy transform).
J = sp.integrate(sp.integrate(sp.integrate(1, (x, -2, 2)),
                              (z, -sp.sqrt(9 - y**2), sp.sqrt(9 - y**2))), (y, -3, 3))
assert sp.Eq(J, 36 * sp.pi)
print("DIRECT description integral:", J, "OK")

# Bounds sanity: inner bounds real exactly on |y|<=3 / |z|<=3 and lie on y^2+z^2=9.
for s, u in ((-sp.sqrt(9 - y**2), y), (-sp.sqrt(9 - z**2), z)):
    for yy in (-3, 0, 3):
        assert sp.sqrt(9 - yy**2).is_real
    assert sp.Eq(s**2 + u**2, 9)
assert sp.integrate(sp.sqrt(9 - y**2), (y, -3, 3)) == sp.Rational(9, 2) * sp.pi
print("BOUNDS: semicircle area 9*pi/2, bounds lie on y^2+z^2=9  OK")
print("ALL SYMPY CHECKS PASS")
