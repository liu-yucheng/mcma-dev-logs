"""Verify the limits of integration for the parabolic cylinder solid.

The solid is enclosed by the parabolic cylinder `y = x^2`, the floor `z = 0`,
and the roof `y + z = 1`.  The roof meets the floor on the line `y = 1`, and
the wall meets that line at `x = +-1`, so the projection is the plane region
`x^2 <= y <= 1` with `-1 <= x <= 1`.

The script checks the three intersections, then compares the mass computed in
two different orders of integration.  The exercise asks for the integrals only,
so the value itself is never part of the answer; it appears here as a check
that both orders describe the same solid.
"""

import numpy as np
import sympy as sp

X_VALUE, Y_VALUE, Z_VALUE = sp.symbols("x y z", real=True)


def check_intersections() -> None:
    """Confirm where the three boundary surfaces meet each other."""
    roof_on_floor = sp.solve(sp.Eq(1 - Y_VALUE, 0), Y_VALUE)
    print("roof z = 1 - y meets the floor at y =", roof_on_floor)
    wall_on_roof = sp.solve(sp.Eq(X_VALUE**2, 1), X_VALUE)
    print("the wall y = x^2 meets y = 1 at x =", wall_on_roof)
    assert roof_on_floor == [1]
    assert set(wall_on_roof) == {-1, 1}


def density(x_value, y_value):
    """Return the stated density of the solid."""
    return np.sqrt(x_value**2 + y_value**2)


def mass_vertical_order(samples: int = 600) -> float:
    """Return the mass with z innermost, then y, then x, by a midpoint rule."""
    x_edges = np.linspace(-1.0, 1.0, samples + 1)
    x_mid = 0.5 * (x_edges[1:] + x_edges[:-1])
    x_step = x_edges[1] - x_edges[0]
    total = 0.0
    for x_value in x_mid:
        y_low, y_high = x_value**2, 1.0
        if y_high - y_low <= 0.0:
            continue
        y_edges = np.linspace(y_low, y_high, samples + 1)
        y_mid = 0.5 * (y_edges[1:] + y_edges[:-1])
        y_step = y_edges[1] - y_edges[0]
        height = 1.0 - y_mid
        total += np.sum(density(x_value, y_mid) * height) * y_step * x_step
    return float(total)


def mass_horizontal_order(samples: int = 900) -> float:
    """Return the mass with x innermost, then z, then y, by a midpoint rule."""
    y_edges = np.linspace(0.0, 1.0, samples + 1)
    y_mid = 0.5 * (y_edges[1:] + y_edges[:-1])
    y_step = y_edges[1] - y_edges[0]
    total = 0.0
    for y_value in y_mid:
        half_width = np.sqrt(y_value)
        x_edges = np.linspace(-half_width, half_width, samples + 1)
        x_mid = 0.5 * (x_edges[1:] + x_edges[:-1])
        x_step = x_edges[1] - x_edges[0]
        total += np.sum(density(x_mid, y_value) * (1.0 - y_value)) * x_step * y_step
    return float(total)


def monte_carlo_volume(samples: int = 4_000_000) -> float:
    """Return the volume of the solid by sampling its bounding box."""
    generator = np.random.default_rng(47)
    points = generator.uniform(-1.0, 1.0, size=(samples, 3))
    x_value = points[:, 0]
    y_value = 0.5 * (points[:, 1] + 1.0)
    z_value = 0.5 * (points[:, 2] + 1.0)
    inside = (y_value >= x_value**2) & (z_value <= 1.0 - y_value)
    return float(2.0 * inside.mean())


def main() -> None:
    """Run the intersection checks and the two order comparisons."""
    check_intersections()
    vertical = mass_vertical_order()
    horizontal = mass_horizontal_order()
    print("mass, z innermost =", vertical)
    print("mass, x innermost =", horizontal)
    print("relative gap      =", abs(vertical - horizontal) / vertical)
    assert abs(vertical - horizontal) < 1e-3 * vertical
    print("volume by sampling =", monte_carlo_volume(), " volume by formula =", 8.0 / 15.0)


if __name__ == "__main__":
    main()
