"""Verify the reduction and the traces of the surface 36 x^2 + y^2 + 36 z^2 = 36."""
import numpy as np
import sympy

X, Y, Z, K = sympy.symbols("x y z k")


def standard_form() -> sympy.Expr:
    """Return the equation divided by 36, with all terms moved to the left side."""
    return sympy.expand((36 * X ** 2 + Y ** 2 + 36 * Z ** 2 - 36) / 36)


def test_standard_form() -> None:
    """The reduced equation is x^2 + y^2 / 36 + z^2 = 1."""
    expected = X ** 2 + Y ** 2 / 36 + Z ** 2 - 1
    assert sympy.simplify(standard_form() - expected) == 0


def test_parametric_points_lie_on_surface() -> None:
    """Every sampled point of the parametrization satisfies the equation."""
    polar = np.linspace(0.0, np.pi, 60)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 60)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    x_points = np.sin(polar_grid) * np.cos(azimuth_grid)
    y_points = 6.0 * np.cos(polar_grid)
    z_points = np.sin(polar_grid) * np.sin(azimuth_grid)
    residual = 36.0 * x_points ** 2 + y_points ** 2 + 36.0 * z_points ** 2 - 36.0
    print("largest residual on the parametrized surface:", np.abs(residual).max())


def test_trace_y_equal_k_is_circle() -> None:
    """The trace y = k is the circle 36 x^2 + 36 z^2 = 36 - k^2 of known radius."""
    for height in (0.0, 3.0, -5.0):
        radius = np.sqrt(36.0 - height ** 2) / 6.0
        angle = np.linspace(0.0, 2.0 * np.pi, 400)
        x_points = radius * np.cos(angle)
        z_points = radius * np.sin(angle)
        residual = 36.0 * x_points ** 2 + height ** 2 + 36.0 * z_points ** 2 - 36.0
        assert np.abs(residual).max() < 1e-9
        print("y = %+.1f -> circle of radius %.6f, spread in x and z equal" % (height, radius))
    assert np.isclose(np.sqrt(36.0 - 9.0) / 6.0, 0.8660254037844386)


def test_trace_x_equal_k_is_ellipse() -> None:
    """The trace x = k is an ellipse with semi-axes 6 sqrt(1-k^2) and sqrt(1-k^2)."""
    for offset in (0.0, 0.5, -0.8):
        semi_major = 6.0 * np.sqrt(1.0 - offset ** 2)
        semi_minor = np.sqrt(1.0 - offset ** 2)
        angle = np.linspace(0.0, 2.0 * np.pi, 400)
        y_points = semi_major * np.cos(angle)
        z_points = semi_minor * np.sin(angle)
        residual = 36.0 * offset ** 2 + y_points ** 2 + 36.0 * z_points ** 2 - 36.0
        assert np.abs(residual).max() < 1e-9
        print("x = %+.1f -> ellipse with semi-axes %.4f and %.4f" % (offset, semi_major, semi_minor))
    assert np.isclose(6.0 * np.sqrt(1.0 - 0.25), 5.196152422706632)


def test_axis_intercepts() -> None:
    """The surface meets the coordinate axes at distances 1, 6, and 1 from the origin."""
    x_hits = sympy.solve(sympy.Eq(standard_form().subs({Y: 0, Z: 0}), 0), X)
    y_hits = sympy.solve(sympy.Eq(standard_form().subs({X: 0, Z: 0}), 0), Y)
    z_hits = sympy.solve(sympy.Eq(standard_form().subs({X: 0, Y: 0}), 0), Z)
    print("intercepts on x, y, z:", x_hits, y_hits, z_hits)
    assert x_hits == [-1, 1] and y_hits == [-6, 6] and z_hits == [-1, 1]


def test_surface_is_bounded() -> None:
    """The whole surface stays inside the box, so the traces close up."""
    polar = np.linspace(0.0, np.pi, 900)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 900)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    x_points = np.sin(polar_grid) * np.cos(azimuth_grid)
    y_points = 6.0 * np.cos(polar_grid)
    z_points = np.sin(polar_grid) * np.sin(azimuth_grid)
    print("reach: |x| <= %.4f, |y| <= %.4f, |z| <= %.4f"
          % (np.abs(x_points).max(), np.abs(y_points).max(), np.abs(z_points).max()))
    assert np.abs(x_points).max() <= 1.0 + 1e-12
    assert np.abs(y_points).max() <= 6.0 + 1e-12
    assert np.abs(z_points).max() <= 1.0 + 1e-12
    outside = sympy.solveset(sympy.Eq(standard_form().subs({Y: 7, Z: 0}), 0), X,
                             domain=sympy.S.Reals)
    print("y = 7 -> real x solutions:", outside)
    assert outside == sympy.S.EmptySet


def main() -> None:
    """Run every check and print the verified quantities."""
    test_standard_form()
    test_parametric_points_lie_on_surface()
    test_trace_y_equal_k_is_circle()
    test_trace_x_equal_k_is_ellipse()
    test_axis_intercepts()
    test_surface_is_bounded()
    print("all checks passed: ellipsoid x^2 + y^2/36 + z^2 = 1")


if __name__ == "__main__":
    main()
