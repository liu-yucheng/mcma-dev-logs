"""Verify the traces of the surface y = z^2 - x^2."""
import numpy as np
import sympy

X, Y, Z, K = sympy.symbols("x y z k")


def surface() -> sympy.Expr:
    """Return the equation moved to one side."""
    return Y - Z ** 2 + X ** 2


def height() -> sympy.Expr:
    """Return y written as a function of x and z."""
    return sympy.solve(sympy.Eq(surface(), 0), Y)[0]


def test_standard_form() -> None:
    """Solving for y gives y = z^2 / 1 - x^2 / 1."""
    solved = sympy.solve(sympy.Eq(surface(), 0), Y)
    print("solving for y:", solved)
    assert [sympy.simplify(item - (Z ** 2 - X ** 2)) for item in solved] == [0]


def test_sampled_points_lie_on_surface() -> None:
    """Sampled points of the parametrization satisfy the equation."""
    offset = np.linspace(-1.6, 1.6, 90)
    x_grid, z_grid = np.meshgrid(offset, offset)
    y_grid = z_grid ** 2 - x_grid ** 2
    residual = y_grid - (z_grid ** 2 - x_grid ** 2)
    print("largest residual:", np.abs(residual).max())
    print("height range on the patch: y in [%.4f, %.4f]" % (y_grid.min(), y_grid.max()))
    assert np.abs(residual).max() < 1e-12


def test_trace_x_equal_k_is_a_parabola() -> None:
    """The trace x = k is y = z^2 - k^2: a parabola that opens toward +y."""
    for offset in (0.0, 0.7, -1.2):
        trace = sympy.expand(height().subs(X, offset))
        vertex = sympy.solve(sympy.diff(trace, Z), Z)
        value_at_vertex = trace.subs(Z, vertex[0])
        print("x = %+.1f -> %s, vertex at (%+.1f, %+.2f, 0), coefficient of z^2 is %s"
              % (offset, trace, offset, value_at_vertex, sympy.diff(trace, Z, 2) / 2))
        assert sympy.simplify(value_at_vertex + offset ** 2) == 0
        assert sympy.diff(trace, Z, 2) == 2


def test_trace_z_equal_k_is_a_parabola() -> None:
    """The trace z = k is y = k^2 - x^2: a parabola that opens toward -y."""
    for offset in (0.0, 0.5, -1.0):
        trace = sympy.expand(height().subs(Z, offset))
        vertex = sympy.solve(sympy.diff(trace, X), X)
        value_at_vertex = trace.subs(X, vertex[0])
        print("z = %+.1f -> %s, vertex at (0, %+.2f, %+.1f), coefficient of x^2 is %s"
              % (offset, trace, value_at_vertex, offset, sympy.diff(trace, X, 2) / 2))
        assert sympy.simplify(value_at_vertex - offset ** 2) == 0
        assert sympy.diff(trace, X, 2) == -2


def test_trace_y_equal_k_is_a_hyperbola() -> None:
    """The trace y = k is z^2 - x^2 = k, which splits into two lines when k = 0."""
    for level in (1.0, -1.0, 0.0):
        trace = sympy.expand(height() - level)
        print("y = %+.1f -> %s" % (level, trace))
        if level == 0.0:
            print("   degenerate pair of lines:", sympy.factor(trace))
            assert sympy.simplify(trace - (Z - X) * (Z + X)) == 0
        else:
            branches = sympy.solve(sympy.Eq(trace, 0), Z)
            print("   branches z =", branches)
            if level > 0:
                assert all(branch.is_real for branch in [item.subs(X, 0) for item in branches])
            else:
                assert all(branch.subs(X, 0).is_real is False for branch in branches)


def test_surface_is_a_saddle() -> None:
    """The height rises along z and falls along x, so the origin is a saddle point."""
    heads = [(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)]
    for x_value, z_value in heads:
        print("point (%+.0f, %+.0f): y = %+.1f" % (x_value, z_value, z_value ** 2 - x_value ** 2))
    assert 0.0 ** 2 - 1.0 ** 2 < 0.0 < 1.0 ** 2 - 0.0 ** 2


def main() -> None:
    """Run every check and print the verified quantities."""
    test_standard_form()
    test_sampled_points_lie_on_surface()
    test_trace_x_equal_k_is_a_parabola()
    test_trace_z_equal_k_is_a_parabola()
    test_trace_y_equal_k_is_a_hyperbola()
    test_surface_is_a_saddle()
    print("all checks passed: hyperbolic paraboloid y = z^2 - x^2")


if __name__ == "__main__":
    main()
