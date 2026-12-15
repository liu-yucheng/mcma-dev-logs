"""Verify the volume enclosed by the cylinder and two planes in 15.7.22."""
import sympy as sp
import mpmath as mp
x, y, z = sp.symbols('x y z', real=True)
vol = sp.integrate(sp.integrate(sp.integrate(1, (y, -1, 4-z)), (x, -sp.sqrt(4-z**2), sp.sqrt(4-z**2))), (z, -2, 2))
num = mp.quad(lambda zz: (5-zz)*2*mp.sqrt(4-zz**2), [-2, 2])
print('exact=', sp.simplify(vol), 'numeric=', float(vol), 'mpmath=', num)
assert sp.simplify(vol - 20*sp.pi) == 0 and abs(float(vol)-float(num)) < 1e-10
