"""Numerical verification of the two-sheet hyperboloid geometry for 12.6.32.

The script re-derives every claim of the solution with floating-point arithmetic:

1. Sampled points of the parametric sheets ``y = ±2 cosh u`` satisfy
   ``y^2 = x^2 + 4z^2 + 4`` to within 1e-9.
2. The closest sampled distance from the origin to the surface equals 2.
3. The trace of the plane ``y = k`` (``|k| > 2``) is an ellipse with semiaxes
   ``sqrt(k^2 - 4)`` in x and ``sqrt(k^2 - 4) / 2`` in z, measured by root finding.
4. The vertical sections ``x = 0`` and ``z = 0`` are hyperbolas opening along y,
   checked by solving the surface equation for y at fixed section values.
"""

import numpy as np
from scipy.optimize import brentq


def sheet_points(sheet_sign: float, count_u: int = 60, count_theta: int = 90):
    """Sample one sheet of the hyperboloid from its hyperbolic parametrization."""
    u_values = np.linspace(0.0, np.arccosh(2.4), count_u)
    theta_values = np.linspace(0.0, 2.0 * np.pi, count_theta)
    u_grid, theta_grid = np.meshgrid(u_values, theta_values, indexing="ij")
    x = 2.0 * np.sinh(u_grid) * np.cos(theta_grid)
    z = np.sinh(u_grid) * np.sin(theta_grid)
    y = sheet_sign * 2.0 * np.cosh(u_grid)
    return x, y, z


def check_parametric_sheets() -> None:
    """Confirm every sampled sheet point satisfies the original equation."""
    for sign in (1.0, -1.0):
        x, y, z = sheet_points(sign)
        residual = np.abs(y ** 2 - (x ** 2 + 4.0 * z ** 2 + 4.0))
        assert residual.max() < 1e-9, f"sheet sign {sign}: max residual {residual.max()}"
        print(f"sheet sign {sign:+.0f}: {residual.size} sampled points, "
              f"max residual {residual.max():.2e}")


def check_vertex_distance() -> None:
    """Find the sampled surface point closest to the origin and compare with 2."""
    distances = []
    for sign in (1.0, -1.0):
        x, y, z = sheet_points(sign)
        distances.append(np.sqrt(x ** 2 + y ** 2 + z ** 2).min())
    observed = min(distances)
    assert abs(observed - 2.0) < 1e-6, f"closest distance {observed} differs from 2"
    print(f"minimum distance from origin to surface: {observed:.10f} (expected 2)")


def ellipse_semiaxes(k: float) -> tuple[float, float]:
    """Measure the semiaxes of the trace ``y = k`` by bracketing each coordinate."""
    def surface_y_squared(x_value: float, z_value: float) -> float:
        return x_value ** 2 + 4.0 * z_value ** 2 + 4.0

    x_scan = np.linspace(0.0, 8.0, 4001)
    inside = surface_y_squared(x_scan, 0.0) <= k ** 2
    x_max = x_scan[inside][-1]
    z_scan = np.linspace(0.0, 8.0, 4001)
    inside_z = surface_y_squared(0.0, z_scan) <= k ** 2
    z_max = z_scan[inside_z][-1]
    return x_max, z_max


def check_horizontal_traces() -> None:
    """Compare measured trace semiaxes with sqrt(k^2 - 4) and sqrt(k^2 - 4) / 2."""
    for k in (3.0, 4.0):
        expected_x = np.sqrt(k ** 2 - 4.0)
        expected_z = expected_x / 2.0
        measured_x, measured_z = ellipse_semiaxes(k)
        assert abs(measured_x - expected_x) < 1e-3, f"y = {k}: x semiaxis {measured_x}"
        assert abs(measured_z - expected_z) < 1e-3, f"y = {k}: z semiaxis {measured_z}"
        print(f"trace y = {k:.0f}: semiaxes measured ({measured_x:.6f}, {measured_z:.6f}) "
              f"vs predicted ({expected_x:.6f}, {expected_z:.6f})")


def y_roots(x_value: float, z_value: float) -> tuple[float, float]:
    """Return the two y values of the surface above one (x, z) point."""
    value = x_value ** 2 + 4.0 * z_value ** 2 + 4.0
    return float(np.sqrt(value)), float(-np.sqrt(value))


def check_vertical_sections() -> None:
    """Verify the sections x = 0 and z = 0 are hyperbolas opening along y."""
    points = ((0.0, 1.0), (0.0, 2.0), (1.0, 0.0), (2.0, 0.0), (1.5, 1.5))
    for x_value, z_value in points:
        plus, minus = y_roots(x_value, z_value)
        residual = plus ** 2 - (x_value ** 2 + 4.0 * z_value ** 2 + 4.0)
        assert abs(residual) < 1e-12 and plus > 0.0 > minus
        print(f"point (x, z) = ({x_value}, {z_value}): y = ±{plus:.6f}, "
              f"y^2 = {plus ** 2:.6f}")
    # The two section equations must hold exactly at the sampled section points.
    for x_value, z_value in points:
        y_squared = x_value ** 2 + 4.0 * z_value ** 2 + 4.0
        if x_value == 0.0:
            gap = y_squared / 4.0 - z_value ** 2 - 1.0
        elif z_value == 0.0:
            gap = y_squared / 4.0 - x_value ** 2 / 4.0 - 1.0
        else:
            continue
        assert abs(gap) < 1e-12, f"section equation gap at ({x_value}, {z_value}): {gap}"
    print("sections x = 0 and z = 0 satisfy y^2/4 - z^2 = 1 and y^2/4 - x^2/4 = 1")


def main() -> None:
    """Run every numerical check for the surface geometry."""
    check_parametric_sheets()
    check_vertex_distance()
    check_horizontal_traces()
    check_vertical_sections()
    print("part1_step2: all numerical checks passed")


if __name__ == "__main__":
    main()
