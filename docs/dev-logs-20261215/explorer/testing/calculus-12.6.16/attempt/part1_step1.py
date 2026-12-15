"""Verify the quadric equation symbolically and numerically."""

import numpy as np
import sympy as sp


def main() -> None:
    """Check the parameterization against the stated surface equation."""
    x, y, z = sp.symbols("x y z")
    locals_map = {"sp": sp, "sin": sp.sin, "cos": sp.cos, "sinh": sp.sinh, "cosh": sp.cosh, "sqrt": sp.sqrt, "pi": sp.pi}
    r, theta = sp.symbols("r theta", real=True)
    x_expr = sp.sympify("r*sp.cos(theta)/2", locals=locals_map)
    y_expr = sp.sympify("r*sp.sin(theta)/3", locals=locals_map)
    z_expr = sp.sympify("-r**2", locals=locals_map)
    equation = sp.sympify("4*x**2 + 9*y**2 + z", locals=locals_map)
    exact = sp.simplify(equation.subs({x: x_expr, y: y_expr, z: z_expr}))
    assert exact == 0

    parametric = sp.lambdify((r, theta), [x_expr, y_expr, z_expr], "numpy")
    residual = sp.lambdify((x, y, z), equation, "numpy")
    rng = np.random.default_rng(20261215)
    rr = rng.uniform(0.0, 3.0, 1000)
    tt = rng.uniform(0.0, 2.0 * np.pi, 1000)
    xx, yy, zz = parametric(rr, tt)
    maximum = float(np.max(np.abs(residual(xx, yy, zz))))
    assert maximum < 1e-14
    print("Symbolic residual:", exact)
    print("Maximum numerical residual:", maximum)


if __name__ == "__main__":
    main()
