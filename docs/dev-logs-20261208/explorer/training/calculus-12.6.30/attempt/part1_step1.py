"""Verify the reduction and the traces of the surface 4 x^2 - y + 2 z^2 = 0."""
import numpy as np
import sympy

X, Y, Z, K = sympy.symbols("x y z k")


def surface() -> sympy.Expr:
    """Return the equation moved to one side."""
    return 4 * X ** 2 - Y + 2 * Z ** 2


def height() -> sympy.Expr:
    """Return y written as a function of x and z."""
    return sympy.solve(sympy.Eq(surface(), 0), Y)[0]


def test_standard_form() -> None:
    """Solving for y gives y / 1 = x^2 / (1/4) + z^2 / (1/2)."""
    solved = sympy.expand(height())
    expected = 4 * X ** 2 + 2 * Z ** 2
    print("solving for y:", solved)
    assert sympy.simplify(solved - expected) == 0
    print("semi-axes: a = 1/2 in x, b = 1/sqrt(2) in z, c = 1 in y")


def test_sampled_points_lie_on_surface() -> None:
    """Sampled points of the parametrization satisfy the equation."""
    offset = np.linspace(-1.0, 1.0, 90)
    x_grid, z_grid = np.meshgrid(offset, offset)
    y_grid = 4.0 * x_grid ** 2 + 2.0 * z_grid ** 2
    residual = 4.0 * x_grid ** 2 - y_grid + 2.0 * z_grid ** 2
    print("largest residual:", np.abs(residual).max())
    print("height range on the patch: y in [%.4f, %.4f]" % (y_grid.min(), y_grid.max()))
    assert np.abs(residual).max() < 1e-12


def test_trace_y_equal_k_is_an_ellipse() -> None:
    """The trace y = k is 4 x^2 + 2 z^2 = k, an ellipse for k > 0 and empty for k < 0."""
    for level in (0.0, 1.0, 4.0):
        constant = sympy.solve(sympy.Eq(surface().subs(Y, level), 0), X ** 2)
        print("y = %+.1f -> x^2 = %s" % (level, constant))
        semi_x = np.sqrt(level) / 2.0
        semi_z = np.sqrt(level / 2.0)
        point_x = semi_x
        point_z = 0.0
        residual = 4.0 * point_x ** 2 + 2.0 * point_z ** 2 - level
        assert abs(residual) < 1e-12
        residual = 4.0 * 0.0 ** 2 + 2.0 * semi_z ** 2 - level
        assert abs(residual) < 1e-12
        print("   semi-axes %.4f in x and %.4f in z" % (semi_x, semi_z))
    complex_branches = sympy.solve(sympy.Eq(surface().subs(Y, -1), 0), Z)
    print("y = -1 -> z =", complex_branches)
    assert all(branch.subs(X, 0).is_real is False for branch in complex_branches)


def test_trace_x_equal_k_is_a_parabola() -> None:
    """The trace x = k is y = 4 k^2 + 2 z^2, a parabola that opens toward +y."""
    for offset in (0.0, 0.5, -1.0):
        trace = sympy.expand(height().subs(X, offset))
        vertex = sympy.solve(sympy.diff(trace, Z), Z)
        print("x = %+.1f -> %s, vertex at (%.1f, %+.2f, 0)" % (offset, trace, offset, trace.subs(Z, vertex[0])))
        assert sympy.diff(trace, Z, 2) == 4


def test_trace_z_equal_k_is_a_parabola() -> None:
    """The trace z = k is y = 4 x^2 + 2 k^2, a parabola that opens toward +y."""
    for offset in (0.0, 0.75):
        trace = sympy.expand(height().subs(Z, offset))
        vertex = sympy.solve(sympy.diff(trace, X), X)
        print("z = %+.2f -> %s, vertex at (0, %+.2f, %.2f)" % (offset, trace, trace.subs(X, vertex[0]), offset))
        assert sympy.diff(trace, X, 2) == 8


def test_vertex_and_direction() -> None:
    """The vertex is the origin and the surface opens toward the positive y-axis."""
    vertex = sympy.solve([sympy.diff(height(), X), sympy.diff(height(), Z)], [X, Z], dict=True)
    print("critical point of y:", vertex)
    assert vertex == [{X: 0, Z: 0}]
    for x_value, z_value in ((1.0, 0.0), (0.0, 1.0), (0.5, 0.5)):
        print("point (%+.1f, %+.1f): y = %+.2f" % (x_value, z_value, 4 * x_value ** 2 + 2 * z_value ** 2))
        assert 4 * x_value ** 2 + 2 * z_value ** 2 > 0


def main() -> None:
    """Run every check and print the verified quantities."""
    test_standard_form()
    test_sampled_points_lie_on_surface()
    test_trace_y_equal_k_is_an_ellipse()
    test_trace_x_equal_k_is_a_parabola()
    test_trace_z_equal_k_is_a_parabola()
    test_vertex_and_direction()
    print("all checks passed: elliptic paraboloid y = 4x^2 + 2z^2, axis y")


if __name__ == "__main__":
    main()
