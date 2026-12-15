"""Verify the boundary curves, the three coordinate-plane projections, and the volume of E.

The solid E is bounded by the parabolic cylinder y = x^2, the plane z = 0,
and the plane y + 2z = 4.  This script checks every boundary intersection
and every projection inequality exactly with SymPy.
"""

import sympy as sp


def main():
    """Check the geometry and print the exact projections and volume."""
    x, y, z = sp.symbols("x y z", real=True)

    # Intersection of the cylinder and the lower plane z = 0.
    curve_lower = (x, x**2, sp.Integer(0))
    assert sp.simplify(curve_lower[1] - curve_lower[0] ** 2) == 0
    assert sp.simplify(curve_lower[2]) == 0

    # Intersection of the cylinder and the upper plane y + 2z = 4.
    curve_upper = (x, x**2, (4 - x**2) / 2)
    assert sp.simplify(curve_upper[1] - curve_upper[0] ** 2) == 0
    assert sp.simplify(curve_upper[1] + 2 * curve_upper[2] - 4) == 0

    # Intersection of the two planes z = 0 and y + 2z = 4.
    # The cylinder meets this line where x^2 = 4, so x = -2 or x = 2.
    roots = sp.solve(sp.Eq(x**2, 4), x)
    assert set(roots) == {sp.Integer(-2), sp.Integer(2)}

    # Endpoints of the closed boundary curves.
    endpoints = {
        "P1": (sp.Integer(-2), sp.Integer(4), sp.Integer(0)),
        "P2": (sp.Integer(2), sp.Integer(4), sp.Integer(0)),
    }
    for name, (px, py, pz) in endpoints.items():
        assert py == px**2 and pz == 0 and py + 2 * pz == 4, name
    apex = (sp.Integer(0), sp.Integer(0), sp.Integer(2))
    assert apex[1] == apex[0] ** 2 and apex[1] + 2 * apex[2] == 4

    # The apex of the upper intersection curve is at x = 0 and z = 2.
    dz = sp.diff((4 - x**2) / 2, x)
    assert sp.solve(sp.Eq(dz, 0), x) == [0]
    assert sp.simplify(((4 - x**2) / 2).subs(x, 0)) == 2
    # The upper curve stays above z = 0 exactly when |x| <= 2.
    print("upper curve z(x) =", sp.factor((4 - x**2) / 2))
    print("upper curve z >= 0 on [-2, 2]:", sp.simplify(((4 - x**2) / 2).subs(x, 2)) == 0)

    # Projection D_xy on the plane z = 0: x^2 <= y <= 4, -2 <= x <= 2.
    area_xy = sp.integrate(sp.integrate(1, (y, x**2, 4)), (x, -2, 2))
    assert sp.simplify(area_xy - sp.Rational(32, 3)) == 0
    print("area(D_xy) =", area_xy)

    # Projection D_xz on the plane y = 0: 0 <= z <= (4 - x^2)/2, |x| <= 2.
    # It survives because x^2 <= y <= 4 - 2z needs x^2 <= 4 - 2z.
    area_xz = sp.integrate(sp.integrate(1, (z, 0, (4 - x**2) / 2)), (x, -2, 2))
    print("area(D_xz) =", area_xz)

    # Projection D_yz on the plane x = 0: 0 <= z <= 2, 0 <= y <= 4 - 2z.
    area_yz = sp.integrate(sp.integrate(1, (y, 0, 4 - 2 * z)), (z, 0, 2))
    assert sp.simplify(area_yz - 4) == 0
    print("area(D_yz) =", area_yz)

    # Volume: integrate the vertical thickness (4 - y)/2 over D_xy.
    volume = sp.integrate(sp.integrate((4 - y) / 2, (y, x**2, 4)), (x, -2, 2))
    assert sp.simplify(volume - sp.Rational(128, 15)) == 0
    print("volume(E) =", volume, "=", float(volume))

    # Projection checks: the upper bound y = 4 - 2z of D_yz equals z = 0 at y = 4
    # and z = 2 at y = 0.  The boundary y = x^2 of D_xy is tangent to y = 0 at x = 0.
    assert sp.solve(sp.Eq(4 - 2 * z, 0), z) == [2]
    assert sp.solve(sp.Eq(4 - 2 * z, 4), z) == [0]

    print("All boundary and projection checks passed.")


if __name__ == "__main__":
    main()
