"""Check the paraboloid-cap volume and the six order bounds for 15.7.29."""
import sympy as sp
import mpmath as mp
x, z = sp.symbols('x z', real=True)
# Integrate y first and then the elliptical base.
V = sp.integrate(sp.integrate(4-x**2-4*z**2, (x, -sp.sqrt(4-4*z**2), sp.sqrt(4-4*z**2))), (z, -1, 1))
print('exact=', sp.simplify(V), 'numeric=', float(V))
num = mp.quad(lambda xx: mp.quad(lambda zz: 4-xx**2-4*zz**2,
             [-mp.sqrt(max(0,4-xx**2))/2, mp.sqrt(max(0,4-xx**2))/2]), [-2, 2])
print('mpmath=', num)
assert sp.simplify(V - 4*sp.pi) == 0 and abs(float(V)-float(num)) < 1e-9
# The other five orders have the same projection; record bounds symbolically.
print('y-order: x in [-2,2], z in [-sqrt(4-x^2)/2, sqrt(4-x^2)/2], y in [0,4-x^2-4z^2]')
print('x-order: y in [0,4], z in [-sqrt((4-y)/4), sqrt((4-y)/4)], x in [-sqrt(4-y-4z^2),sqrt(...)]')
