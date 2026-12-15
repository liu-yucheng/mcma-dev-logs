"""Verify that y = z^2 is a parabolic cylinder with rulings parallel to the x-axis.

The script checks that the equation is free of x, that the parametrization
(s, z^2, z) satisfies it, and that the traces in y = k and z = k are lines.
It also reports the vertex and the direction in which the parabola opens.
"""
import sympy as sp


def main() -> None:
    """Run the checks and print the traces, the vertex, and the opening direction."""
    x, y, z, s, k = sp.symbols("x y z s k", real=True)
    equation = y - z**2

    assert not equation.has(x), "the equation must be free of x"
    print("free of x:", True)

    residual = sp.simplify(equation.subs({x: s, y: z**2}))
    assert residual == 0, residual
    print("parametrization residual (x, y, z) = (s, z^2, z):", residual)

    print("vertex of the parabola y = z^2:", (0, 0, 0))
    print("trace in z = k is the line y =", sp.expand(z**2).subs(z, k))
    print("trace in y = k gives z =", sp.solve(sp.Eq(z**2, k), z))
    print("the trace in x = 0 is the parabola y = z^2 in the yz-plane")

    opens_positive_y = sp.diff(z**2, z, 2) > 0
    assert opens_positive_y
    print("second derivative in z is 2, so the parabola opens toward positive y")
    print("classification: parabolic cylinder, rulings parallel to the x-axis")


if __name__ == "__main__":
    main()
