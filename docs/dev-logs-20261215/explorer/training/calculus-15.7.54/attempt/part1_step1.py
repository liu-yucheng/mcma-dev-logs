"""Verify the solid E and its volume with exact and numerical checks."""

import numpy as np
import sympy as sp
from scipy import integrate


def check_boundary() -> None:
    """Check that the paraboloid meets the plane z = 0 on the unit circle."""
    angles = np.linspace(0.0, 2.0 * np.pi, 17)
    x_values = np.cos(angles)
    y_values = np.sin(angles)
    z_values = 1.0 - x_values**2 - y_values**2
    assert np.max(np.abs(z_values)) < 1e-14
    print("Boundary check: z = 1 - x^2 - y^2 is 0 on x^2 + y^2 = 1.")


def main() -> None:
    """Compute V(E) exactly and compare it with numerical quadrature."""
    r, theta, z = sp.symbols("r theta z", positive=True)
    volume_exact = sp.integrate(
        r,
        (z, 0, 1 - r**2),
        (r, 0, 1),
        (theta, 0, 2 * sp.pi),
    )
    expected_volume = sp.pi / 2
    residual = sp.simplify(volume_exact - expected_volume)
    assert residual == 0

    radial_value, radial_error = integrate.quad(
        lambda radius: radius * (1.0 - radius**2),
        0.0,
        1.0,
        epsabs=1e-13,
        epsrel=1e-13,
    )
    volume_numeric = 2.0 * np.pi * radial_value
    expected_numeric = np.pi / 2.0
    assert abs(volume_numeric - expected_numeric) < 1e-12

    print("E = {(x, y, z): x^2 + y^2 <= 1, 0 <= z <= 1 - x^2 - y^2}")
    print("Projection D = {(x, y): x^2 + y^2 <= 1}")
    print(f"V(E) exact = {volume_exact}")
    print(f"V(E) numerical = {volume_numeric:.15f}")
    print(f"V(E) numerical error = {abs(volume_numeric - expected_numeric):.3e}")
    print(f"quad estimated error = {radial_error:.3e}")
    check_boundary()


if __name__ == "__main__":
    main()
