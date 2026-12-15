"""Verify the mass and the center of mass of Exercise 15.7.40.

The solid is E = {(x, y, z): -1 <= y <= 1, 0 <= z <= 1 - y^2, 0 <= x <= 1 - z}.
The density is the constant 4.
"""

import sympy


def symbolic_values():
    """Return the exact mass and the three moments about the coordinate planes."""
    y, z, x = sympy.symbols("y z x", real=True)
    density = sympy.Integer(4)
    mass = sympy.integrate(sympy.integrate(sympy.integrate(density, (x, 0, 1 - z)),
                                           (z, 0, 1 - y ** 2)), (y, -1, 1))
    moment_yz = sympy.integrate(sympy.integrate(sympy.integrate(density * x, (x, 0, 1 - z)),
                                                (z, 0, 1 - y ** 2)), (y, -1, 1))
    moment_xz = sympy.integrate(sympy.integrate(sympy.integrate(density * y, (x, 0, 1 - z)),
                                                (z, 0, 1 - y ** 2)), (y, -1, 1))
    moment_xy = sympy.integrate(sympy.integrate(sympy.integrate(density * z, (x, 0, 1 - z)),
                                                (z, 0, 1 - y ** 2)), (y, -1, 1))
    return mass, moment_yz, moment_xz, moment_xy


def numeric_values(samples=400000):
    """Return a Monte Carlo estimate of the mass and of the three moments."""
    import numpy as np

    generator = np.random.default_rng(20261208)
    y = generator.uniform(-1.0, 1.0, samples)
    z = generator.uniform(0.0, 1.0, samples)
    x = generator.uniform(0.0, 1.0, samples)
    inside = (z <= 1.0 - y ** 2) & (x <= 1.0 - z)
    volume = 2.0 * 1.0 * 1.0
    weight = volume / samples
    return (4.0 * inside.sum() * weight,
            4.0 * (x * inside).sum() * weight,
            4.0 * (y * inside).sum() * weight,
            4.0 * (z * inside).sum() * weight)


def main():
    """Print the exact values, the center of mass, and the numeric check."""
    mass, moment_yz, moment_xz, moment_xy = symbolic_values()
    center = (moment_yz / mass, moment_xz / mass, moment_xy / mass)
    print("mass =", mass, "=", float(mass))
    print("moment about yz-plane =", moment_yz)
    print("moment about xz-plane =", moment_xz)
    print("moment about xy-plane =", moment_xy)
    print("center of mass =", center)
    numeric = numeric_values()
    print("numeric mass and moments =", [round(value, 4) for value in numeric])
    assert mass == sympy.Rational(16, 5)
    assert moment_yz == sympy.Rational(8, 7)
    assert moment_xz == 0
    assert moment_xy == sympy.Rational(32, 35)
    assert center == (sympy.Rational(5, 14), 0, sympy.Rational(2, 7))
    for exact, estimate in zip((mass, moment_yz, moment_xz, moment_xy), numeric):
        assert abs(float(exact) - estimate) < 0.01
    print("all checks passed")


if __name__ == "__main__":
    main()
