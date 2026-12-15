"""Compute the enclosed volume exactly with SymPy.

The solid is the radial graph rho = 1 + (1/5) sin(6 theta) sin(5 phi) in spherical coordinates.
This script evaluates the spherical-coordinate volume integral in closed form and checks the
key intermediate integrals.
"""

import sympy as sp


def main() -> None:
    """Integrate the volume element and print the exact result."""
    theta, phi = sp.symbols("theta phi", real=True)
    bumpy_radius = 1 + sp.Rational(1, 5) * sp.sin(6 * theta) * sp.sin(5 * phi)

    # Volume element in spherical coordinates: rho^2 sin(phi) d(rho) d(phi) d(theta).
    volume = sp.integrate(
        sp.Rational(1, 3) * bumpy_radius**3 * sp.sin(phi),
        (theta, 0, 2 * sp.pi),
        (phi, 0, sp.pi),
    )
    volume = sp.simplify(volume)

    # Intermediate azimuthal average and polar integral.
    azimuthal_average = sp.simplify(
        sp.integrate(bumpy_radius**3, (theta, 0, 2 * sp.pi)) / (2 * sp.pi)
    )
    polar_integral = sp.simplify(sp.integrate(sp.sin(5 * phi) ** 2 * sp.sin(phi), (phi, 0, sp.pi)))

    expected = sp.Rational(136, 99) * sp.pi
    assert sp.simplify(volume - expected) == 0, "The closed form does not match the derivation."
    assert sp.simplify(polar_integral - sp.Rational(100, 99)) == 0, "The polar integral is wrong."
    assert sp.simplify(azimuthal_average - (1 + sp.Rational(3, 50) * sp.sin(5 * phi) ** 2)) == 0, (
        "The azimuthal average is wrong."
    )

    print("theta-integrated rho^3 / (2 pi) =", azimuthal_average)
    print("Integral of sin^2(5 phi) sin(phi) =", polar_integral)
    print("Exact volume =", volume)
    print("Decimal volume =", sp.N(volume, 20))


if __name__ == "__main__":
    main()
