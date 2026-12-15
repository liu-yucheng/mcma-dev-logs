"""Verify the triple integral and the average value with exact and numerical checks."""

import numpy as np
import sympy as sp
from scipy import integrate


def main() -> None:
    """Compute the numerator and the average value in cylindrical coordinates."""
    r, theta, z = sp.symbols("r theta z", positive=True)
    integrand = r**2 * z
    volume_element_factor = r

    numerator_exact = sp.integrate(
        integrand * volume_element_factor,
        (z, 0, 1 - r**2),
        (r, 0, 1),
        (theta, 0, 2 * sp.pi),
    )
    volume_exact = sp.integrate(
        volume_element_factor,
        (z, 0, 1 - r**2),
        (r, 0, 1),
        (theta, 0, 2 * sp.pi),
    )
    average_exact = sp.simplify(numerator_exact / volume_exact)

    assert sp.simplify(numerator_exact - sp.pi / 24) == 0
    assert sp.simplify(volume_exact - sp.pi / 2) == 0
    assert sp.simplify(average_exact - sp.Rational(1, 12)) == 0

    radial_value, radial_error = integrate.quad(
        lambda radius: radius**3 * (1.0 - radius**2) ** 2,
        0.0,
        1.0,
        epsabs=1e-13,
        epsrel=1e-13,
    )
    numerator_numeric = np.pi * radial_value
    volume_numeric = np.pi / 2.0
    average_numeric = numerator_numeric / volume_numeric

    assert abs(numerator_numeric - np.pi / 24.0) < 1e-13
    assert abs(average_numeric - 1.0 / 12.0) < 1e-12

    print("f(r cos(theta), r sin(theta), z) = r^2 z")
    print("dV = r dz dr dtheta")
    print(f"Numerator exact = {numerator_exact}")
    print(f"Numerator numerical = {numerator_numeric:.15f}")
    print(f"V(E) exact = {volume_exact}")
    print(f"Average exact = {average_exact}")
    print(f"Average decimal = {sp.N(average_exact, 15)}")
    print(f"Average numerical = {average_numeric:.15f}")
    print(f"Average numerical error = {abs(average_numeric - 1.0 / 12.0):.3e}")
    print(f"quad estimated error = {radial_error:.3e}")


if __name__ == "__main__":
    main()
