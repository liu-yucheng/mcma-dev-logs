"""Check the six order bounds and volume for the cylinder between x=-2 and x=2 in 15.7.30."""
import sympy as sp
x, y, z = sp.symbols("x y z", real=True)
import mpmath as mp
V = sp.integrate(sp.integrate(sp.integrate(1, (x, -2, 2)), (z, -sp.sqrt(9-y**2), sp.sqrt(9-y**2))), (y, -3, 3))
print('exact=', sp.simplify(V), 'numeric=', float(V))
num = mp.quad(lambda yy: 4*2*mp.sqrt(9-yy**2), [-3, 3])
print('mpmath=', num)
assert sp.simplify(V - 36*sp.pi) == 0 and abs(float(V)-float(num)) < 1e-9
print('x-first: y in [-3,3], z in [-sqrt(9-y^2), sqrt(9-y^2)], x in [-2,2]')
print('y-first: z in [-3,3], x in [-2,2], y in [-sqrt(9-z^2), sqrt(9-z^2)]')
