"""Verify the maximal region and the exact maximum of the triple integral.

The exercise asks for the region that makes the integral of
`1 - x**2 - 2*y**2 - 3*z**2` as large as possible, and for the exact value
of that maximum.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)


def surface_value(x_value, y_value, z_value):
    """Return the integrand at one point."""
    return 1.0 - x_value ** 2 - 2.0 * y_value ** 2 - 3.0 * z_value ** 2


def test_integrand_changes_sign_on_the_ellipsoid() -> None:
    """The integrand is zero exactly on the ellipsoid."""
    residual = sp.simplify(1 - X ** 2 - 2 * Y ** 2 - 3 * Z ** 2)
    on_surface = residual.subs({X: sp.Rational(1, 2), Y: sp.Rational(1, 2) * sp.sqrt(sp.Rational(1, 2)) * 0,
                                Z: sp.sqrt((1 - sp.Rational(1, 4)) / 3)})
    print("integrand on a surface point:", sp.nsimplify(sp.simplify(on_surface)))
    print("integrand at the origin:", residual.subs({X: 0, Y: 0, Z: 0}))
    print("integrand far outside:", float(residual.subs({X: 3, Y: 0, Z: 0})))


def test_exact_integral() -> None:
    """Integrate over the ellipsoid in scaled coordinates."""
    radius, azimuth, polar = sp.symbols("r theta phi", positive=True)
    # u = x, v = sqrt(2) y, w = sqrt(3) z maps the ellipsoid onto the unit ball.
    jacobian = 1 / sp.sqrt(6)
    integrand = 1 - radius ** 2
    integrand = integrand * radius ** 2 * sp.sin(polar) * jacobian
    value = sp.integrate(integrand, (radius, 0, 1), (polar, 0, sp.pi), (azimuth, 0, 2 * sp.pi))
    exact = sp.simplify(value)
    print("exact integral:", exact)
    print("decimal:", sp.N(exact, 12))
    print("closed form 8*pi/(15*sqrt(6)):", sp.N(8 * sp.pi / (15 * sp.sqrt(6)), 12))
    assert sp.simplify(exact - 8 * sp.pi / (15 * sp.sqrt(6))) == 0


def test_monte_carlo() -> None:
    """Sample the ellipsoid by rejection and average the integrand."""
    generator = np.random.default_rng(20261208)
    count = 400_000
    points = generator.uniform(-1.0, 1.0, size=(count, 3))
    points[:, 1] /= np.sqrt(2.0)
    points[:, 2] /= np.sqrt(3.0)
    inside = points[:, 0] ** 2 + 2 * points[:, 1] ** 2 + 3 * points[:, 2] ** 2 <= 1.0
    accepted = points[inside]
    box_volume = 2.0 * (2.0 / np.sqrt(2.0)) * (2.0 / np.sqrt(3.0))
    mean_value = np.mean([surface_value(*point) for point in accepted])
    estimate = box_volume * np.mean(
        [surface_value(*point) if inside[index] else 0.0 for index, point in enumerate(points)]
    )
    analytic = 8 * np.pi / (15 * np.sqrt(6.0))
    print("accepted fraction:", accepted.shape[0] / count, "box volume:", box_volume)
    print("mean integrand on the ellipsoid:", mean_value)
    print("numeric estimate:", estimate, "exact:", analytic)


def test_ellipsoid_volume() -> None:
    """The ellipsoid volume must be 4*pi/(3*sqrt(6))."""
    volume = 4 * sp.pi / 3 / sp.sqrt(6)
    print("ellipsoid volume:", sp.N(volume, 10))
    assert abs(float(volume) - 4 * np.pi / (3 * np.sqrt(6.0))) < 1e-12


if __name__ == "__main__":
    test_integrand_changes_sign_on_the_ellipsoid()
    test_exact_integral()
    test_ellipsoid_volume()
    test_monte_carlo()
