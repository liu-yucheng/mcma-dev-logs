"""Verify the mass of the solid E by exact and numerical integration."""

import numpy as np
import sympy
from scipy.integrate import tplquad

X_SYMBOL, Y_SYMBOL, Z_SYMBOL = sympy.symbols("x y z", real=True)


def exact_mass():
    """Return the exact mass as a SymPy rational number."""
    integrand = sympy.Integer(2)
    inner_integral = sympy.integrate(
        integrand, (Z_SYMBOL, 0, 1 + X_SYMBOL + Y_SYMBOL)
    )
    middle_integral = sympy.integrate(inner_integral, (Y_SYMBOL, 0, sympy.sqrt(X_SYMBOL)))
    return sympy.simplify(sympy.integrate(middle_integral, (X_SYMBOL, 0, 1)))


def numerical_mass():
    """Return the mass from an adaptive triple quadrature."""
    value, error = tplquad(
        lambda z, y, x: 2.0,
        0.0,
        1.0,
        lambda x: 0.0,
        lambda x: np.sqrt(x),
        lambda x, y: 0.0,
        lambda x, y: 1.0 + x + y,
        epsabs=1e-11,
        epsrel=1e-11,
    )
    return value, error


def main():
    """Compare the exact mass with the numerical value."""
    exact_value = exact_mass()
    numeric_value, estimated_error = numerical_mass()
    assert exact_value == sympy.Rational(79, 30)
    assert np.isclose(numeric_value, float(exact_value), rtol=1e-10, atol=1e-10)
    print("Exact mass:", exact_value, "=", float(exact_value))
    print("Numerical mass:", numeric_value, "estimated error:", estimated_error)
    print("Volume:", exact_value / 2)


if __name__ == "__main__":
    main()
