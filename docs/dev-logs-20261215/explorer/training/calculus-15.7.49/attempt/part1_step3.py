"""Verify the moment of inertia about the z-axis in Cartesian and polar form.

The script evaluates I_z = integral over E of (x^2 + y^2) rho dV with SymPy
in Cartesian coordinates and in polar coordinates. It also computes a numerical
triple integral with SciPy.
"""

import math

import sympy as sp
from scipy.integrate import tplquad


def main():
    """Compute and check the moment of inertia about the z-axis."""
    x, y, z = sp.symbols("x y z", nonnegative=True)
    r, theta = sp.symbols("r theta", positive=True)
    radial = x**2 + y**2
    rho = 1 + x + y + z

    inertia_cartesian = sp.simplify(
        sp.integrate(
            radial * rho,
            (z, 0, y),
            (x, 0, sp.sqrt(1 - y**2)),
            (y, 0, 1),
        )
    )

    x_polar = r * sp.cos(theta)
    y_polar = r * sp.sin(theta)
    rho_polar = 1 + x_polar + y_polar + z
    jacobian = r
    inertia_polar = sp.simplify(
        sp.integrate(
            r**2 * rho_polar * jacobian,
            (z, 0, y_polar),
            (r, 0, 1),
            (theta, 0, sp.pi / 2),
        )
    )

    expected = sp.Rational(17, 60) + sp.pi / 16
    assert sp.simplify(inertia_cartesian - expected) == 0
    assert sp.simplify(inertia_polar - expected) == 0

    numeric_inertia, numeric_error = tplquad(
        lambda z_value, y_value, x_value: (x_value**2 + y_value**2)
        * (1 + x_value + y_value + z_value),
        0.0,
        1.0,
        lambda x_value: 0.0,
        lambda x_value: math.sqrt(max(0.0, 1.0 - x_value**2)),
        lambda x_value, y_value: 0.0,
        lambda x_value, y_value: y_value,
    )
    assert abs(numeric_inertia - float(expected)) < 1e-10

    print("Moment of inertia (Cartesian) =", inertia_cartesian)
    print("Moment of inertia (polar) =", inertia_polar)
    print("Moment of inertia (decimal) =", sp.N(expected, 14))
    print("Moment of inertia (tplquad) =", numeric_inertia, "with reported error", numeric_error)
    print("Moment difference =", abs(numeric_inertia - float(expected)))


if __name__ == "__main__":
    main()
