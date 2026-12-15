"""Exact evaluation for part (b) by the Table of Integrals route and by CAS.

The script verifies the antiderivative that the Table of Integrals lists for
sqrt(a^2 - u^2) at a = 1, evaluates both pieces of the reduced integral, and
evaluates the full triple integral from part (a) with SymPy.
"""

import sympy as sp

Y = sp.symbols("y", real=True)


def table_antiderivative(argument: sp.Expr) -> sp.Expr:
    """Return the Table of Integrals antiderivative of sqrt(1 - u^2) at u."""
    return argument / 2 * sp.sqrt(1 - argument**2) + sp.asin(argument) / 2


def main() -> None:
    """Run every part (b) exact check and print a short report."""
    expected = sp.pi / 4 - sp.Rational(1, 3)

    antiderivative = table_antiderivative(Y)
    residual = sp.simplify(sp.diff(antiderivative, Y) - sp.sqrt(1 - Y**2))
    assert residual == 0, f"table antiderivative derivative residual {residual}"
    print("table entry: d/dy [y sqrt(1-y^2)/2 + asin(y)/2] = sqrt(1-y^2): OK")

    first_piece = sp.simplify(
        antiderivative.subs(Y, 1) - antiderivative.subs(Y, 0)
    )
    assert first_piece == sp.pi / 4, f"first piece evaluates to {first_piece}"
    print(f"int_0^1 sqrt(1-y^2) dy = {first_piece} = pi/4: OK")

    second_piece = sp.integrate(Y * sp.sqrt(1 - Y**2), (Y, 0, 1))
    assert sp.simplify(second_piece - sp.Rational(1, 3)) == 0
    print(f"int_0^1 y sqrt(1-y^2) dy = {second_piece} = 1/3: OK")

    reduced = sp.integrate((1 - Y) * sp.sqrt(1 - Y**2), (Y, 0, 1))
    assert sp.simplify(reduced - expected) == 0
    print(f"reduced integral (1-y) sqrt(1-y^2) = {reduced} = pi/4 - 1/3: OK")

    x_symbol, z_symbol = sp.symbols("x z", real=True)
    triple = sp.integrate(
        sp.Integer(1), (x_symbol, Y, 1), (z_symbol, 0, sp.sqrt(1 - Y**2)), (Y, 0, 1)
    )
    assert sp.simplify(triple - expected) == 0, f"triple integral = {triple}"
    print(f"CAS triple integral over the part (a) bounds = {triple}: OK")
    print("all part (b) exact checks passed")


if __name__ == "__main__":
    main()
