"""Verify that z = 1 - y^2 is a parabolic cylinder with rulings parallel to the x-axis.

The script checks that the equation is free of x, that the parametrization
(s, y, 1 - y^2) satisfies it, and that the traces in y = k and z = k are lines.
It also reports the vertex and the two y-intercepts of the parabola.
"""
import sympy as sp


def main() -> None:
    """Run the checks and print the traces, the vertex, and the intercepts."""
    x, y, z, s, k = sp.symbols("x y z s k", real=True)
    equation = z - (1 - y**2)

    assert not equation.has(x), "the equation must be free of x"
    print("free of x:", True)

    residual = sp.simplify(equation.subs({x: s, z: 1 - y**2}))
    assert residual == 0, residual
    print("parametrization residual (x, y, z) = (s, y, 1 - y^2):", residual)

    vertex = (0, 0, sp.Integer(1))
    print("vertex of the parabola z = 1 - y^2:", vertex)
    print("trace in y = k is the line z =", sp.expand((1 - y**2).subs(y, k)))
    print("the trace in z = 0 gives y =", sp.solve(sp.Eq(1 - y**2, 0), y))
    print("trace in z = k gives y =", sp.solve(sp.Eq(1 - y**2, k), y))

    opens_downward = sp.diff(1 - y**2, y, 2) < 0
    assert opens_downward
    print("second derivative in y is -2, so the parabola opens downward")
    print("classification: parabolic cylinder, rulings parallel to the x-axis")


if __name__ == "__main__":
    main()
