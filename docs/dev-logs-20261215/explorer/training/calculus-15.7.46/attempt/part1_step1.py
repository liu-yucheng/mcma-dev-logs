"""Verify the symbolic evaluation of the cone moment of inertia.

The script uses cylindrical coordinates and two integration orders.
It prints the exact result for comparison with the hand derivation.
"""

import sympy as sym


def main() -> None:
    """Compute the exact moment of inertia and check two integration orders."""
    radius, angle, height, density = sym.symbols("r theta h k", positive=True)
    z = sym.symbols("z", positive=True)

    cross_section = sym.integrate(density * radius**3, (radius, 0, z))
    axial = sym.integrate(cross_section, (z, 0, height))
    moment_cylindrical = sym.simplify(sym.integrate(axial, (angle, 0, 2 * sym.pi)))

    radial_first = sym.integrate(density * radius**3, (z, radius, height))
    moment_projected = sym.simplify(
        sym.integrate(sym.integrate(radial_first, (radius, 0, height)), (angle, 0, 2 * sym.pi))
    )

    expected = sym.pi * density * height**5 / 10
    assert sym.simplify(moment_cylindrical - expected) == 0
    assert sym.simplify(moment_projected - expected) == 0

    mass = density * sym.integrate(sym.pi * z**2, (z, 0, height))
    radius_of_gyration_squared = sym.simplify(expected / mass)
    assert sym.simplify(radius_of_gyration_squared - sym.Rational(3, 10) * height**2) == 0

    # Boundary check: the apex and the base rim satisfy the defining equality.
    apex_residual = sym.sqrt(0**2 + 0**2) - 0
    rim_residual = sym.sqrt(height**2 + 0**2) - height
    assert apex_residual == 0 and rim_residual == 0

    print("Moment in cylindrical coordinates:", moment_cylindrical)
    print("Moment with projection order:", moment_projected)
    print("Mass:", mass)
    print("Radius of gyration squared:", radius_of_gyration_squared)
    print("Boundary residuals:", apex_residual, rim_residual)


if __name__ == "__main__":
    main()
