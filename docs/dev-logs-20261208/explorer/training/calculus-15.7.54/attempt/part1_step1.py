"""Check the average value of f = x^2 z + y^2 z over the solid under z = 1 - x^2 - y^2.

On the paraboloid the height is `1 - r^2`, so the solid is `0 <= theta <= 2 pi`,
`0 <= r <= 1`, `0 <= z <= 1 - r^2`, and `f = r^2 z`.  The average value is the
integral of `f` divided by the volume.
"""

import numpy as np
import sympy as sp

RADIAL, ANGLE, HEIGHT = sp.symbols("r theta z", positive=True)


def integrate_over_body(integrand: sp.Expr) -> sp.Expr:
    """Return the triple integral of an integrand over the solid."""
    inner = sp.integrate(integrand * RADIAL, (HEIGHT, 0, 1 - RADIAL**2))
    return sp.simplify(sp.integrate(sp.integrate(inner, (RADIAL, 0, 1)), (ANGLE, 0, 2 * sp.pi)))


def numeric_values(samples: int = 700) -> tuple:
    """Return the volume and the integral of f by a midpoint rule."""
    radial_edges = np.linspace(0.0, 1.0, samples + 1)
    angle_edges = np.linspace(0.0, 2.0 * np.pi, samples + 1)
    radial_mid = 0.5 * (radial_edges[1:] + radial_edges[:-1])
    angle_mid = 0.5 * (angle_edges[1:] + angle_edges[:-1])
    radius, angle = np.meshgrid(radial_mid, angle_mid, indexing="ij")
    height = 1.0 - radius**2
    element = radius * (radial_edges[1] - radial_edges[0]) * (angle_edges[1] - angle_edges[0])
    return float(np.sum(element * height)), float(np.sum(element * radius**2 * height**2 / 2.0))


def main() -> None:
    """Print the volume, the integral of f, and the average value."""
    volume = integrate_over_body(sp.Integer(1))
    total = integrate_over_body(RADIAL**2 * HEIGHT)
    print("V(E)     =", volume, "=", sp.N(volume))
    print("integral =", total, "=", sp.N(total))
    print("average  =", sp.nsimplify(total / volume), "=", sp.N(total / volume))
    print("numeric  =", numeric_values())
    print("check    =", sp.N(sp.Rational(1, 12)), "(one twelfth)")


if __name__ == "__main__":
    main()
