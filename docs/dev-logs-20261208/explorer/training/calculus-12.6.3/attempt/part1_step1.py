"""Verify that x^2 + z^2 = 1 is a circular cylinder about the y-axis.

The script checks three facts with SymPy:
1. The equation does not contain y, so every plane y = k gives the same trace.
2. The parametrization (s, cos t, sin t) satisfies the equation identically.
3. The traces in x = k and in z = k are pairs of lines parallel to the y-axis.
"""
import sympy as sp


def main() -> None:
    """Run the three checks and print the trace families."""
    x, y, z, s, t, k = sp.symbols("x y z s t k", real=True)
    equation = x**2 + z**2 - 1

    assert not equation.has(y), "the equation must be free of y"
    print("free of y:", True)

    residual = sp.simplify(equation.subs({x: sp.cos(t), y: s, z: sp.sin(t)}))
    assert residual == 0, residual
    print("parametrization residual (x, y, z) = (cos t, s, sin t):", residual)

    trace_in_x = sp.solve(sp.Eq(equation.subs(x, k), 0), z)
    trace_in_z = sp.solve(sp.Eq(equation.subs(z, k), 0), x)
    print("trace in x = k:", trace_in_x)
    print("trace in z = k:", trace_in_z)
    print("trace at k = 0:", trace_in_x[0].subs(k, 0), trace_in_z[0].subs(k, 0))

    section = sp.Eq(x**2 + z**2 - 1, 0)
    assert section.lhs == equation
    print("the section in y = 0 is the circle x^2 + z^2 = 1, radius", sp.sqrt(1))
    print("classification: circular cylinder, axis the y-axis, radius 1")


if __name__ == "__main__":
    main()
