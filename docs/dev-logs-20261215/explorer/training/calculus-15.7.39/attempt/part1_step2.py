"""Verify the first moments and the center of mass of the solid E."""

import numpy as np
import sympy
from scipy.integrate import tplquad

X_SYMBOL, Y_SYMBOL, Z_SYMBOL = sympy.symbols("x y z", real=True)


def integrate_over_solid(integrand):
    """Integrate an expression over E in the order z, y, x."""
    inner = sympy.integrate(
        integrand, (Z_SYMBOL, 0, 1 + X_SYMBOL + Y_SYMBOL)
    )
    middle = sympy.integrate(inner, (Y_SYMBOL, 0, sympy.sqrt(X_SYMBOL)))
    return sympy.simplify(sympy.integrate(middle, (X_SYMBOL, 0, 1)))


def exact_results():
    """Return the exact mass, moments, and center coordinates."""
    mass = integrate_over_solid(sympy.Integer(2))
    moment_yz = integrate_over_solid(2 * X_SYMBOL)
    moment_xz = integrate_over_solid(2 * Y_SYMBOL)
    moment_xy = integrate_over_solid(2 * Z_SYMBOL)
    center = (
        sympy.simplify(moment_yz / mass),
        sympy.simplify(moment_xz / mass),
        sympy.simplify(moment_xy / mass),
    )
    return mass, (moment_yz, moment_xz, moment_xy), center


def numerical_moment(weight, bounds):
    """Return one numerical first moment from adaptive triple quadrature."""
    value, error = tplquad(
        weight,
        bounds[0],
        bounds[1],
        lambda x: 0.0,
        lambda x: np.sqrt(x),
        lambda x, y: 0.0,
        lambda x, y: 1.0 + x + y,
        epsabs=1e-11,
        epsrel=1e-11,
    )
    return value, error


def main():
    """Compare exact moments with independent numerical quadrature."""
    mass, moments, center = exact_results()
    assert mass == sympy.Rational(79, 30)
    assert moments == (
        sympy.Rational(179, 105),
        sympy.Rational(11, 10),
        sympy.Rational(571, 210),
    )
    assert center == (
        sympy.Rational(358, 553),
        sympy.Rational(33, 79),
        sympy.Rational(571, 553),
    )

    numeric_moments = [
        numerical_moment(lambda z, y, x: 2.0 * x, (0.0, 1.0))[0],
        numerical_moment(lambda z, y, x: 2.0 * y, (0.0, 1.0))[0],
        numerical_moment(lambda z, y, x: 2.0 * z, (0.0, 1.0))[0],
    ]
    numeric_mass = 79.0 / 30.0
    for exact_moment, numeric_value in zip(moments, numeric_moments):
        assert np.isclose(float(exact_moment), numeric_value, rtol=1e-10, atol=1e-10)

    numeric_center = [value / numeric_mass for value in numeric_moments]
    for exact_value, numeric_value in zip(center, numeric_center):
        assert np.isclose(float(exact_value), numeric_value, rtol=1e-10, atol=1e-10)

    print("Mass:", mass)
    print("First moments (M_yz, M_xz, M_xy):", moments)
    print("Center of mass:", center)
    print("Center decimal:", tuple(float(value) for value in center))
    print("Numerical moments:", numeric_moments)
    print("Numerical center:", numeric_center)


if __name__ == "__main__":
    main()
