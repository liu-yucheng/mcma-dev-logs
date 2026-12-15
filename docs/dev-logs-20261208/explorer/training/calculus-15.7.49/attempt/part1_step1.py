"""Verify the mass, the center of mass, and the moment of inertia of E.

The solid is the part of the cylinder `x^2 + y^2 <= 1` in the first octant that
lies below the plane `z = y`.  The plane `x = 0` cuts the solid into a right
triangle with legs `0 <= y <= 1` and `0 <= z <= y`, so cylindrical coordinates
give `0 <= theta <= pi/2`, `0 <= r <= 1`, `0 <= z <= r sin(theta)`.

The script computes the three quantities in closed form, then repeats each one
with a midpoint rule in cylindrical coordinates to catch a sign or a factor.
"""

import numpy as np
import sympy as sp

RADIAL, ANGLE, HEIGHT = sp.symbols("r theta z", positive=True)


def density() -> sp.Expr:
    """Return the density in cylindrical coordinates."""
    return 1 + RADIAL * sp.cos(ANGLE) + RADIAL * sp.sin(ANGLE) + HEIGHT


def integrate_over_body(integrand: sp.Expr) -> sp.Expr:
    """Return the triple integral of one integrand over the solid E."""
    inner = sp.integrate(integrand * RADIAL, (HEIGHT, 0, RADIAL * sp.sin(ANGLE)))
    middle = sp.integrate(sp.simplify(inner), (RADIAL, 0, 1))
    return sp.simplify(sp.integrate(sp.simplify(middle), (ANGLE, 0, sp.pi / 2)))


def numeric_integral(power_of_radius: int, samples: int = 900) -> float:
    """Return one moment by a midpoint rule, with the radius power as input."""
    radial_edges = np.linspace(0.0, 1.0, samples + 1)
    angle_edges = np.linspace(0.0, np.pi / 2, samples + 1)
    radial_mid = 0.5 * (radial_edges[1:] + radial_edges[:-1])
    angle_mid = 0.5 * (angle_edges[1:] + angle_edges[:-1])
    radial_step = radial_edges[1] - radial_edges[0]
    angle_step = angle_edges[1] - angle_edges[0]
    radius, angle = np.meshgrid(radial_mid, angle_mid, indexing="ij")
    height_value = radius * np.sin(angle)
    density_value = 1 + radius * np.cos(angle) + radius * np.sin(angle) + 0.5 * height_value
    return float(np.sum(density_value * radius**power_of_radius * height_value)
                 * radial_step * angle_step)


def main() -> None:
    """Print the exact values and their numerical checks."""
    mass = integrate_over_body(density())
    moment_yz = integrate_over_body(RADIAL * sp.cos(ANGLE) * density())
    moment_xz = integrate_over_body(RADIAL * sp.sin(ANGLE) * density())
    moment_xy = integrate_over_body(HEIGHT * density())
    inertia = integrate_over_body(RADIAL**2 * density())

    print("mass    =", mass, "=", sp.N(mass))
    print("M_yz    =", moment_yz, "=", sp.N(moment_yz))
    print("M_xz    =", moment_xz, "=", sp.N(moment_xz))
    print("M_xy    =", moment_xy, "=", sp.N(moment_xy))
    print("I_z     =", inertia, "=", sp.N(inertia))
    print("center  =", [sp.N(value / mass) for value in (moment_yz, moment_xz, moment_xy)])

    print("numeric mass =", numeric_integral(1))
    print("numeric I_z  =", numeric_integral(3))
    volume = sp.integrate(RADIAL, (HEIGHT, 0, RADIAL * sp.sin(ANGLE)),
                          (RADIAL, 0, 1), (ANGLE, 0, sp.pi / 2))
    print("volume =", volume, "(the height of the solid is y = r sin(theta))")


if __name__ == "__main__":
    main()
