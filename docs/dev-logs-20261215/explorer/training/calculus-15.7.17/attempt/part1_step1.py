"""Verify the geometry and the exact symbolic value of the triple integral."""

import sympy as sp


def main() -> None:
    """Check the intersection and evaluate the integral with SymPy."""
    x, r, theta, y, z = sp.symbols("x r theta y z", real=True)

    # The paraboloid meets the plane where 4 y^2 + 4 z^2 = 4.
    intersection_relation = sp.simplify(4 * (y**2 + z**2) - 4)
    circle = sp.Eq(y**2 + z**2, 1)
    print("Intersection after division by 4:", sp.simplify(intersection_relation / 4), "= 0")
    print("Projection boundary:", circle)

    # Sample the intersection circle and check the surface equations.
    sample_angles = [sp.Rational(k, 12) * sp.pi for k in range(24)]
    residuals = [
        sp.simplify(4 * (sp.cos(t) ** 2 + sp.sin(t) ** 2) - 4) for t in sample_angles
    ]
    print("Maximum intersection residual:", max(abs(value) for value in residuals))

    # Cylindrical coordinates about the x-axis: y = r cos(theta), z = r sin(theta).
    integrand = x * r
    cylindrical_value = sp.integrate(
        integrand, (x, 4 * r**2, 4), (r, 0, 1), (theta, 0, 2 * sp.pi)
    )
    cylindrical_value = sp.simplify(cylindrical_value)

    # Independent exact evaluation by slicing perpendicular to the x-axis.
    slice_value = sp.integrate(x * sp.pi * x / 4, (x, 0, 4))
    slice_value = sp.simplify(slice_value)

    # Independent exact evaluation by integrating first in x and then over D.
    disk_value = sp.integrate(
        sp.integrate(
            sp.Rational(1, 2) * (16 - 16 * (y**2 + z**2) ** 2),
            (z, -sp.sqrt(1 - y**2), sp.sqrt(1 - y**2)),
        ),
        (y, -1, 1),
    )
    disk_value = sp.simplify(disk_value)

    print("Cylindrical integral:", cylindrical_value)
    print("Slice integral:", slice_value)
    print("Projection-first integral:", disk_value)
    print("Numeric value:", sp.N(cylindrical_value, 30))

    expected = 16 * sp.pi / 3
    assert sp.simplify(cylindrical_value - expected) == 0
    assert sp.simplify(slice_value - expected) == 0
    assert sp.simplify(disk_value - expected) == 0
    assert all(value == 0 for value in residuals)
    print("Exact checks passed.")


if __name__ == "__main__":
    main()
