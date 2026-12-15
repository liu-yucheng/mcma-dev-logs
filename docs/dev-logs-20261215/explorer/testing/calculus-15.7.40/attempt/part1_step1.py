"""Verify the mass and center of mass for the solid in Exercise 15.7.40.

The solid E has the bounds -1 <= y <= 1, 0 <= z <= 1 - y^2, and 0 <= x <= 1 - z.
The density is rho = 4.
The script uses exact symbolic integration and independent numerical quadrature.
"""

import sympy as sp
from scipy import integrate


def main() -> None:
    """Compute every integral exactly and compare with a numerical result."""
    x, y, z = sp.symbols("x y z", real=True)
    density = 4

    mass = sp.integrate(
        sp.integrate(sp.integrate(density, (x, 0, 1 - z)), (z, 0, 1 - y**2)),
        (y, -1, 1),
    )
    moment_yz = sp.integrate(
        sp.integrate(sp.integrate(density * x, (x, 0, 1 - z)), (z, 0, 1 - y**2)),
        (y, -1, 1),
    )
    moment_xz = sp.integrate(
        sp.integrate(sp.integrate(density * y, (x, 0, 1 - z)), (z, 0, 1 - y**2)),
        (y, -1, 1),
    )
    moment_xy = sp.integrate(
        sp.integrate(sp.integrate(density * z, (x, 0, 1 - z)), (z, 0, 1 - y**2)),
        (y, -1, 1),
    )
    center_x = sp.simplify(moment_yz / mass)
    center_y = sp.simplify(moment_xz / mass)
    center_z = sp.simplify(moment_xy / mass)

    print("mass =", mass)
    print("M_yz =", moment_yz, " M_xz =", moment_xz, " M_xy =", moment_xy)
    print("center =", (center_x, center_y, center_z))

    assert sp.simplify(mass - sp.Rational(16, 5)) == 0
    assert sp.simplify(moment_yz - sp.Rational(8, 7)) == 0
    assert sp.simplify(moment_xz) == 0
    assert sp.simplify(moment_xy - sp.Rational(32, 35)) == 0
    assert sp.simplify(center_x - sp.Rational(5, 14)) == 0
    assert sp.simplify(center_y) == 0
    assert sp.simplify(center_z - sp.Rational(2, 7)) == 0

    def integral_moment(power: int, coordinate: str):
        """Return one pointwise integrand after the x integral is complete."""

        def inner(z_value: float, y_value: float) -> float:
            """Return the density-weighted integrand at a fixed y and z."""
            width = 1.0 - z_value
            if coordinate == "x":
                return density * 0.5 * width**2
            if coordinate == "y":
                return density * y_value**power * width
            return density * z_value**power * width

        return inner

    numeric_mass = float(integrate.dblquad(
        lambda z_value, y_value: density * (1.0 - z_value),
        -1.0, 1.0, lambda y_value: 0.0, lambda y_value: 1.0 - y_value**2,
    )[0])
    numeric_myz = float(integrate.dblquad(
        integral_moment(1, "x"), -1.0, 1.0,
        lambda y_value: 0.0, lambda y_value: 1.0 - y_value**2,
    )[0])
    numeric_mxz = float(integrate.dblquad(
        integral_moment(1, "y"), -1.0, 1.0,
        lambda y_value: 0.0, lambda y_value: 1.0 - y_value**2,
    )[0])
    numeric_mxy = float(integrate.dblquad(
        integral_moment(1, "z"), -1.0, 1.0,
        lambda y_value: 0.0, lambda y_value: 1.0 - y_value**2,
    )[0])
    print("numeric =", numeric_mass, numeric_myz, numeric_mxz, numeric_mxy)
    assert abs(numeric_mass - 16 / 5) < 1e-9
    assert abs(numeric_myz - 8 / 7) < 1e-9
    assert abs(numeric_mxz) < 1e-9
    assert abs(numeric_mxy - 32 / 35) < 1e-9
    print("All exact and numerical checks passed.")


if __name__ == "__main__":
    main()
