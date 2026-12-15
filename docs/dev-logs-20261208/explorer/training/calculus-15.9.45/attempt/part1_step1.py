"""Check the volume enclosed by the bumpy sphere of exercise 15.9.45."""
import numpy as np
import sympy as sp


def radius(theta, phi, order=6, lobes=5, amplitude=sp.Rational(1, 5)):
    """Return rho = 1 + amplitude sin(order theta) sin(lobes phi)."""
    return 1 + amplitude * sp.sin(order * theta) * sp.sin(lobes * phi)


def test_the_density_never_vanishes():
    """The smallest radius is 1 - 1/5, so the surface stays outside the origin."""
    theta, phi = sp.symbols("theta phi", real=True)
    values = np.linspace(0.0, 2.0 * np.pi, 601)
    grid_theta, grid_phi = np.meshgrid(values, values)
    rho = 1.0 + 0.2 * np.sin(6.0 * grid_theta) * np.sin(5.0 * grid_phi)
    assert np.isclose(rho.min(), 0.8) and np.isclose(rho.max(), 1.2)
    assert sp.simplify(radius(theta, phi).subs({theta: sp.pi / 12, phi: sp.pi / 2})) == sp.Rational(6, 5)


def test_volume_symbolic():
    """The volume is (1/3) ∫∫ rho^3 sin(phi) dphi dtheta = 136 pi / 99."""
    theta, phi = sp.symbols("theta phi", real=True)
    rho = radius(theta, phi)
    integrand = sp.expand(rho ** 3 * sp.sin(phi))
    volume = sp.integrate(sp.integrate(integrand, (phi, 0, sp.pi)), (theta, 0, 2 * sp.pi)) / 3
    volume = sp.simplify(volume)
    assert sp.simplify(volume - sp.Rational(136, 99) * sp.pi) == 0, volume
    assert abs(float(volume) - 4.31566) < 1e-4


def test_volume_numeric():
    """Independent trapezoid quadrature gives the same volume."""
    theta = np.linspace(0.0, 2.0 * np.pi, 1201)
    phi = np.linspace(0.0, np.pi, 1201)
    grid_theta, grid_phi = np.meshgrid(theta, phi)
    rho = 1.0 + 0.2 * np.sin(6.0 * grid_theta) * np.sin(5.0 * grid_phi)
    integrand = rho ** 3 * np.sin(grid_phi)
    inner = np.trapezoid(integrand, phi, axis=0)
    volume = np.trapezoid(inner, theta) / 3.0
    assert abs(volume - 136.0 * np.pi / 99.0) < 1e-3, volume


def test_points_lie_on_the_surface():
    """Every point of the parametric grid satisfies rho = 1 + (1/5) sin 6theta sin 5phi."""
    theta = np.linspace(0.0, 2.0 * np.pi, 240)
    phi = np.linspace(0.0, np.pi, 120)
    grid_theta, grid_phi = np.meshgrid(theta, phi)
    rho = 1.0 + 0.2 * np.sin(6.0 * grid_theta) * np.sin(5.0 * grid_phi)
    x = rho * np.sin(grid_phi) * np.cos(grid_theta)
    y = rho * np.sin(grid_phi) * np.sin(grid_theta)
    z = rho * np.cos(grid_phi)
    distance = np.sqrt(x ** 2 + y ** 2 + z ** 2)
    assert np.allclose(distance, rho)


if __name__ == "__main__":
    test_the_density_never_vanishes()
    test_volume_symbolic()
    test_volume_numeric()
    test_points_lie_on_the_surface()
    print("volume =", sp.Rational(136, 99) * sp.pi, "=", float(sp.Rational(136, 99) * np.pi))
    print("all checks passed")
