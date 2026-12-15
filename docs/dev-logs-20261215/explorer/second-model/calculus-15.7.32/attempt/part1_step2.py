"""Symbolic verification of the six iterated integrals.

For each of the six orders the script integrates the constant function 1 and
the function x*y*z over the tetrahedron with SymPy, checks that every order
produces the same value, and cross-checks the volume with the determinant
formula (1/6)|det| for a tetrahedron.
"""

import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)
F_VOLUME = sp.Integer(1)
F_MOMENT = X * Y * Z

# (outer_low, outer_high, middle_low, middle_high, inner_low, inner_high,
#  outer_var, middle_var, inner_var)
ORDERS = {
    "dz dy dx": (0, 2, 2 - X, 2, 0, (X + Y - 2) / 2, X, Y, Z),
    "dz dx dy": (0, 2, 2 - Y, 2, 0, (X + Y - 2) / 2, Y, X, Z),
    "dy dz dx": (0, 2, 0, X / 2, 2 - X + 2 * Z, 2, X, Z, Y),
    "dy dx dz": (0, 1, 2 * Z, 2, 2 - X + 2 * Z, 2, Z, X, Y),
    "dx dz dy": (0, 2, 0, Y / 2, 2 - Y + 2 * Z, 2, Y, Z, X),
    "dx dy dz": (0, 1, 2 * Z, 2, 2 - Y + 2 * Z, 2, Z, Y, X),
}


def integrate_order(integrand: sp.Expr, order: tuple) -> sp.Expr:
    """Integrate the integrand in the given order with exact SymPy arithmetic."""
    a, b, c, d, e, g, outer, middle, inner = order
    return sp.integrate(
        sp.integrate(sp.integrate(integrand, (inner, e, g)), (middle, c, d)),
        (outer, a, b),
    )


def main() -> None:
    """Evaluate all six orders for both integrands and verify agreement."""
    print("Volume integrand f = 1:")
    volume_values = {}
    for label, order in ORDERS.items():
        value = sp.simplify(integrate_order(F_VOLUME, order))
        volume_values[label] = value
        print(f"  {label}: {value}")
    assert all(value == sp.Rational(2, 3) for value in volume_values.values())
    print("  all six orders give 2/3.")

    # Independent symbolic check: determinant volume formula.
    a_point = sp.Matrix([2, 0, 0])
    b_point = sp.Matrix([2, 2, 0])
    c_point = sp.Matrix([0, 2, 0])
    d_point = sp.Matrix([2, 2, 1])
    determinant = sp.Matrix.hstack(
        b_point - a_point, c_point - a_point, d_point - a_point
    ).det()
    print(f"  determinant |det| = {abs(determinant)}, volume = |det|/6 = "
          f"{abs(determinant) / 6}")

    print("Moment integrand f = x*y*z:")
    moment_values = {}
    for label, order in ORDERS.items():
        value = sp.simplify(integrate_order(F_MOMENT, order))
        moment_values[label] = value
        print(f"  {label}: {value}")
    expected = sp.Rational(19, 45)
    assert all(value == expected for value in moment_values.values())
    print(f"  all six orders give {expected}.")

    print("All symbolic checks passed.")


if __name__ == "__main__":
    main()
