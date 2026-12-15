"""Verify the solid's bounds and its volume by exact and numerical methods."""

import numpy as np
import sympy as sp
from scipy import integrate as spi


def main() -> None:
    """Compute the volume in three independent ways."""
    x, y, z = sp.symbols("x y z", real=True)
    upper_plane = 1 - y
    lower_plane = 0

    # The two planes meet at y = 1.  The cylinder y = x^2 meets that
    # line at x = -1 and x = 1.  Thus the bounded projection is
    # -1 <= x <= 1 and x^2 <= y <= 1.
    intersections = sp.solve(sp.Eq(x**2, 1), x)
    assert intersections == [-1, 1]

    thickness = sp.integrate(1, (z, lower_plane, upper_plane))
    inner = sp.integrate(1, (z, 0, 1 - y))
    middle = sp.integrate(inner, (y, x**2, 1))
    volume = sp.integrate(middle, (x, -1, 1))
    assert sp.simplify(thickness - (1 - y)) == 0
    assert sp.simplify(middle - (sp.Rational(1, 2) - x**2 + x**4 / 2)) == 0
    assert sp.simplify(volume - sp.Rational(8, 15)) == 0

    # Independent order: integrate x first, then y, then z.
    width = 2 * sp.sqrt(y)
    volume_order_two = sp.integrate(sp.integrate(width, (y, 0, 1 - z)), (z, 0, 1))
    assert sp.simplify(volume_order_two - sp.Rational(8, 15)) == 0

    # Independent order: integrate y first, then x, then z.
    thickness_order_three = (1 - z) - x**2
    volume_order_three = sp.integrate(sp.integrate(thickness_order_three, (x, -sp.sqrt(1 - z), sp.sqrt(1 - z))), (z, 0, 1))
    assert sp.simplify(volume_order_three - sp.Rational(8, 15)) == 0

    numerical, numerical_error = spi.dblquad(
        lambda y_value, x_value: 1.0 - y_value,
        -1.0,
        1.0,
        lambda x_value: x_value**2,
        lambda x_value: 1.0,
        epsabs=1e-12,
        epsrel=1e-12,
    )
    assert abs(numerical - 8.0 / 15.0) < 1e-11

    # Boundary audit at representative points on the top curved edge.
    boundary_checks = []
    for x_value in (-1.0, -0.5, 0.0, 0.5, 1.0):
        y_value = x_value**2
        z_value = 1.0 - y_value
        residual_cylinder = y_value - x_value**2
        residual_top_plane = y_value + z_value - 1.0
        boundary_checks.append((x_value, y_value, z_value, residual_cylinder, residual_top_plane))
        assert abs(residual_cylinder) < 1e-15
        assert abs(residual_top_plane) < 1e-15

    print("exact volume =", sp.simplify(volume))
    print("order two volume =", sp.simplify(volume_order_two))
    print("order three volume =", sp.simplify(volume_order_three))
    print("numerical volume =", format(numerical, ".15f"), "error =", numerical_error)
    print("intersection x-values =", intersections)
    for row in boundary_checks:
        print("x=%.2f, y=%.2f, z=%.2f, cylinder residual=%.1e, top-plane residual=%.1e" % row)
    assert np.isclose(numerical, float(sp.Rational(8, 15)), rtol=0, atol=1e-11)
    print("PASS: 8/15")


if __name__ == "__main__":
    main()
