"""Symbolic verification of the intersection and the solid description."""

import sympy as sp


def main() -> None:
    """Solve the intersection equation and check the cylindrical description."""
    r = sp.symbols("r", nonnegative=True)
    lower = r**2
    upper = 5 - r**2

    solutions = sp.solve(sp.Eq(lower, upper), r)
    radius = [value for value in solutions if value.is_nonnegative][0]
    height = sp.simplify(lower.subs(r, radius))

    assert sp.simplify(radius**2 - sp.Rational(5, 2)) == 0
    assert sp.simplify(height - sp.Rational(5, 2)) == 0
    assert sp.simplify(upper.subs(r, radius) - height) == 0

    radial_gap = sp.factor(upper - lower)
    assert sp.simplify(radial_gap - (5 - 2 * r**2)) == 0
    assert sp.solve(sp.Eq(radial_gap, 0), r) == [radius]

    volume = 2 * sp.pi * sp.integrate(r * (upper - lower), (r, 0, radius))
    volume_check = sp.simplify(
        2 * sp.pi * sp.integrate(r * (5 - 2 * r**2), (r, 0, radius))
    )
    assert sp.simplify(volume - sp.Rational(25, 4) * sp.pi) == 0
    assert sp.simplify(volume - volume_check) == 0

    print("lower =", lower)
    print("upper =", upper)
    print("common radius =", radius, "=", sp.N(radius, 16))
    print("common height =", height)
    print("density of radial gap =", radial_gap)
    print("solid = {(r, theta, z): 0 <= r <=", radius, ", r^2 <= z <= 5 - r^2}")
    print("volume =", volume, "=", sp.N(volume, 16))


if __name__ == "__main__":
    main()
