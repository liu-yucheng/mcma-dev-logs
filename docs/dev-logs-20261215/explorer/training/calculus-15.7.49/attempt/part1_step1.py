"""Verify the region bounds, the iterated integral, and the exact mass.

The solid E lies in the first octant. Over its quarter-disk projection D,
z runs from 0 to y. The script checks the boundary equations, evaluates the
mass with SymPy, and checks the value with an independent numerical integral.
"""

import math

import sympy as sp
from scipy.integrate import tplquad


def main():
    """Check the boundary points and both values of the mass."""
    x, y, z = sp.symbols("x y z", nonnegative=True)
    rho = 1 + x + y + z

    boundary_points = [
        (0, 1, 0, True, False),
        (0, 1, 1, True, True),
        (1, 0, 0, True, True),
        (0, 0, 0, False, True),
    ]
    for px, py, pz, on_cylinder, on_sloping_plane in boundary_points:
        cylinder_residual = sp.simplify((x**2 + y**2 - 1).subs({x: px, y: py}))
        plane_residual = sp.simplify((z - y).subs({y: py, z: pz}))
        if on_cylinder:
            assert cylinder_residual == 0
        if on_sloping_plane:
            assert plane_residual == 0

    mass = sp.simplify(
        sp.integrate(rho, (z, 0, y), (x, 0, sp.sqrt(1 - y**2)), (y, 0, 1))
    )
    expected_mass = sp.Rational(11, 24) + 3 * sp.pi / 32
    assert sp.simplify(mass - expected_mass) == 0

    numeric_mass, numeric_error = tplquad(
        lambda z_value, y_value, x_value: 1 + x_value + y_value + z_value,
        0.0,
        1.0,
        lambda x_value: 0.0,
        lambda x_value: math.sqrt(max(0.0, 1.0 - x_value**2)),
        lambda x_value, y_value: 0.0,
        lambda x_value, y_value: y_value,
    )
    assert abs(numeric_mass - float(expected_mass)) < 1e-10

    print("Mass (SymPy) =", mass)
    print("Mass (decimal) =", sp.N(mass, 14))
    print("Mass (tplquad) =", numeric_mass, "with reported error", numeric_error)
    print("Mass difference =", abs(numeric_mass - float(expected_mass)))


if __name__ == "__main__":
    main()
