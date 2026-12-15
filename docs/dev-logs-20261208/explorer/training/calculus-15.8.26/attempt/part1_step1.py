"""Verify the volume that the cylinder r = a cos(theta) cuts out of the sphere."""

import numpy as np
import sympy as sp

A, R, THETA = sp.symbols("a r theta", positive=True)


def test_cylinder_is_a_circle() -> None:
    """r = a cos(theta) is the circle (x - a/2)**2 + y**2 = (a/2)**2."""
    x_value, y_value = sp.symbols("x y", real=True)
    left = (x_value - A / 2) ** 2 + y_value ** 2 - (A / 2) ** 2
    print("circle equation expands to:", sp.expand(left))
    polar_form = sp.simplify(
        sp.expand(left.subs({x_value: R * sp.cos(THETA), y_value: R * sp.sin(THETA)}))
    )
    print("in polar form:", sp.factor(polar_form))
    assert sp.simplify(polar_form - (R ** 2 - A * R * sp.cos(THETA))) == 0


def test_symbolic_volume() -> None:
    """Integrate 2*sqrt(a**2 - r**2)*r over r <= a*cos(theta), theta in [0, pi/2]."""
    height = 2 * sp.sqrt(A ** 2 - R ** 2) * R
    inner = sp.integrate(height, (R, 0, A * sp.cos(THETA)))
    # For 0 <= theta <= pi/2 the square root (a^2 sin^2 theta)^(3/2) is a^3 sin^3 theta.
    inner = sp.simplify(inner.subs(sp.Abs(sp.sin(THETA)), sp.sin(THETA)))
    print("integrand after the r integration:", sp.simplify(inner))
    half = sp.integrate(sp.simplify(inner), (THETA, 0, sp.pi / 2))
    exact = sp.simplify(2 * half)
    print("volume:", sp.factor(exact), "=", sp.N(exact, 10))
    target = sp.Rational(2, 3) * sp.pi * A ** 3 - sp.Rational(8, 9) * A ** 3
    assert sp.simplify(exact - target) == 0
    print("closed form (2/3)pi a^3 - (8/9) a^3:", sp.N(target.subs(A, 1), 10))


def test_numeric_volume() -> None:
    """Compare the closed form with a two dimensional quadrature for a = 1."""
    theta = np.linspace(-np.pi / 2, np.pi / 2, 4001)
    radius = np.linspace(0.0, 1.0, 4001)
    theta_grid, radius_grid = np.meshgrid(theta, radius)
    inside = radius_grid <= np.cos(theta_grid)
    height = 2.0 * np.sqrt(np.clip(1.0 - radius_grid ** 2, 0.0, None))
    integrand = np.where(inside, height * radius_grid, 0.0)
    value = np.trapezoid(np.trapezoid(integrand, radius, axis=0), theta)
    expected = 2 * np.pi / 3 - 8 / 9
    print("numeric volume for a = 1:", value, "closed form:", expected)
    assert abs(value - expected) < 1e-4


def test_monte_carlo_volume() -> None:
    """Count the points of the box that lie in the sphere and in the cylinder."""
    generator = np.random.default_rng(15_08_26)
    count = 2_000_000
    points = generator.uniform([-1.0, -1.0, -1.0], [1.0, 1.0, 1.0], size=(count, 3))
    in_sphere = np.sum(points ** 2, axis=1) <= 1.0
    radial = np.hypot(points[:, 0], points[:, 1])
    angle = np.arctan2(points[:, 1], points[:, 0])
    in_cylinder = radial <= np.cos(angle)
    fraction = np.mean(in_sphere & in_cylinder)
    print("Monte Carlo volume:", 8.0 * fraction, "closed form:", 2 * np.pi / 3 - 8 / 9)


def test_intersection_curve() -> None:
    """The sphere and the cylinder meet where z = +-sin(theta)."""
    theta = np.linspace(-np.pi / 2, np.pi / 2, 999)
    x_value = np.cos(theta) ** 2
    y_value = np.cos(theta) * np.sin(theta)
    z_value = np.sin(theta)
    assert np.max(np.abs(x_value ** 2 + y_value ** 2 + z_value ** 2 - 1)) < 1e-12
    assert np.max(np.abs(np.hypot(x_value, y_value) ** 2 - x_value)) < 1e-12
    print("both residuals vanish on the curve z = sin(theta)")


if __name__ == "__main__":
    test_cylinder_is_a_circle()
    test_symbolic_volume()
    test_numeric_volume()
    test_intersection_curve()
    test_monte_carlo_volume()
