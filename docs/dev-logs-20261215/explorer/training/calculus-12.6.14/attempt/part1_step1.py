"""Verify the standard form and trace classification exactly with SymPy."""

import sympy as sp


def main() -> None:
    """Check the algebra of the surface and its trace families."""
    x, y, z = sp.symbols("x y z", real=True)
    surface = 25 * x**2 + 4 * y**2 + z**2 - 100
    standard = x**2 / 4 + y**2 / 25 + z**2 / 100 - 1

    assert sp.simplify(surface / 100 - standard) == 0

    z_trace = sp.simplify(surface.subs(z, 0) / 100)
    y_trace = sp.simplify(surface.subs(y, 0) / 100)
    x_trace = sp.simplify(surface.subs(x, 0) / 100)
    assert sp.simplify(z_trace - (x**2 / 4 + y**2 / 25 - 1)) == 0
    assert sp.simplify(y_trace - (x**2 / 4 + z**2 / 100 - 1)) == 0
    assert sp.simplify(x_trace - (y**2 / 25 + z**2 / 100 - 1)) == 0

    c = sp.symbols("c", real=True)
    plane_trace = sp.simplify((surface + 100).subs(z, c) / 100)
    scale = sp.simplify(1 - c**2 / 100)
    assert sp.simplify(plane_trace - (x**2 / 4 + y**2 / 25 + c**2 / 100)) == 0

    variable_map = {"x": x, "y": y, "z": z}
    intercepts = {
        "x": [2, -2],
        "y": [5, -5],
        "z": [10, -10],
    }
    for axis, values in intercepts.items():
        for value in values:
            point = {x: 0, y: 0, z: 0}
            point[variable_map[axis]] = value
            assert surface.subs(point) == 0

    quadratic_form = sp.Matrix(
        [[sp.Rational(25, 100), 0, 0], [0, sp.Rational(4, 100), 0], [0, 0, sp.Rational(1, 100)]]
    )
    eigenvalues = list(quadratic_form.eigenvals())
    assert all(value > 0 for value in eigenvalues)

    print("standard form:", standard, "= 0")
    print("degree-2 coefficient eigenvalues:", eigenvalues)
    print("coordinate traces:")
    print("  z = 0:", z_trace, "= 0  (ellipse)")
    print("  y = 0:", y_trace, "= 0  (ellipse)")
    print("  x = 0:", x_trace, "= 0  (ellipse)")
    print("plane z = c trace factor:", scale)
    print("classification: ellipsoid, center (0, 0, 0), semiaxes 2, 5, 10")


if __name__ == "__main__":
    main()
