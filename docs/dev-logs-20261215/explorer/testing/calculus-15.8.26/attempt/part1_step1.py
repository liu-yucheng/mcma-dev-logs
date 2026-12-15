"""Derive and check the volume of the cylinder-cut sphere in 15.8.26."""
import sympy as sp
a, r, theta = sp.symbols('a r theta', positive=True)
inner = sp.integrate(2*r*sp.sqrt(a**2-r**2), (r, 0, a*sp.cos(theta)))
# On 0<=theta<=pi/2, sqrt(a^2-a^2 cos^2 theta)=a sin(theta).
half = sp.simplify(inner.subs(sp.sqrt(a**2-a**2*sp.cos(theta)**2), a*sp.sin(theta)))
print('inner (0..pi/2)=', half)
vol = 2*sp.integrate(half, (theta, 0, sp.pi/2))
expected = 2*a**3/9*(3*sp.pi-4)
print('V=', sp.simplify(vol), 'numeric a=1:', float(vol.subs(a,1)))
assert sp.simplify(vol - expected) == 0
