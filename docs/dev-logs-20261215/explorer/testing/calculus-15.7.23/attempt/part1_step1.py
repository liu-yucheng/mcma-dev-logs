"""Verify the triple integral for the first-octant wedge in 15.7.23."""
import sympy as sp
import mpmath as mp
x, y, z = sp.symbols('x y z', real=True, nonnegative=True)
V = sp.integrate(sp.integrate(sp.integrate(1, (x, y, 1)), (z, 0, sp.sqrt(1-y**2))), (y, 0, 1))
print('iterated=', sp.simplify(V), float(V))
num = mp.quad(lambda yy: (1-yy)*mp.sqrt(1-yy**2), [0, 1])
print('mpmath=', num)
assert sp.simplify(V - (sp.pi/4 - sp.Rational(1, 3))) == 0
assert abs(float(V)-float(num)) < 1e-12
