"""Check that the six iterated integrals over the tetrahedron agree."""

import sympy as sp


def main():
    """Evaluate one test integrand in all six orders and compare the results."""
    x, y, z = sp.symbols("x y z", positive=True)
    density = x * y + z

    upper_z = (x + y - 2) / 2
    orders = {
        "dz dy dx": sp.integrate(sp.integrate(sp.integrate(density, (z, 0, upper_z)),
                                             (y, 2 - x, 2)), (x, 0, 2)),
        "dz dx dy": sp.integrate(sp.integrate(sp.integrate(density, (z, 0, upper_z)),
                                             (x, 2 - y, 2)), (y, 0, 2)),
        "dx dz dy": sp.integrate(sp.integrate(sp.integrate(density, (x, 2 - y + 2 * z, 2)),
                                             (z, 0, y / 2)), (y, 0, 2)),
        "dx dy dz": sp.integrate(sp.integrate(sp.integrate(density, (x, 2 - y + 2 * z, 2)),
                                             (y, 2 * z, 2)), (z, 0, 1)),
        "dy dz dx": sp.integrate(sp.integrate(sp.integrate(density, (y, 2 - x + 2 * z, 2)),
                                             (z, 0, x / 2)), (x, 0, 2)),
        "dy dx dz": sp.integrate(sp.integrate(sp.integrate(density, (y, 2 - x + 2 * z, 2)),
                                             (x, 2 * z, 2)), (z, 0, 1)),
    }

    values = {name: sp.simplify(value) for name, value in orders.items()}
    reference = values["dz dy dx"]
    for name, value in values.items():
        assert sp.simplify(value - reference) == 0, (name, value)
        print(f"{name}: {value}")

    # The tetrahedron has volume 2/3, which is one sixth of the 2 by 2 by 1 box.
    volume = sp.integrate(sp.integrate(sp.integrate(1, (z, 0, upper_z)), (y, 2 - x, 2)),
                          (x, 0, 2))
    assert sp.simplify(volume - sp.Rational(2, 3)) == 0
    print(f"volume = {volume}")


if __name__ == "__main__":
    main()
