"""Verify the quadric equation symbolically and numerically."""

import numpy as np
import sympy as sp


def main() -> None:
    """Check the parameterization against the stated surface equation."""
    x, y, z = sp.symbols("x y z")
    locals_map = {"sp": sp, "sin": sp.sin, "cos": sp.cos, "sinh": sp.sinh, "cosh": sp.cosh, "sqrt": sp.sqrt, "pi": sp.pi}
    t, s = sp.symbols("t s", real=True)
    x_expr = sp.sympify("t", locals=locals_map)
    y_expr = sp.sympify("1/t", locals=locals_map)
    z_expr = sp.sympify("s", locals=locals_map)
    equation = sp.sympify("x*y - 1", locals=locals_map)
    exact = sp.simplify(equation.subs({x: x_expr, y: y_expr, z: z_expr}))
    assert exact == 0

    parametric = sp.lambdify((t, s), [x_expr, y_expr, z_expr], "numpy")
    residual = sp.lambdify((x, y, z), equation, "numpy")
    rng = np.random.default_rng(20261215)
    tt = rng.choice([-1.0, 1.0], 1000) * np.exp(rng.uniform(-2.0, 2.0, 1000))
    ss = rng.uniform(-2.0, 2.0, 1000)
    xx, yy, zz = parametric(tt, ss)
    maximum = float(np.max(np.abs(residual(xx, yy, zz))))
    assert maximum < 1e-13
    print("Symbolic residual:", exact)
    print("Maximum numerical residual:", maximum)


if __name__ == "__main__":
    main()
