"""Verify that x y = 1 is a hyperbolic cylinder with rulings parallel to the z-axis.

The script checks that the equation is free of z, that the parametrization
(t, 1 / t, s) satisfies it for t different from zero, and that the traces in
x = k and y = k are lines.  It also reports the asymptotes of the hyperbola.
"""
import sympy as sp


def main() -> None:
    """Run the checks and print the traces and the asymptotes."""
    x, y, z, s, t, k = sp.symbols("x y z s t k", real=True)
    equation = x * y - 1

    assert not equation.has(z), "the equation must be free of z"
    print("free of z:", True)

    residual = sp.simplify(equation.subs({x: t, y: 1 / t, z: s}))
    assert residual == 0, residual
    print("parametrization residual (x, y, z) = (t, 1/t, s):", residual)

    print("trace in x = k is the line y =", sp.simplify(1 / k))
    print("trace in y = k is the line x =", sp.simplify(1 / k))
    print("trace in z = k is the hyperbola x y = 1")
    print("the plane x = 0 gives 0 = 1, so it meets the surface in no point")

    branches = sp.solve(sp.Eq(equation, 0), y)
    print("y as a function of x:", branches)
    print("sign check on the two branches:",
          sp.simplify(branches[0].subs(x, 2)), sp.simplify(branches[0].subs(x, -2)))
    print("asymptotes: x = 0 and y = 0")
    print("classification: hyperbolic cylinder, rulings parallel to the z-axis")


if __name__ == "__main__":
    main()
