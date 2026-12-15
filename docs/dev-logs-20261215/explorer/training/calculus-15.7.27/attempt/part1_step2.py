"""Verify the volume and the pyramid geometry by independent numerical methods.

The script uses three independent checks:
1. Numerical nested integration over the bounds in the given order.
2. A deterministic Monte Carlo estimate on the enclosing box.
3. The convex hull volume of the five extreme points.
"""

import numpy as np
from scipy.integrate import nquad
from scipy.spatial import ConvexHull

VERTICES = np.array(
    [
        [0.0, 0.0, 0.0],
        [1.0, 0.0, 0.0],
        [0.0, 2.0, 0.0],
        [1.0, 2.0, 0.0],
        [0.0, 0.0, 1.0],
    ],
    dtype=float,
)
EXPECTED_VOLUME = 2.0 / 3.0


def numerical_integral() -> float:
    """Integrate 1 over the iterated bounds with adaptive quadrature."""
    value, error = nquad(
        lambda y, z, x: 1.0,
        [
            lambda z, x: (0.0, 2.0 - 2.0 * z),
            lambda x: (0.0, 1.0 - x),
            (0.0, 1.0),
        ],
    )
    print(f"nquad volume = {value:.12f} (estimated error {error:.2e})")
    return float(value)


def monte_carlo_volume(samples: int = 2_000_000, seed: int = 20261215) -> float:
    """Estimate the volume as a fraction of the enclosing box."""
    generator = np.random.default_rng(seed)
    x = generator.random(samples)
    z = generator.random(samples)
    y = 2.0 * generator.random(samples)
    inside = (x + z <= 1.0) & (y <= 2.0 - 2.0 * z)
    volume = 2.0 * inside.mean()
    standard_error = 2.0 * np.sqrt(inside.mean() * (1.0 - inside.mean()) / samples)
    print(f"Monte Carlo volume = {volume:.6f} (standard error {standard_error:.6f})")
    return float(volume)


def hull_volume() -> float:
    """Compute the volume of the convex hull of the five vertices."""
    volume = float(ConvexHull(VERTICES).volume)
    print(f"convex hull volume = {volume:.12f}")
    return volume


def main() -> None:
    """Run all numerical checks and assert agreement with 2/3."""
    value = numerical_integral()
    assert abs(value - EXPECTED_VOLUME) < 1e-10
    estimate = monte_carlo_volume()
    assert abs(estimate - EXPECTED_VOLUME) < 0.002
    volume = hull_volume()
    assert abs(volume - EXPECTED_VOLUME) < 1e-12
    print("ALL NUMERICAL CHECKS PASSED")


if __name__ == "__main__":
    main()
