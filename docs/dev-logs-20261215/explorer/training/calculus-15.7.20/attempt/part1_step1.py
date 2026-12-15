"""Verify the intersection circle, projection disk, and vertical bounds of the solid."""

import sympy as sp


def main():
    """Derive the projection radius and check that the upper surface is above the lower surface."""
    radial_squared = sp.symbols("radial_squared", nonnegative=True)
    intersection = sp.solve(
        sp.Eq(radial_squared, 8 - radial_squared), radial_squared
    )
    radius_squared = intersection[0]
    radius = sp.sqrt(radius_squared)
    height_gap = sp.factor(8 - 2 * radial_squared)

    print("intersection value of x^2 + z^2:", radius_squared)
    print("projection radius:", radius)
    print("vertical gap between surfaces:", height_gap)

    assert radius_squared == 4
    assert radius == 2
    assert sp.simplify(height_gap - (8 - 2 * radial_squared)) == 0
    assert height_gap.subs(radial_squared, 4) == 0
    assert height_gap.subs(radial_squared, 0) == 8
    assert height_gap.subs(radial_squared, sp.Rational(5, 2)) > 0

    theta = sp.symbols("theta", real=True)
    x_boundary = 2 * sp.cos(theta)
    z_boundary = 2 * sp.sin(theta)
    lower_height = sp.simplify(x_boundary**2 + z_boundary**2)
    upper_height = sp.simplify(8 - x_boundary**2 - z_boundary**2)
    print("height on the rim from the lower paraboloid:", lower_height)
    print("height on the rim from the upper paraboloid:", upper_height)
    assert lower_height == 4
    assert upper_height == 4

    print("Checked: the projection is the disk x^2 + z^2 <= 4.")
    print("Checked: the solid is x^2 + z^2 <= y <= 8 - x^2 - z^2 on that disk.")


if __name__ == "__main__":
    main()
