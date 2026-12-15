"""Numerical checks for the elliptic cylinder 4*x^2 + y^2 = 4."""

import numpy as np
from scipy.optimize import brentq


def residual(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Return the residual of the implicit equation 4*x^2 + y^2 - 4."""
    return 4.0 * x**2 + y**2 - 4.0


def main() -> None:
    """Check sampled points, invariance in z, and trace intercepts."""
    rng = np.random.default_rng(20261215)
    angle = rng.uniform(0.0, 2.0 * np.pi, size=20000)
    height = rng.uniform(-3.0, 3.0, size=20000)
    x = np.cos(angle)
    y = 2.0 * np.sin(angle)
    z = height

    max_residual = float(np.max(np.abs(residual(x, y, z))))
    assert max_residual < 1.0e-13

    fixed_angle = np.linspace(0.0, 2.0 * np.pi, 5001)
    height_shift = rng.uniform(-4.0, 4.0)
    start = residual(np.cos(fixed_angle), 2.0 * np.sin(fixed_angle), np.zeros_like(fixed_angle))
    shifted = residual(
        np.cos(fixed_angle),
        2.0 * np.sin(fixed_angle),
        np.full_like(fixed_angle, height_shift),
    )
    max_shift_change = float(np.max(np.abs(start - shifted)))
    assert max_shift_change == 0.0

    x_intercepts = np.sqrt(1.0 - 0.0**2 / 4.0)
    y_intercepts = 2.0 * np.sqrt(1.0 - 0.0**2)
    assert np.isclose(x_intercepts, 1.0)
    assert np.isclose(y_intercepts, 2.0)

    x_zero = 0.0
    y_roots = [
        brentq(lambda value: 4.0 * x_zero**2 + value**2 - 4.0, -3.0, 0.0),
        brentq(lambda value: 4.0 * x_zero**2 + value**2 - 4.0, 0.0, 3.0),
    ]
    assert np.allclose(y_roots, [-2.0, 2.0], atol=1.0e-12)

    y_fixed = 1.2
    x_roots = [
        brentq(lambda value: 4.0 * value**2 + y_fixed**2 - 4.0, -2.0, 0.0),
        brentq(lambda value: 4.0 * value**2 + y_fixed**2 - 4.0, 0.0, 2.0),
    ]
    assert np.allclose(x_roots, [-0.8, 0.8], atol=1.0e-12)

    print(f"Maximum residual on {angle.size} sampled points: {max_residual:.3e}")
    print(f"Largest change under a shift in z: {max_shift_change:.3e}")
    print(f"x-intercepts at y = 0: +/-{x_intercepts:.6f}")
    print(f"y-intercepts at x = 0: +/-{y_intercepts:.6f}")
    print(f"At y = 1.2, the two x-values are {x_roots[0]:.6f} and {x_roots[1]:.6f}")


if __name__ == "__main__":
    main()
