"""Verify the reduction and classification of x^2 + 2y - 2z^2 = 0.

The script uses SymPy for exact algebra and NumPy for independent numerical checks.
"""

import numpy as np
import sympy as sp


def symbolic_check():
    """Reduce the equation exactly and test the trace classification."""
    x, y, z = sp.symbols("x y z", real=True)
    original = x**2 + 2 * y - 2 * z**2
    solved = sp.solve(sp.Eq(original, 0), y)[0]
    expected = z**2 - x**2 / 2
    assert sp.simplify(solved - expected) == 0

    standard = sp.Eq(y, z**2 / sp.Integer(1) ** 2 - x**2 / (sp.sqrt(2)) ** 2)
    residual = sp.simplify(original.subs(y, standard.rhs))
    assert residual == 0

    trace_z0 = sp.simplify(expected.subs(z, 0))
    trace_x0 = sp.simplify(expected.subs(x, 0))
    assert trace_z0 == -x**2 / 2
    assert trace_x0 == z**2

    trace_y0 = sp.solve(sp.Eq(expected, 0), z)
    expected_y0 = {-x / sp.sqrt(2), x / sp.sqrt(2)}
    assert len(trace_y0) == 2
    assert all(any(sp.simplify(sol - item) == 0 for item in expected_y0)
               for sol in trace_y0)

    y_level = sp.symbols("k", real=True)
    level_equation = sp.Eq(z**2 - x**2 / 2, y_level)
    assert sp.simplify(level_equation.lhs - level_equation.rhs).subs(y_level, 3) == (
        z**2 - x**2 / 2 - 3
    )

    quadratic_form = sp.Matrix([[sp.Rational(-1, 2), 0], [0, 1]])
    eigenvalues = quadratic_form.eigenvals()
    assert set(eigenvalues) == {sp.Rational(-1, 2), sp.Integer(1)}
    assert quadratic_form.det() == -sp.Rational(1, 2)

    print("Exact reduced equation: y =", solved)
    print("Standard form: y/1 = z^2/1^2 - x^2/(sqrt(2))^2")
    print("Traces: x = 0 gives y = z^2; z = 0 gives y = -x^2/2.")
    print("Horizontal trace y = 0: z = +/- x/sqrt(2).")
    print("Quadratic eigenvalues:", sorted(eigenvalues, key=str))
    print("Determinant of (x, z) quadratic form:", quadratic_form.det())


def numerical_check():
    """Sample the surface and confirm the defining equation and saddle signs."""
    rng = np.random.default_rng(20261215)
    x_values = rng.uniform(-2.0, 2.0, 20000)
    z_values = rng.uniform(-1.7, 1.7, 20000)
    y_values = z_values**2 - x_values**2 / 2.0
    residual = x_values**2 + 2.0 * y_values - 2.0 * z_values**2
    assert np.max(np.abs(residual)) < 1e-12

    point = (0.8, 0.6**2 - 0.8**2 / 2.0, 0.6)
    point_residual = point[0] ** 2 + 2.0 * point[1] - 2.0 * point[2] ** 2
    assert abs(point_residual) < 1e-15

    x_direction = np.linspace(0.0, 1.0, 101)
    z_direction = np.linspace(0.0, 1.0, 101)
    y_on_x_axis = -(x_direction**2) / 2.0
    y_on_z_axis = z_direction**2
    assert np.all(np.diff(y_on_x_axis) <= 0.0)
    assert np.all(np.diff(y_on_z_axis) >= 0.0)

    line_x = np.linspace(-2.0, 2.0, 201)
    for sign in (-1.0, 1.0):
        line_z = sign * line_x / np.sqrt(2.0)
        line_residual = line_x**2 + 2.0 * 0.0 - 2.0 * line_z**2
        assert np.max(np.abs(line_residual)) < 1e-12
    vertex_is_minimum_along_x = y_on_x_axis[0] > y_on_x_axis[-1]
    vertex_is_maximum_along_z = y_on_z_axis[0] < y_on_z_axis[-1]
    assert vertex_is_minimum_along_x and vertex_is_maximum_along_z

    print("Maximum sampled residual:", np.max(np.abs(residual)))
    print("Maximum y = 0 line residual:", float(np.max(np.abs(line_residual))))
    print("Residual at (0.8, 0.04, 0.6):", point_residual)
    print("Along z = 0, y = -x^2/2 decreases away from the origin.")
    print("Along x = 0, y = z^2 increases away from the origin.")
    print("The vertex is a saddle point.")


if __name__ == "__main__":
    symbolic_check()
    numerical_check()
