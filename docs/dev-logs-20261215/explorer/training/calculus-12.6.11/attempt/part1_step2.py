"""Verify the surface and its highlighted traces by independent numerical sampling."""

import numpy as np
from scipy.linalg import eigvalsh


def surface_residual(y: np.ndarray, z: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Return x - y^2 - 4z^2 for arrays of points."""
    return x - y**2 - 4.0 * z**2


def main() -> None:
    """Check the parametrization, traces, cross-sections, and curvature signs."""
    rng = np.random.default_rng(20261215)
    radius = np.sqrt(rng.uniform(0.0, 1.0, 20000))
    angle = rng.uniform(0.0, 2.0 * np.pi, 20000)
    y = 2.0 * radius * np.cos(angle)
    z = radius * np.sin(angle)
    x = 4.0 * radius**2
    surface_error = np.max(np.abs(surface_residual(y, z, x)))
    assert surface_error < 1e-12
    assert np.min(x) >= 0.0

    y_trace = np.linspace(-2.0, 2.0, 4001)
    red_error = np.max(np.abs(surface_residual(y_trace, np.zeros_like(y_trace), y_trace**2)))
    z_trace = np.linspace(-1.0, 1.0, 4001)
    blue_error = np.max(
        np.abs(surface_residual(np.zeros_like(z_trace), z_trace, 4.0 * z_trace**2))
    )
    theta = np.linspace(0.0, 2.0 * np.pi, 4001)
    teal_error = np.max(
        np.abs(surface_residual(2.0 * np.cos(theta), np.sin(theta), np.full_like(theta, 4.0)))
    )
    assert max(red_error, blue_error, teal_error) < 1e-12

    level = 4.0
    y_axis = np.sqrt(level) * np.cos(theta)
    z_axis = 0.5 * np.sqrt(level) * np.sin(theta)
    level_error = np.max(np.abs(y_axis**2 + 4.0 * z_axis**2 - level))
    assert level_error < 1e-12
    measured_ratio = np.max(np.abs(y_axis)) / np.max(np.abs(z_axis))
    assert abs(measured_ratio - 2.0) < 1e-12

    hessian = np.array([[2.0, 0.0], [0.0, 8.0]])
    curvature_eigenvalues = eigvalsh(hessian)
    assert np.all(curvature_eigenvalues > 0.0)

    print("sampled surface residual maximum:", f"{surface_error:.3e}")
    print("red trace residual maximum:", f"{red_error:.3e}")
    print("blue trace residual maximum:", f"{blue_error:.3e}")
    print("teal trace residual maximum:", f"{teal_error:.3e}")
    print("level x = 4 ellipse residual maximum:", f"{level_error:.3e}")
    print("ellipse semiaxis ratio y:z:", f"{measured_ratio:.12f}")
    print("Hessian of y^2 + 4z^2 eigenvalues:", curvature_eigenvalues)
    print("minimum sampled x-coordinate:", f"{np.min(x):.3e}")


if __name__ == "__main__":
    main()
