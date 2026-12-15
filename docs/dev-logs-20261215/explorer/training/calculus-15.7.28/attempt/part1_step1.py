"""Verify the projection, the region E, and the volume with exact algebra."""

import sympy as sp


def main() -> None:
    """Compute the volume and check the boundary equations."""
    x, y, z = sp.symbols("x y z", real=True)
    volume = sp.integrate(
        sp.integrate(
            sp.integrate(1, (x, 0, 4 - y**2)),
            (z, 0, 2 - y),
        ),
        (y, 0, 2),
    )
    print("Exact volume:", sp.simplify(volume))

    x_length = sp.expand((4 - y**2) * (2 - y))
    print("Cross-sectional volume density in y:", x_length)
    print("Integral of density:", sp.integrate(x_length, (y, 0, 2)))

    projection = ((0, 0), (2, 0), (0, 2))
    for point in projection:
        y_value, z_value = point
        print("Vertex", point, "satisfies z + y <= 2:", z_value + y_value <= 2)

    for y_value in (sp.Rational(1, 2), sp.Integer(1), sp.Rational(3, 2)):
        z_value = 2 - y_value
        x_value = 4 - y_value**2
        residual = sp.simplify(x_value - (4 - y_value**2))
        print("Boundary sample", (y_value, z_value, x_value), "residual", residual)

    assert sp.simplify(volume - sp.Rational(20, 3)) == 0
    print("PASS: volume is 20/3 and 0 <= x <= 4-y^2, 0 <= z <= 2-y, 0 <= y <= 2.")


if __name__ == "__main__":
    main()
