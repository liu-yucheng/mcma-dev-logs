"""Verify the ellipsoid and its coordinate traces numerically with NumPy."""

import numpy as np


def residual(points: np.ndarray) -> np.ndarray:
    """Return 25x^2 + 4y^2 + z^2 - 100 for an array of coordinate triples."""
    x, y, z = points
    return 25.0 * x**2 + 4.0 * y**2 + z**2 - 100.0


def main() -> None:
    """Sample the parametrization and check relevant boundary points."""
    polar = np.linspace(0.0, np.pi, 401)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 801)
    phi, theta = np.meshgrid(polar, azimuth, indexing="ij")
    surface_points = np.stack(
        [2.0 * np.sin(phi) * np.cos(theta), 5.0 * np.sin(phi) * np.sin(theta), 10.0 * np.cos(phi)]
    )
    max_surface_residual = float(np.max(np.abs(residual(surface_points))))
    assert max_surface_residual < 1e-10

    trace_t = np.linspace(0.0, 2.0 * np.pi, 2001)
    traces = {
        "z=0": (2.0 * np.cos(trace_t), 5.0 * np.sin(trace_t), np.zeros_like(trace_t)),
        "y=0": (2.0 * np.cos(trace_t), np.zeros_like(trace_t), 10.0 * np.sin(trace_t)),
        "x=0": (np.zeros_like(trace_t), 5.0 * np.cos(trace_t), 10.0 * np.sin(trace_t)),
    }
    for name, coordinates in traces.items():
        max_residual = float(np.max(np.abs(residual(np.stack(coordinates)))))
        assert max_residual < 1e-10
        print(f"trace {name}: max residual {max_residual:.3e}")

    intercept_points = np.array(
        [[2.0, 0.0, 0.0], [-2.0, 0.0, 0.0], [0.0, 5.0, 0.0], [0.0, -5.0, 0.0], [0.0, 0.0, 10.0], [0.0, 0.0, -10.0]]
    ).T
    intercept_residual = float(np.max(np.abs(residual(intercept_points))))
    assert intercept_residual < 1e-12

    coefficients = np.array([25.0, 4.0, 1.0])
    radii = np.sqrt(100.0 / coefficients)
    assert np.allclose(radii, [2.0, 5.0, 10.0])

    outside_points = np.array([[0.0, 5.01, 0.0], [0.0, 0.0, 10.01], [2.01, 0.0, 0.0]]).T
    assert np.all(residual(outside_points) > 0.0)
    inside_points = np.array([[1.99, 0.0, 0.0], [0.0, 4.99, 0.0], [0.0, 0.0, 9.99]]).T
    assert np.all(residual(inside_points) < 0.0)

    print(f"parametrized surface max residual: {max_surface_residual:.3e}")
    print("axis intercept residuals:", f"{intercept_residual:.3e}")
    print("semiaxes from 100 / coefficient:", radii)
    print("inside/outside sign checks: passed")


if __name__ == "__main__":
    main()
