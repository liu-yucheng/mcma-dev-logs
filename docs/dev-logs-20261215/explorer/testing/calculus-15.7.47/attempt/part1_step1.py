"""Set up the mass, center, and inertia integrals in 15.7.47 (no evaluation)."""
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
# E: -1<=x<=1, x^2<=y<=1, 0<=z<=1-y; rho=sqrt(x^2+y^2)
rho = sp.sqrt(x**2 + y**2)
V = sp.integrate(sp.integrate(sp.integrate(1, (z, 0, 1-y)), (y, x**2, 1)), (x, -1, 1))
print('setup checks: volume=', sp.simplify(V))
print('M = integral x=-1..1 y=x^2..1 z=0..1-y rho dz dy dx')
print('My = integral ... y*rho dz dy dx; Mz = integral ... z*rho dz dy dx; Mx = 0 by symmetry')
print('Iz = integral ... (x^2+y^2)*rho dz dy dx')
assert sp.simplify(V - sp.Rational(8, 15)) == 0
