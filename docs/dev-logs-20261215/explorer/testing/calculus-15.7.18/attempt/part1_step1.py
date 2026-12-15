"""Verify the wedge integral in 15.7.18 with exact and numerical checks."""
import sympy as sp
import mpmath as mp

x, y, z = sp.symbols('x y z', real=True, positive=True)
exact = sp.integrate(sp.integrate(sp.integrate(z, (z, 0, sp.sqrt(9-y**2))), (x, 0, y/3)), (y, 0, 3))
print('exact=', sp.simplify(exact))
print('numeric=', float(exact))
num = mp.quad(lambda yy: mp.quad(lambda xx: mp.quad(lambda zz: zz, [0, mp.sqrt(9-yy**2)]), [0, yy/3]), [0, 3])
print('mpmath=', num)
assert sp.simplify(exact - sp.Rational(27, 8)) == 0
assert abs(float(exact) - float(num)) < 1e-12
