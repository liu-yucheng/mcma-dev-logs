"""Verify the quadric equation symbolically and numerically."""

import numpy as np
import sympy as sp


def main() -> None:
    """Check the parameterization against the stated surface equation."""
    x, y, z = sp.symbols("x y z")
    locals_map = {"sp": sp, "sin": sp.sin, "cos": sp.cos, "sinh": sp.sinh, "cosh": sp.cosh, "sqrt": sp.sqrt, "pi": sp.pi}
    u, v = sp.symbols("u v", real=True)
    x_expr = sp.sympify("2 + u*sp.cos(v)", locals=locals_map)
    y_expr = sp.sympify("-1 + u", locals=locals_map)
    z_expr = sp.sympify("1 + u*sp.sin(v)", locals=locals_map)
    equation = sp.sympify("x**2 - y**2 + z**2 - 4*x - 2*y - 2*z + 4", locals=locals_map)
    exact = sp.simplify(equation.subs({x: x_expr, y: y_expr, z: z_expr}))
    assert exact == 0

    parametric = sp.lambdify((u, v), [x_expr, y_expr, z_expr], "numpy")
    residual = sp.lambdify((x, y, z), equation, "numpy")
    rng = np.random.default_rng(20261215)
    uu = rng.uniform(-2.0, 2.0, 1000)
    vv = rng.uniform(0.0, 2.0 * np.pi, 1000)
    xx, yy, zz = parametric(uu, vv)
    maximum = float(np.max(np.abs(residual(xx, yy, zz))))
    assert maximum < 1e-12
    print("Symbolic residual:", exact)
    print("Maximum numerical residual:", maximum)


if __name__ == "__main__":
    main()
