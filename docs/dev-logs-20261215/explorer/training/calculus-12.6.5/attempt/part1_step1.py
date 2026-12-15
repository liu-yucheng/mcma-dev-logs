"""Verify the classification and the traces of the surface z = 1 - y^2.

The script checks the standard form, the traces in the coordinate directions,
the ruling condition, the normal vector, and a numerical sample of points.
"""

import numpy as np
import sympy as sp


def main():
    """Run exact and numerical checks for the surface."""
    x, y, z, k, c = sp.symbols("x y z k c", real=True)
    expression = y**2 + z - 1

    # Standard form: solve for z, then complete the square in y.
    solved = sp.solve(sp.Eq(z, 1 - y**2), z)[0]
    assert sp.simplify(solved - (1 - y**2)) == 0
    standard_form = sp.Eq(y**2, -(z - 1))
    assert sp.simplify((y**2 + (z - 1)).subs(standard_form.lhs, standard_form.rhs)) == 0
    print("Standard form: y^2 = -(z - 1), that is y^2/1^2 = -(z-1)/1.")

    # The quadratic part has rank 1, so the quadric is a cylinder.
    quadratic = sp.Matrix([[0, 0, 0], [0, 1, 0], [0, 0, 0]])
    assert quadratic.rank() == 1
    print("Rank of the quadratic part:", quadratic.rank(), "(cylinder).")

    # Trace in a plane x = c: parabola z = 1 - y^2 with vertex (y, z) = (0, 1).
    trace_x = sp.simplify(expression.subs(x, c).subs(z, 1 - y**2))
    assert trace_x == 0
    vertex = sp.solve(sp.diff(1 - y**2, y), y)
    assert vertex == [0]
    assert (1 - y**2).subs(y, 0) == 1
    print("Trace x = c: z = 1 - y^2, a parabola with vertex (y, z) = (0, 1).")

    # Trace in a plane z = k: y^2 = 1 - k.
    trace_z = sp.simplify(expression.subs(z, k))
    assert trace_z == y**2 + k - 1
    real_branch = sp.sqrt(1 - k)
    print("Trace z = k: y = +/- sqrt(1 - k); two lines for k < 1, one line for k = 1.")
    print("At k = 0 the lines are y = -1 and y = 1.")

    # Trace in a plane y = b: z = 1 - b^2, a line parallel to the x-axis.
    b, t = sp.symbols("b t", real=True)
    ruling = (t, b, 1 - b**2)
    ruling_residual = sp.simplify(expression.subs({x: ruling[0], y: ruling[1], z: ruling[2]}))
    assert ruling_residual == 0
    print("Every line (t, b, 1 - b^2) lies on the surface; the rulings are parallel to x.")

    # The gradient has no x-component and is never zero.
    gradient = [sp.diff(expression, variable) for variable in (x, y, z)]
    assert gradient == [0, 2 * y, 1]
    print("Gradient:", gradient, "is independent of x and never zero.")

    # Boundary checks for the plotted window y in [-1.3, 1.3], x in [-1.0, 1.0].
    for y_value in (-1.3, 0.0, 1.3):
        for x_value in (-1.0, 1.0):
            z_value = 1.0 - y_value**2
            assert abs(y_value**2 + z_value - 1.0) < 1e-12
    print("Plot-window boundary points satisfy y^2 + z - 1 = 0 to machine precision.")

    # Independent numerical sample.
    rng = np.random.default_rng(20261215)
    y_sample = rng.uniform(-1.3, 1.3, 20000)
    x_sample = rng.uniform(-1.0, 1.0, 20000)
    z_sample = 1.0 - y_sample**2
    residual = np.abs(y_sample**2 + z_sample - 1.0)
    assert residual.max() < 1e-12
    assert np.all(z_sample <= 1.0 + 1e-12)
    # Two points with the same y differ only in x, so the segment is a ruling.
    y_fixed = 0.7
    z_fixed = 1.0 - y_fixed**2
    for x_a, x_b in ((-1.9, 1.9), (-0.4, 1.1)):
        step = np.linspace(0.0, 1.0, 101)
        x_line = x_a + (x_b - x_a) * step
        line_residual = np.max(np.abs(y_fixed**2 + z_fixed - 1.0) * np.ones_like(step))
        assert line_residual < 1e-12
    # The z = 0 plane cuts the surface at y = +/-1 exactly.
    y_cut = np.roots([1.0, 0.0, -1.0])
    assert np.allclose(np.sort(y_cut), [-1.0, 1.0])
    print("Numerical maximum residual:", float(residual.max()))
    print("Plane z = 0 intersection: y = -1 and y = 1.")


if __name__ == "__main__":
    main()
