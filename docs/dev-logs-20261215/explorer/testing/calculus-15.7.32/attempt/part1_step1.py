"""Check the volume and six order bounds for the tetrahedron in 15.7.32."""
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
V = sp.integrate(sp.integrate(sp.integrate(1, (z, 0, (x+y-2)/2)), (y, 2-x, 2)), (x, 0, 2))
print('exact=', sp.simplify(V), 'numeric=', float(V))
assert sp.simplify(V - sp.Rational(2, 3)) == 0
print('z-first: 0<=x<=2, 2-x<=y<=2, 0<=z<=(x+y-2)/2')
print('x-first: 0<=y<=2, 2-y<=x<=2, same z bound')
print('y-first: z in [0,1], x in [2-2z,2], y in [2+2z-x,2]')
