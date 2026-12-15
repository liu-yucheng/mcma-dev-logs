"""Verify the mass, the center of mass, and the moment of inertia of E.

The solid is bounded by the cylinder `y^2 + z^2 = 9`, by the planes `x = 0`,
`y = 3x` and `z = 0`, and it lies in the first octant.  Between `x = 0` and the
plane `y = 3x` the variable `x` runs from `0` to `y/3`, so the outer pair
`(y, z)` fills the quarter disk of radius 3.  Polar coordinates in that disk,
`y = s cos(phi)`, `z = s sin(phi)`, give `0 <= s <= 3`, `0 <= phi <= pi/2`,
`x` from `0` to `s cos(phi)/3`, and `dV = s ds dphi dx`.
"""

import numpy as np
import sympy as sp

RADIUS, PHI, ACROSS = sp.symbols("s phi x", positive=True)


def integrate_over_body(integrand: sp.Expr) -> sp.Expr:
    """Return the triple integral of an integrand over the solid."""
    inner = sp.integrate(integrand, (ACROSS, 0, RADIUS * sp.cos(PHI) / 3))
    middle = sp.integrate(sp.simplify(inner * RADIUS), (RADIUS, 0, 3))
    return sp.simplify(sp.integrate(sp.simplify(middle), (PHI, 0, sp.pi / 2)))


def density() -> sp.Expr:
    """Return the density x^2 + y^2 in the current coordinates."""
    return ACROSS**2 + RADIUS**2 * sp.cos(PHI) ** 2


def numerical_mass(samples: int = 2_000_000) -> float:
    """Return the mass by sampling the box that contains the solid."""
    generator = np.random.default_rng(50)
    points = generator.uniform(0.0, 1.0, size=(samples, 3))
    x_value = points[:, 0]
    y_value = 3.0 * points[:, 1]
    z_value = 3.0 * points[:, 2]
    inside = (y_value**2 + z_value**2 <= 9.0) & (x_value <= y_value / 3.0)
    box_volume = 1.0 * 3.0 * 3.0
    return float(box_volume * np.mean((x_value[inside] ** 2 + y_value[inside] ** 2)) * inside.mean())


def main() -> None:
    """Print the exact values and two numerical checks."""
    mass = integrate_over_body(density())
    moment_yz = integrate_over_body(ACROSS * density())
    moment_xz = integrate_over_body(RADIUS * sp.cos(PHI) * density())
    moment_xy = integrate_over_body(RADIUS * sp.sin(PHI) * density())
    inertia = integrate_over_body(density() ** 2)

    print("mass   =", mass, "=", sp.N(mass))
    print("M_yz   =", moment_yz, "=", sp.N(moment_yz))
    print("M_xz   =", moment_xz, "=", sp.N(moment_xz))
    print("M_xy   =", moment_xy, "=", sp.N(moment_xy))
    print("I_z    =", inertia, "=", sp.N(inertia))
    for name, value in (("x", moment_yz), ("y", moment_xz), ("z", moment_xy)):
        print("  bar %s = %.3f" % (name, float(sp.N(value / mass))))
    print("mass by sampling =", numerical_mass())
    print("volume =", integrate_over_body(sp.Integer(1)), "(the wedge of a cylinder)")


if __name__ == "__main__":
    main()
