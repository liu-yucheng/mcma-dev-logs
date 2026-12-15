"""Find the maximizing region and exact maximum in 15.7.55."""
import sympy as sp
import mpmath as mp
x, y, z, r = sp.symbols('x y z r', real=True)
# Completing the square in the integrand gives 1-(x^2+2y^2+3z^2).
# The integrand is positive exactly on the ellipsoid x^2+2y^2+3z^2<1.
# Scaling x=u, y=v/sqrt(2), z=w/sqrt(3) gives Jacobian 1/sqrt(6) and the unit ball.
Irad = sp.integrate(r**2*(1-r**2), (r, 0, 1))
exact = 4*sp.pi*Irad/sp.sqrt(6)
num = (4*mp.pi/mp.sqrt(6))*mp.quad(lambda rr: rr**2*(1-rr**2), [0, 1])
print('Irad=', sp.simplify(Irad))
print('max=', sp.simplify(exact), 'numeric=', float(exact), 'mpmath=', num)
assert sp.simplify(exact - 8*sp.pi/(15*sp.sqrt(6))) == 0 and abs(float(exact)-float(num)) < 1e-14
