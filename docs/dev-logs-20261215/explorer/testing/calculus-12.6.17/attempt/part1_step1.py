"""Verify the quadric equation symbolically and numerically."""

import numpy as np
import sympy as sp


def main() -> None:
    """Check the parameterization against the stated surface equation."""
    x, y, z = sp.symbols("x y z")
    locals_map = {"sp": sp, "sin": sp.sin, "cos": sp.cos, "sinh": sp.sinh, "cosh": sp.cosh, "sqrt": sp.sqrt, "pi": sp.pi}
    phi, theta = sp.symbols("phi theta", real=True)
    x_expr = sp.sympify("sp.sin(phi)*sp.cos(theta)", locals=locals_map)
    y_expr = sp.sympify("6*sp.cos(phi)", locals=locals_map)
    z_expr = sp.sympify("sp.sin(phi)*sp.sin(theta)", locals=locals_map)
    equation = sp.sympify("36*x**2 + y**2 + 36*z**2 - 36", locals=locals_map)
    exact = sp.simplify(equation.subs({x: x_expr, y: y_expr, z: z_expr}))
    assert exact == 0

    parametric = sp.lambdify((phi, theta), [x_expr, y_expr, z_expr], "numpy")
    residual = sp.lambdify((x, y, z), equation, "numpy")
    rng = np.random.default_rng(20261215)
    pp = rng.uniform(0.0, np.pi, 1000)
    tt = rng.uniform(0.0, 2.0 * np.pi, 1000)
    xx, yy, zz = parametric(pp, tt)
    maximum = float(np.max(np.abs(residual(xx, yy, zz))))
    assert maximum < 1e-12
    print("Symbolic residual:", exact)
    print("Maximum numerical residual:", maximum)


if __name__ == "__main__":
    main()
