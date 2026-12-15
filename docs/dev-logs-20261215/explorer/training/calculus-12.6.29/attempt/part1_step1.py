"""Symbolic reduction and classification of the given quadric surface.

The script reduces y^2 = x^2 + (1/9) z^2 to a standard form.
It also classifies the quadratic form and lists the coordinate traces.
"""

import sympy as sp


def main() -> None:
    """Reduce the equation and print the classification evidence."""
    x, y, z = sp.symbols("x y z", real=True)
    equation = sp.Eq(y**2, x**2 + sp.Rational(1, 9) * z**2)

    # Move every term to the left side and complete the square.
    residual = sp.expand(y**2 - x**2 - sp.Rational(1, 9) * z**2)
    quadratic_form = sp.diag(1, -1, -sp.Rational(1, 9))
    eigenvalues = quadratic_form.eigenvals()
    positive = sum(multiplicity for value, multiplicity in eigenvalues.items() if value > 0)
    negative = sum(multiplicity for value, multiplicity in eigenvalues.items() if value < 0)

    # Standard form: y^2 / 1^2 = x^2 / 1^2 + z^2 / 3^2.
    standard_left = y**2 / 1**2
    standard_right = x**2 / 1**2 + z**2 / 3**2
    standard_gap = sp.simplify((standard_left - standard_right) - residual)
    assert standard_gap == 0, "the standard form must be equivalent to the statement"
    assert residual.subs({x: 0, y: 0, z: 0}) == 0, "the surface passes through the origin"
    assert residual.subs({x: 2, y: 0, z: 0}) == -4, "x = 2 must lie outside the cone"
    assert residual.subs({x: 0, y: 3, z: 9}) == 0, "the point (0, 3, 9) lies on the cone"

    print("equation:", equation)
    print("left side F(x, y, z):", residual)
    print("quadratic form eigenvalues:", eigenvalues)
    print("positive / negative index:", positive, negative)
    print("standard form: y^2 / 1^2 = x^2 / 1^2 + z^2 / 3^2")
    print("equivalence gap:", standard_gap)

    for name, substitution in (("y = 0", {y: 0}), ("y = 1", {y: 1}),
                              ("y = -1", {y: -1}), ("x = 0", {x: 0}),
                              ("x = 1", {x: 1}), ("z = 0", {z: 0}),
                              ("z = 3", {z: 3})):
        trace = sp.simplify(residual.subs(substitution))
        print("trace at %s: %s = 0" % (name, trace))

    # Single-sheet or two-sheet test: the signature (1, 2) with zero constant term
    # gives a cone. The cross section at y = k is an ellipse with semiaxes 1 and 3.
    assert (positive, negative) == (1, 2), "signature mismatch for a cone"
    cross_section = sp.expand(residual.subs(y, 1))
    assert cross_section == 1 - x**2 - z**2 / 9, "the section y = 1 must be an ellipse"
    print("classification: elliptic cone with axis the y-axis, semiaxes 1 in x and 3 in z")


if __name__ == "__main__":
    main()
