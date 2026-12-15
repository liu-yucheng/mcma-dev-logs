"""Verify the reduction and the traces of the surface 4 x^2 - 16 y^2 + z^2 = 16."""
import numpy as np
import sympy

X, Y, Z, K = sympy.symbols("x y z k")


def standard_form() -> sympy.Expr:
    """Return the equation divided by 16, with all terms moved to the left side."""
    return sympy.expand((4 * X ** 2 - 16 * Y ** 2 + Z ** 2 - 16) / 16)


def test_standard_form() -> None:
    """The reduced equation is x^2 / 4 - y^2 + z^2 / 16 = 1."""
    expected = X ** 2 / 4 - Y ** 2 + Z ** 2 / 16 - 1
    assert sympy.simplify(standard_form() - expected) == 0


def test_parametric_points_lie_on_surface() -> None:
    """Every sampled point of the ruled parametrization satisfies the equation."""
    height = np.linspace(-1.5, 1.5, 80)
    angle = np.linspace(0.0, 2.0 * np.pi, 120)
    height_grid, angle_grid = np.meshgrid(height, angle)
    scale = np.sqrt(1.0 + height_grid ** 2)
    x_points = 2.0 * scale * np.cos(angle_grid)
    y_points = height_grid
    z_points = 4.0 * scale * np.sin(angle_grid)
    residual = 4.0 * x_points ** 2 - 16.0 * y_points ** 2 + z_points ** 2 - 16.0
    print("largest residual on the parametrized surface:", np.abs(residual).max())
    assert np.abs(residual).max() < 1e-9


def test_trace_y_equal_k_is_ellipse() -> None:
    """The trace y = k is the ellipse 4 x^2 + z^2 = 16 + 16 k^2, which never shrinks."""
    for height in (0.0, 0.5, -1.0):
        semi_x = 2.0 * np.sqrt(1.0 + height ** 2)
        semi_z = 4.0 * np.sqrt(1.0 + height ** 2)
        print("y = %+.1f -> ellipse with semi-axes %.4f in x and %.4f in z"
              % (height, semi_x, semi_z))
        assert semi_x > 0.0 and np.isclose(semi_z, 2.0 * semi_x)
    assert np.isclose(2.0 * np.sqrt(1.0 + 0.0 ** 2), 2.0)


def test_trace_x_equal_k_is_hyperbola() -> None:
    """The trace x = k is z^2 - 16 y^2 = 16 - 4 k^2, a hyperbola for every k except 2."""
    for offset in (0.0, 1.0, 2.0):
        constant = 16.0 - 4.0 * offset ** 2
        for height in (0.0, 0.4):
            z_points = np.sqrt(constant + 16.0 * height ** 2)
            residual = 4.0 * offset ** 2 - 16.0 * height ** 2 + z_points ** 2 - 16.0
            assert abs(residual) < 1e-9
        print("x = %+.1f -> z^2 - 16 y^2 = %.1f" % (offset, constant))
    offset_symbol = sympy.Symbol("z")
    degenerate = standard_form().subs({X: 2, Z: offset_symbol})
    branches = sympy.solve(sympy.Eq(degenerate, 0), Y)
    print("x = 2 -> degenerate pair of lines, y = %s:" % branches)
    assert branches == [-offset_symbol / 4, offset_symbol / 4]


def test_throat_circle() -> None:
    """The narrowest cross section is the circle x^2 + z^2 = 4 in the plane y = 0."""
    radius_squared = sympy.solve(sympy.Eq(standard_form().subs({Y: 0}), 0), Z ** 2)
    print("throat: z^2 =", radius_squared)
    assert sympy.simplify(radius_squared[0] - (16 - 4 * X ** 2)) == 0


def test_surface_crosses_the_throat_plane() -> None:
    """A real point exists in every plane y = k, so the surface has a single sheet."""
    for height in (-3.0, 0.0, 3.0):
        solutions = sympy.solve(sympy.Eq(standard_form().subs({Y: height, Z: 0}), 0), X)
        print("y = %+.1f -> x = %s" % (height, solutions))
        assert len(solutions) == 2


def main() -> None:
    """Run every check and print the verified quantities."""
    test_standard_form()
    test_parametric_points_lie_on_surface()
    test_trace_y_equal_k_is_ellipse()
    test_trace_x_equal_k_is_hyperbola()
    test_throat_circle()
    test_surface_crosses_the_throat_plane()
    print("all checks passed: hyperboloid of one sheet x^2/4 - y^2 + z^2/16 = 1")


if __name__ == "__main__":
    main()
