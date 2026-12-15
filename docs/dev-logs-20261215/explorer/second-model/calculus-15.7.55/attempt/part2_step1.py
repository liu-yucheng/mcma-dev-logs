"""Exact maximum value of the triple integral, by two independent symbolic routes.

Route A stretches the ellipsoid E onto the unit ball and integrates 1 - rho^2 in
spherical coordinates with the Jacobian rho^2*sin(phi).

Route B stays on the ellipsoid and uses the exact moment formulas
V = (4*pi/3)*a*b*c and integral(x^2) = (4*pi/15)*a^3*b*c, evaluated symbolically
from the parametrization (a*rho*sin(phi)*cos(theta), b*rho*sin(phi)*sin(theta),
c*rho*cos(phi)) with Jacobian a*b*c*rho^2*sin(phi).

Both routes must return 8*pi/(15*sqrt(6)) = 4*sqrt(6)*pi/45.
"""

import sympy as sp

RHO, PHI, THETA = sp.symbols("rho phi theta", nonnegative=True)
A, B, C = sp.Integer(1), 1 / sp.sqrt(2), 1 / sp.sqrt(3)


def route_a_ball_substitution() -> sp.Expr:
    """Stretch E to the unit ball and integrate in spherical coordinates."""
    # (x, y, z) = (u, v/sqrt(2), w/sqrt(3)) maps E to the unit ball with Jacobian 1/sqrt(6).
    jacobian = 1 / sp.sqrt(6)
    ball_integrand = 1 - RHO**2
    spherical = sp.integrate(
        ball_integrand * RHO**2 * sp.sin(PHI),
        (RHO, 0, 1), (PHI, 0, sp.pi), (THETA, 0, 2 * sp.pi),
    )
    value = sp.simplify(jacobian * spherical)
    print(f"     ball integral          = {sp.simplify(spherical)}")
    print(f"     route A (stretch)      = {value}")
    return value


def route_b_ellipsoid_moments() -> sp.Expr:
    """Integrate directly on the ellipsoid and combine volume and second moments."""
    x = A * RHO * sp.sin(PHI) * sp.cos(THETA)
    y = B * RHO * sp.sin(PHI) * sp.sin(THETA)
    z = C * RHO * sp.cos(PHI)
    jac = A * B * C * RHO**2 * sp.sin(PHI)

    def ellipsoid_integral(expression: sp.Expr) -> sp.Expr:
        """Integrate an expression over the solid ellipsoid with this parametrization."""
        return sp.simplify(sp.integrate(expression * jac, (RHO, 0, 1), (PHI, 0, sp.pi),
                                        (THETA, 0, 2 * sp.pi)))

    volume = ellipsoid_integral(sp.Integer(1))
    mx = ellipsoid_integral(x**2)
    my = ellipsoid_integral(y**2)
    mz = ellipsoid_integral(z**2)
    print(f"     volume                 = {volume}")
    print(f"     integral(x^2)          = {mx}")
    print(f"     integral(y^2)          = {my}")
    print(f"     integral(z^2)          = {mz}")
    value = sp.simplify(volume - mx - 2 * my - 3 * mz)
    print(f"     route B (moments)      = {value}")
    return value


def main() -> None:
    """Run both symbolic routes and assert they agree on the closed form."""
    print("=== part2_step1: exact maximum value, two symbolic routes ===")
    expected = sp.Rational(8, 1) * sp.pi / (15 * sp.sqrt(6))
    value_a = route_a_ball_substitution()
    value_b = route_b_ellipsoid_moments()
    assert sp.simplify(value_a - expected) == 0, "route A disagrees with 8*pi/(15*sqrt(6))"
    assert sp.simplify(value_b - expected) == 0, "route B disagrees with 8*pi/(15*sqrt(6))"
    rationalized = sp.simplify(expected)
    assert rationalized == 4 * sp.sqrt(6) * sp.pi / 45, f"unexpected form {rationalized}"
    print(f"     exact maximum          = {expected} = {rationalized}")
    print(f"     decimal                = {sp.N(expected, 12)}")
    print("=== both symbolic routes agree ===")


if __name__ == "__main__":
    main()
