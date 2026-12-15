"""Verify the moment of inertia of the solid cone about the z-axis.

The solid is `sqrt(x^2 + y^2) <= z <= h` with constant density `k`.
Cylindrical coordinates give `z = r` for the cone wall, so the solid is
`0 <= theta <= 2 pi`, `0 <= r <= h`, `r <= z <= h`.
The plan is to integrate `k (x^2 + y^2) = k r^2` over that order, then
compare the symbolic result with a numerical quadrature of the same integral
and with a Monte Carlo average over a box that contains the cone.
"""

import numpy as np
import sympy as sp


RADIAL, HEIGHT, ANGLE, DENSITY = sp.symbols("r h theta k", positive=True)


def symbolic_moment() -> sp.Expr:
    """Return the moment of inertia about the z-axis as a sympy expression."""
    element = DENSITY * RADIAL**2 * RADIAL
    over_height = sp.integrate(element, (HEIGHT, RADIAL, HEIGHT))
    over_radial = sp.integrate(sp.simplify(over_height), (RADIAL, 0, HEIGHT))
    return sp.simplify(sp.integrate(over_radial, (ANGLE, 0, 2 * sp.pi)))


def numeric_moment(height: float, density: float, cells: int = 400) -> float:
    """Return the same moment by a midpoint rule in cylindrical coordinates."""
    radial_edges = np.linspace(0.0, height, cells + 1)
    angle_edges = np.linspace(0.0, 2.0 * np.pi, cells + 1)
    radial_mid = 0.5 * (radial_edges[1:] + radial_edges[:-1])
    angle_mid = 0.5 * (angle_edges[1:] + angle_edges[:-1])
    radial_step = radial_edges[1] - radial_edges[0]
    angle_step = angle_edges[1] - angle_edges[0]
    radial_grid, angle_grid = np.meshgrid(radial_mid, angle_mid, indexing="ij")
    height_span = height - radial_grid
    integrand = density * radial_grid**2 * radial_grid * height_span
    return float(np.sum(integrand) * radial_step * angle_step)


def monte_carlo_moment(height: float, density: float, samples: int = 4_000_000) -> float:
    """Return the moment by sampling points in the box that holds the cone."""
    generator = np.random.default_rng(20261208)
    points = generator.uniform(-height, height, size=(samples, 3))
    x_value, y_value, z_value = points[:, 0], points[:, 1], points[:, 2]
    radial = np.hypot(x_value, y_value)
    inside = (z_value >= radial) & (z_value <= height)
    box_volume = (2.0 * height) ** 3
    return float(density * box_volume * np.mean(radial[inside] ** 2) * inside.mean())


def main() -> None:
    """Compare the closed form with both numerical checks."""
    height_value = 1.7
    density_value = 3.0
    closed_form = symbolic_moment()
    print("symbolic I_z =", closed_form)
    predicted = float(sp.N(closed_form.subs({HEIGHT: height_value, DENSITY: density_value})))
    quadrature = numeric_moment(height_value, density_value)
    sampled = monte_carlo_moment(height_value, density_value)
    print("predicted pi k h^5 / 10 =", predicted)
    print("midpoint quadrature      =", quadrature)
    print("monte carlo              =", sampled)
    assert abs(quadrature - predicted) < 1e-2 * predicted
    assert abs(sampled - predicted) < 5e-2 * predicted

    volume = sp.pi * HEIGHT**3 / 3
    print("volume of the cone       =", volume)
    print("mass                     =", sp.simplify(DENSITY * volume))


if __name__ == "__main__":
    main()
