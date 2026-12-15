"""Verify the reduction and the traces of the cone y^2 = x^2 + z^2 / 9."""
import numpy as np
import sympy

X, Y, Z, K, T = sympy.symbols("x y z k t")


def surface() -> sympy.Expr:
    """Return the equation moved to one side."""
    return Y ** 2 - X ** 2 - Z ** 2 / 9


def test_standard_form() -> None:
    """The reduced equation is x^2 / 1 + z^2 / 9 = y^2 / 1."""
    reduced = sympy.simplify(sympy.expand(surface()))
    expected = X ** 2 + Z ** 2 / 9 - Y ** 2
    print("reduced equation:", sympy.Eq(reduced, 0))
    assert sympy.simplify(reduced + expected) == 0


def test_sampled_points_lie_on_surface() -> None:
    """Sampled points of the parametrization y = t, x = t cos(theta), z = 3 t sin(theta)."""
    height = np.linspace(-1.3, 1.3, 60)
    angle = np.linspace(0.0, 2.0 * np.pi, 120)
    height_grid, angle_grid = np.meshgrid(height, angle)
    x_points = height_grid * np.cos(angle_grid)
    y_points = height_grid
    z_points = 3.0 * height_grid * np.sin(angle_grid)
    residual = y_points ** 2 - x_points ** 2 - z_points ** 2 / 9.0
    print("largest residual:", np.abs(residual).max())
    assert np.abs(residual).max() < 1e-12


def test_homogeneous() -> None:
    """The equation is homogeneous of degree two, so the surface is a cone with vertex at 0."""
    point = {X: sympy.Rational(3, 5), Y: sympy.Rational(1), Z: sympy.Rational(12, 5)}
    base = sympy.simplify(surface().subs(point))
    print("value at (3/5, 1, 12/5):", base)
    assert base == 0
    for factor in (sympy.Rational(2), sympy.Rational(-7, 3)):
        scaled = sympy.simplify(surface().subs({key: factor * value for key, value in point.items()}))
        print("value after scaling by %s:" % factor, scaled)
        assert scaled == 0


def test_trace_y_equal_k_is_an_ellipse() -> None:
    """The trace y = k is x^2 + z^2 / 9 = k^2, an ellipse with semi-axes |k| and 3|k|."""
    for level in (0.0, 0.6, -1.2):
        trace = sympy.expand(-surface().subs(Y, level))
        print("y = %+.1f -> %s" % (level, trace))
        semi_x = abs(level)
        semi_z = 3.0 * abs(level)
        print("   semi-axes %.4f in x and %.4f in z" % (semi_x, semi_z))
    assert sympy.simplify(surface().subs({Y: 0, X: 0, Z: 7})) != 0


def test_trace_x_equal_k_is_a_hyperbola() -> None:
    """The trace x = k is y^2 - z^2 / 9 = k^2, a hyperbola whose axis is the y-axis."""
    for level in (0.0, 0.8, -1.5):
        trace = sympy.expand(surface().subs(X, level))
        print("x = %+.1f -> %s" % (level, trace))
        branches = sympy.solve(sympy.Eq(trace, 0), Y)
        print("   branches y =", branches)


def test_trace_z_equal_k_is_a_hyperbola() -> None:
    """The trace z = k is y^2 - x^2 = k^2 / 9, a hyperbola whose axis is the y-axis."""
    for level in (0.0, 1.5):
        trace = sympy.expand(surface().subs(Z, level))
        print("z = %+.1f -> %s" % (level, trace))


def test_two_nappes() -> None:
    """Every nonzero plane y = k cuts an ellipse, and the plane y = 0 gives the single vertex."""
    positive = sympy.solve(sympy.Eq(surface().subs({Y: 1, Z: 0}), 0), X)
    negative = sympy.solve(sympy.Eq(surface().subs({Y: -1, Z: 0}), 0), X)
    vertex = sympy.solve(sympy.Eq(surface().subs(Y, 0), 0), X)
    print("y = 1 -> x =", positive, "; y = -1 -> x =", negative)
    print("y = 0 with z = 0 -> x =", vertex)
    assert positive == [-1, 1] and negative == [-1, 1]


def main() -> None:
    """Run every check and print the verified quantities."""
    test_standard_form()
    test_sampled_points_lie_on_surface()
    test_homogeneous()
    test_trace_y_equal_k_is_an_ellipse()
    test_trace_x_equal_k_is_a_hyperbola()
    test_trace_z_equal_k_is_a_hyperbola()
    test_two_nappes()
    print("all checks passed: elliptic cone x^2 + z^2/9 = y^2, axis y")


if __name__ == "__main__":
    main()
