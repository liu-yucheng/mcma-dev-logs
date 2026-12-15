"""Verify the first moments and the center of mass of the solid E.

The script evaluates all three first moments with SymPy, divides by the
mass, and checks the exact center of mass with a numerical triple integral.
"""

import math

import sympy as sp
from scipy.integrate import tplquad


def volume_integral(expression, x, y, z):
    """Integrate an expression over E in the order z, then x, then y."""
    return sp.simplify(
        sp.integrate(
            expression,
            (z, 0, y),
            (x, 0, sp.sqrt(1 - y**2)),
            (y, 0, 1),
        )
    )


def numeric_integral(expression_function):
    """Integrate a numerical density over E in the order z, then y, then x."""
    value, error = tplquad(
        expression_function,
        0.0,
        1.0,
        lambda x_value: 0.0,
        lambda x_value: math.sqrt(max(0.0, 1.0 - x_value**2)),
        lambda x_value, y_value: 0.0,
        lambda x_value, y_value: y_value,
    )
    return value, error


def main():
    """Compute and check the first moments and the center of mass."""
    x, y, z = sp.symbols("x y z", nonnegative=True)
    rho = 1 + x + y + z
    mass = volume_integral(rho, x, y, z)

    moment_x = volume_integral(x * rho, x, y, z)
    moment_y = volume_integral(y * rho, x, y, z)
    moment_z = volume_integral(z * rho, x, y, z)

    expected_moment_x = sp.Rational(7, 24)
    expected_moment_y = sp.Rational(4, 15) + sp.pi / 16
    expected_moment_z = sp.Rational(13, 90) + sp.pi / 32
    assert sp.simplify(moment_x - expected_moment_x) == 0
    assert sp.simplify(moment_y - expected_moment_y) == 0
    assert sp.simplify(moment_z - expected_moment_z) == 0

    center = [sp.simplify(value / mass) for value in (moment_x, moment_y, moment_z)]
    expected_center = [
        28 / (44 + 9 * sp.pi),
        2 * (64 + 15 * sp.pi) / (5 * (44 + 9 * sp.pi)),
        (208 + 45 * sp.pi) / (15 * (44 + 9 * sp.pi)),
    ]
    for actual, expected in zip(center, expected_center):
        assert sp.simplify(actual - expected) == 0

    numeric_mass, _ = numeric_integral(lambda z_value, y_value, x_value: 1 + x_value + y_value + z_value)
    numeric_moments = [
        numeric_integral(
            lambda z_value, y_value, x_value: x_value * (1 + x_value + y_value + z_value)
        )[0],
        numeric_integral(
            lambda z_value, y_value, x_value: y_value * (1 + x_value + y_value + z_value)
        )[0],
        numeric_integral(
            lambda z_value, y_value, x_value: z_value * (1 + x_value + y_value + z_value)
        )[0],
    ]
    numeric_center = [value / numeric_mass for value in numeric_moments]
    for actual, expected in zip(numeric_center, center):
        assert abs(actual - float(expected)) < 1e-10

    print("First moments =", (moment_x, moment_y, moment_z))
    print("Center of mass (exact) =", center)
    print("Center of mass (decimal) =", [sp.N(value, 14) for value in center])
    print("Center of mass (tplquad) =", numeric_center)
    print("Numeric center error =", [abs(a - float(e)) for a, e in zip(numeric_center, center)])


if __name__ == "__main__":
    main()
