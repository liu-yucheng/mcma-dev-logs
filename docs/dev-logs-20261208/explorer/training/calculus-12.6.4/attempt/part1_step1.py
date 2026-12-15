"""Verify that 4 x^2 + y^2 = 4 is an elliptic cylinder about the z-axis.

The script checks that the equation is free of z, that the parametrization
(cos t, 2 sin t, s) satisfies it, and that the traces in x = k and y = k are lines.
It also reports the two semiaxes of the elliptic cross section.
"""
import sympy as sp


def main() -> None:
    """Run the checks and print the trace families and the semiaxes."""
    x, y, z, s, t, k = sp.symbols("x y z s t k", real=True)
    equation = 4 * x**2 + y**2 - 4

    assert not equation.has(z), "the equation must be free of z"
    print("free of z:", True)

    residual = sp.simplify(equation.subs({x: sp.cos(t), y: 2 * sp.sin(t), z: s}))
    assert residual == 0, residual
    print("parametrization residual (x, y, z) = (cos t, 2 sin t, s):", residual)

    normalized = sp.Eq(4 * x**2 + y**2, 4)
    standard = sp.simplify(normalized.lhs / 4)
    print("normalized form:", sp.Eq(standard, 1))
    print("semiaxis in x:", sp.sqrt(sp.Rational(4, 4)), " semiaxis in y:", sp.sqrt(sp.Rational(4, 1)))

    print("trace in x = k:", sp.solve(sp.Eq(equation.subs(x, k), 0), y))
    print("trace in y = k:", sp.solve(sp.Eq(equation.subs(y, k), 0), x))
    print("trace in z = 0 is the ellipse 4 x^2 + y^2 = 4")
    print("classification: elliptic cylinder, axis the z-axis, semiaxes 1 and 2")


if __name__ == "__main__":
    main()
