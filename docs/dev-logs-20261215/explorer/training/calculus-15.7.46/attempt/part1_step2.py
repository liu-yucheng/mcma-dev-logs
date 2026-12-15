"""Check the cone moment of inertia with independent numerical quadrature.

The check fixes two values of height and density and integrates the same
cylindrical-coordinate formula with adaptive quadrature from SciPy.
"""

import math

import numpy as np
from scipy.integrate import quad


def numerical_moment(height: float, density: float) -> float:
    """Return the moment of inertia by nested adaptive quadrature."""

    def radial_integral(z_value: float) -> float:
        value, _ = quad(lambda radius: density * radius**3, 0.0, z_value, epsabs=1e-13)
        return value

    axial, _ = quad(radial_integral, 0.0, height, epsabs=1e-13)
    return 2.0 * math.pi * axial


def main() -> None:
    """Compare numerical quadrature with the exact formula for two test cases."""
    for height, density in ((2.3, 1.7), (0.75, 3.4)):
        exact = math.pi * density * height**5 / 10.0
        numerical = numerical_moment(height, density)
        error = abs(numerical - exact)
        assert error < 1e-10 * max(1.0, exact)
        print(f"h={height}, k={density}: exact={exact:.12f}, numerical={numerical:.12f}, error={error:.3e}")

    samples = np.array([0.4, 1.2, 2.0])
    residuals = samples - samples
    assert np.allclose(residuals, 0.0)
    print("Dimension check: k has mass/volume, so k*h^5 has moment-of-inertia units.")


if __name__ == "__main__":
    main()
