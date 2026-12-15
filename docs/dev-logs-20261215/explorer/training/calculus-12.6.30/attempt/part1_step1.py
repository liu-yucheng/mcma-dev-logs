"""Verify the standard form, vertex, traces, and classification with exact algebra."""

import sympy as sp


def verify_standard_form() -> dict[str, sp.Expr]:
    """Return exact quantities and assert every algebraic identity for the surface."""
    x, y, z = sp.symbols("x y z", real=True)
    k = sp.symbols("k", positive=True)

    original = 4 * x**2 - y + 2 * z**2
    solved_for_y = sp.solve(sp.Eq(original, 0), y)[0]
    standard_right = x**2 / (sp.Rational(1, 2) ** 2) + z**2 / (1 / sp.sqrt(2)) ** 2
    assert sp.simplify(solved_for_y - standard_right) == 0
    assert sp.simplify(original.subs(y, standard_right)) == 0

    # The transverse quadratic form in (x, z) is positive definite because both
    # eigenvalues are positive. Zero y is the minimal height, and it occurs only
    # at (x, z) = (0, 0), so the vertex is the origin.
    transverse = sp.Matrix([[4, 0], [0, 2]])
    eigenvalues = transverse.eigenvals()
    assert eigenvalues == {sp.Integer(4): 1, sp.Integer(2): 1}
    assert transverse.is_positive_definite is True
    level_zero = sp.Poly(4 * x**2 + 2 * z**2, x, z)
    assert level_zero.coeff_monomial(x**2) == 4
    assert level_zero.coeff_monomial(z**2) == 2
    assert level_zero.coeff_monomial(x * z) == 0
    assert level_zero.eval({x: 0, z: 0}) == 0

    # A horizontal trace at height k > 0 is an ellipse. This identity also gives
    # the exact semiaxes: a = sqrt(k)/2 along x and b = sqrt(k/2) along z.
    ellipse_left = sp.expand((4 * x**2 + 2 * z**2).subs(y, k) / k)
    ellipse_right = sp.expand((x**2 / (k / 4) + z**2 / (k / 2)))
    assert sp.simplify(ellipse_left - ellipse_right) == 0

    # The coordinate-plane traces are parabolas that open toward positive y.
    assert sp.simplify(standard_right.subs(z, 0) - 4 * x**2) == 0
    assert sp.simplify(standard_right.subs(x, 0) - 2 * z**2) == 0

    return {
        "original": original,
        "solved_for_y": solved_for_y,
        "standard_right": standard_right,
        "eigenvalues": sp.Matrix([4, 2]),
    }


def main() -> None:
    """Print the exact checks and the classification."""
    result = verify_standard_form()
    print("original: 4*x^2 - y + 2*z^2 = 0")
    print("solved for y:", result["solved_for_y"])
    print("standard right side:", result["standard_right"])
    print("transverse eigenvalues: 4 and 2 (both positive)")
    print("horizontal trace at y = k > 0: x^2/(k/4) + z^2/(k/2) = 1")
    print("semiaxes: a = sqrt(k)/2 (x), b = sqrt(k/2) (z)")
    print("vertex: (0, 0, 0); axis: y; opening: positive y")
    print("classification: elliptic paraboloid")
    print("status: all exact checks passed")


if __name__ == "__main__":
    main()
