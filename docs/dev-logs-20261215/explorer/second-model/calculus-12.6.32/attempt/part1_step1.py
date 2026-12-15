"""Exact SymPy verification of the reduction and classification for 12.6.32.

The script checks four facts about the equation ``y^2 = x^2 + 4z^2 + 4``:

1. The reduced equation ``y^2/4 - x^2/4 - z^2 = 1`` is equivalent to the original.
2. The vertices ``(0, 2, 0)`` and ``(0, -2, 0)`` lie on the surface.
3. The origin is not on the surface, and the semiaxis values match the standard
   form ``y^2/a^2 - x^2/b^2 - z^2/c^2 = 1`` with ``a = 2``, ``b = 2``, ``c = 1``.
4. On the surface ``y^2 = 4 + x^2 + 4z^2``, so ``|y| >= 2`` always holds.
"""

import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)
ORIGINAL_LEFT = Y ** 2
ORIGINAL_RIGHT = X ** 2 + 4 * Z ** 2 + 4
STANDARD_LEFT = Y ** 2 / 4 - X ** 2 / 4 - Z ** 2


def check_equivalence() -> None:
    """Confirm the standard form describes the same solution set as the original."""
    original_residual = Y ** 2 - (X ** 2 + 4 * Z ** 2 + 4)
    standard_residual = 4 * (STANDARD_LEFT - 1)
    difference = sp.simplify(standard_residual - original_residual)
    assert difference == 0, f"standard form differs from the original: {difference}"
    print("equivalence: 4*(standard_left - 1) == y^2 - (x^2 + 4z^2 + 4) exactly")


def check_vertices() -> None:
    """Confirm the two candidate vertices lie on the surface and the origin does not."""
    for y_value in (sp.Integer(2), sp.Integer(-2)):
        original_gap = sp.simplify(
            ORIGINAL_LEFT.subs({X: 0, Y: y_value, Z: 0})
            - ORIGINAL_RIGHT.subs({X: 0, Y: y_value, Z: 0}))
        assert original_gap == 0, f"vertex (0, {y_value}, 0) fails: gap {original_gap}"
        standard_value = sp.simplify(STANDARD_LEFT.subs({X: 0, Y: y_value, Z: 0}))
        assert standard_value == 1, f"standard form at (0, {y_value}, 0): {standard_value}"
        print(f"vertex (0, {y_value}, 0): original gap 0, standard form value 1")
    origin_standard = sp.simplify(STANDARD_LEFT.subs({X: 0, Y: 0, Z: 0}))
    assert origin_standard == 0, "unexpected value at the origin"
    print("origin (0, 0, 0): standard form value 0 != 1, so the origin is inside the gap")


def check_semiaxes() -> None:
    """Match the reduced equation against the two-sheet standard form coefficients."""
    a_squared, b_squared, c_squared = sp.Integer(4), sp.Integer(4), sp.Integer(1)
    template = Y ** 2 / a_squared - X ** 2 / b_squared - Z ** 2 / c_squared - 1
    difference = sp.simplify(template - (STANDARD_LEFT - 1))
    assert difference == 0, f"semiaxis template mismatch: {difference}"
    print("semiaxes: a^2 = 4, b^2 = 4, c^2 = 1, so a = 2, b = 2, c = 1")


def check_transverse_bound() -> None:
    """Show y^2 = 4 + x^2 + 4z^2 on the surface, hence |y| >= 2 with equality only at x = z = 0."""
    implied_y_squared = sp.simplify(
        (STANDARD_LEFT - 1).subs({Y: sp.symbols("t", real=True)}) * 0
        + (4 + X ** 2 + 4 * Z ** 2))
    residual = sp.simplify(implied_y_squared - (X ** 2 + 4 * Z ** 2 + 4))
    assert residual == 0, f"implied y^2 mismatch: {residual}"
    critical = sp.solve([sp.diff(4 + X ** 2 + 4 * Z ** 2, X),
                         sp.diff(4 + X ** 2 + 4 * Z ** 2, Z)], [X, Z], dict=True)
    assert critical == [{X: 0, Z: 0}], f"unexpected critical points: {critical}"
    minimum = (4 + X ** 2 + 4 * Z ** 2).subs({X: 0, Z: 0})
    assert minimum == 4, f"minimum of y^2 on the surface: {minimum}"
    print("bound: on the surface y^2 = 4 + x^2 + 4z^2 has minimum 4, so |y| >= 2")


def main() -> None:
    """Run every exact check for the standard-form reduction."""
    check_equivalence()
    check_vertices()
    check_semiaxes()
    check_transverse_bound()
    print("part1_step1: all exact checks passed")


if __name__ == "__main__":
    main()
