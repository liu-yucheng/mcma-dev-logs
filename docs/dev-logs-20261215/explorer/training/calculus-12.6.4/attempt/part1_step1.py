"""Symbolic classification of the surface 4*x^2 + y^2 = 4."""

import sympy as sp


def main() -> None:
    """Check the standard form, the free variable, and a parametrization."""
    x, y, z = sp.symbols("x y z", real=True)
    angle, height = sp.symbols("u v", real=True)
    expression = 4 * x**2 + y**2 - 4

    divided = sp.simplify(expression / 4)
    expected = x**2 + y**2 / 4 - 1
    assert sp.simplify(divided - expected) == 0

    assert sp.diff(expression, z) == 0

    factored_as_ellipse = x**2 / sp.Integer(1) ** 2 + y**2 / sp.Integer(2) ** 2 - 1
    assert sp.simplify(divided - factored_as_ellipse) == 0

    parametrization = expression.subs({x: sp.cos(angle), y: 2 * sp.sin(angle), z: height})
    assert sp.simplify(parametrization) == 0

    quadratic_matrix = sp.diag(4, 1, 0)
    eigenvalues = quadratic_matrix.eigenvals()
    assert eigenvalues == {sp.Integer(4): 1, sp.Integer(1): 1, sp.Integer(0): 1}

    solved_for_y = sp.solve(sp.Eq(expression, 0), y)
    expected_y = [-2 * sp.sqrt(1 - x**2), 2 * sp.sqrt(1 - x**2)]
    assert all(sp.simplify(a - b) == 0 for a, b in zip(solved_for_y, expected_y))

    print("Free variable: z; partial derivative with respect to z is", sp.diff(expression, z))
    print("Standard form:", sp.Eq(factored_as_ellipse, 0))
    print("Semiaxes in the xy-plane: a = 1 along x, b = 2 along y")
    print("Parametrization: (x, y, z) = (cos u, 2 sin u, v)")
    print("Quadratic-form eigenvalues:", eigenvalues)
    print("Traces at fixed z are the same ellipse.")
    print("y = +/-", 2 * sp.sqrt(1 - x**2), "for x = fixed.")


if __name__ == "__main__":
    main()
