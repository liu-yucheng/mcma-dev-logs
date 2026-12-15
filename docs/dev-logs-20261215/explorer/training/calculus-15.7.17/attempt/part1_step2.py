"""Check the triple integral with independent numerical integration."""

import math

import numpy as np
from scipy.integrate import dblquad, quad


def main() -> None:
    """Compare one-dimensional, two-dimensional, and Monte Carlo checks."""
    exact = 16.0 * math.pi / 3.0

    # Check 1: integrate the disk cross-sectional area pi x^2 / 4 over 0 <= x <= 4.
    slice_value, slice_error = quad(lambda x: math.pi * x * x / 4.0, 0.0, 4.0)
    print("Cross-section quadrature:", slice_value, "error estimate:", slice_error)

    # Check 2: integrate first in x and then over the disk y^2 + z^2 <= 1.
    disk_value, disk_error = dblquad(
        lambda y, z: 0.5 * (16.0 - 16.0 * (y**2 + z**2) ** 2),
        -1.0,
        1.0,
        lambda y: -math.sqrt(max(0.0, 1.0 - y**2)),
        lambda y: math.sqrt(max(0.0, 1.0 - y**2)),
    )
    print("Projection quadrature:", disk_value, "error estimate:", disk_error)

    # Check 3: rejection sampling in the bounding box [0, 4] x [-1, 1] x [-1, 1].
    rng = np.random.default_rng(20261215)
    sample_count = 4_000_000
    x_values = rng.uniform(0.0, 4.0, sample_count)
    y_values = rng.uniform(-1.0, 1.0, sample_count)
    z_values = rng.uniform(-1.0, 1.0, sample_count)
    inside = x_values >= 4.0 * (y_values**2 + z_values**2)
    samples = np.where(inside, x_values, 0.0)
    box_volume = 16.0
    monte_carlo_value = box_volume * float(np.mean(samples))
    standard_error = box_volume * float(np.std(samples, ddof=1)) / math.sqrt(sample_count)
    print(
        "Monte Carlo value:",
        monte_carlo_value,
        "standard error:",
        standard_error,
        "inside fraction:",
        float(np.mean(inside)),
    )
    print("Exact value:", exact)
    print("Difference from exact:", monte_carlo_value - exact)

    assert abs(slice_value - exact) < 1e-11
    assert abs(disk_value - exact) < 1e-9
    assert abs(monte_carlo_value - exact) < 4.0 * standard_error
    print("Numerical checks passed.")


if __name__ == "__main__":
    main()
