"""Independent numerical checks for the volume of the wedge.

The script evaluates the volume three ways.
It integrates the triple integral from part (a) with adaptive quadrature, it
estimates the volume by Monte Carlo sampling in the unit cube, and it
quadratures the reduced one-dimensional integral.
Every estimate is compared with the exact value pi/4 - 1/3.
"""

import math

import numpy as np
from scipy.integrate import quad, tplquad

EXACT = math.pi / 4.0 - 1.0 / 3.0


def volume_tplquad() -> float:
    """Integrate 1 over the dx dz dy bounds of part (a) with tplquad."""
    value, error = tplquad(
        lambda inner_x, middle_z, outer_y: 1.0,
        0.0,
        1.0,
        lambda outer_y: 0.0,
        lambda outer_y: math.sqrt(max(0.0, 1.0 - outer_y * outer_y)),
        lambda outer_y, middle_z: outer_y,
        lambda outer_y, middle_z: 1.0,
    )
    print(f"tplquad volume = {value:.15f} (estimated error {error:.2e})")
    return value


def volume_monte_carlo(samples: int = 400_000):
    """Estimate the volume by uniform sampling in the unit cube."""
    rng = np.random.default_rng(20261215)
    points = rng.random((samples, 3))
    inside = (points[:, 1] <= points[:, 0]) & (
        points[:, 1] ** 2 + points[:, 2] ** 2 <= 1.0
    )
    estimate = float(inside.mean())
    standard_error = math.sqrt(estimate * (1.0 - estimate) / samples)
    print(
        f"Monte Carlo volume = {estimate:.6f} "
        f"(one standard error {standard_error:.6f}, {samples} samples)"
    )
    return estimate, standard_error


def volume_reduced_quad() -> float:
    """Quadrature the reduced integral of (1-y) sqrt(1-y^2) on [0, 1]."""
    value, error = quad(
        lambda y: (1.0 - y) * math.sqrt(max(0.0, 1.0 - y * y)), 0.0, 1.0
    )
    print(f"quad on (1-y) sqrt(1-y^2) = {value:.15f} (estimated error {error:.2e})")
    return value


def main() -> None:
    """Run the three numerical estimates and compare with the exact volume."""
    print(f"exact volume pi/4 - 1/3 = {EXACT:.15f}")
    for name, value, tolerance in (
        ("tplquad", volume_tplquad(), 1e-8),
        ("reduced quad", volume_reduced_quad(), 1e-10),
    ):
        difference = abs(value - EXACT)
        assert difference < tolerance, f"{name} differs by {difference}"
        print(f"{name} matches the exact volume within {tolerance}: OK")
    estimate, standard_error = volume_monte_carlo()
    difference = abs(estimate - EXACT)
    assert difference < 4.0 * standard_error, f"Monte Carlo differs by {difference}"
    print("Monte Carlo agrees with the exact volume within 4 standard errors: OK")
    print("all part (a) numerical checks passed")


if __name__ == "__main__":
    main()
