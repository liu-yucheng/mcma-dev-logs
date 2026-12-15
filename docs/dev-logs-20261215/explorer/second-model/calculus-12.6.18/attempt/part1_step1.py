"""Symbolic verification for Section 12.6, Exercise 18.

The surface is 4*x^2 - 16*y^2 + z^2 = 16.

This script checks with SymPy exact arithmetic:

1. The standard form x^2/4 - y^2 + z^2/16 = 1 is the given equation divided by 16,
   so the quadric has two positive squared terms and one negative squared term.
2. Every horizontal trace y = k is the ellipse with semiaxes 2*sqrt(1 + k^2) and
   4*sqrt(1 + k^2), and every point of that ellipse lies on the surface.
3. The trace x = 0 is the hyperbola z^2/16 - y^2 = 1 and the trace z = 0 is the
   hyperbola x^2/4 - y^2 = 1; parametric points of both lie on the surface.
4. At k = -2 and k = 2 the trace in the plane x = k is the line pair z = +-4*y,
   and at k = -4 and k = 4 the trace in the plane z = k is the line pair
   x = +-2*y; every point of those lines lies on the surface.
5. The planes x = +-2 and z = +-4 are the tangent planes at the waist vertices,
   which explains why those traces degenerate to lines.
6. The parametrization covers the whole surface: on the surface the identity
   x^2/4 + z^2/16 = 1 + y^2 holds, so every surface point lies on exactly one
   level ellipse y = k and the surface is one connected sheet.
"""

import sympy as sp

x, y, z, k, t, s = sp.symbols("x y z k t s", real=True)

surface_equation = 4 * x**2 - 16 * y**2 + z**2 - 16


def check_standard_form():
    """Verify the standard form and read off type, axis, and semiaxes."""
    standard = x**2 / 4 - y**2 + z**2 / 16 - 1
    assert sp.simplify(16 * standard - surface_equation) == 0
    # Two positive squared terms (x and z) and one negative squared term (y),
    # right side +1: hyperboloid of one sheet with axis the y-axis.
    assert sp.simplify(x**2 / 4 + z**2 / 16 - y**2 - (standard + 1)) == 0
    print("check 1 ok: x^2/4 + z^2/16 - y^2 = 1 is the given equation divided by 16")
    print("           type: hyperboloid of one sheet, axis the y-axis, a = 2, c = 4")
    return standard


def check_horizontal_traces():
    """Verify every y = k trace is an ellipse with the claimed semiaxes."""
    trace = surface_equation.subs(y, k)
    claimed = 4 * x**2 + z**2 - 16 * (1 + k**2)
    assert sp.expand(trace - claimed) == 0
    semiaxis_x = 2 * sp.sqrt(1 + k**2)
    semiaxis_z = 4 * sp.sqrt(1 + k**2)
    ellipse_x = semiaxis_x * sp.cos(t)
    ellipse_z = semiaxis_z * sp.sin(t)
    residual = sp.simplify(
        surface_equation.subs({x: ellipse_x, y: k, z: ellipse_z}))
    assert residual == 0
    # The waist at y = 0 has semiaxes 2 and 4.
    assert sp.simplify(semiaxis_x.subs(k, 0) - 2) == 0
    assert sp.simplify(semiaxis_z.subs(k, 0) - 4) == 0
    print("check 2 ok: y = k traces are ellipses, semiaxes 2*sqrt(1+k^2) and 4*sqrt(1+k^2)")
    print("           waist ellipse at y = 0: x^2/4 + z^2/16 = 1")


def check_coordinate_hyperbolas():
    """Verify the two coordinate-plane hyperbola traces lie on the surface."""
    # Trace x = 0: z^2/16 - y^2 = 1, hyperbola opening along z.
    branch_z = 4 * sp.cosh(s)
    residual_x0 = sp.simplify(
        surface_equation.subs({x: 0, y: sp.sinh(s), z: branch_z}))
    residual_x0_minus = sp.simplify(
        surface_equation.subs({x: 0, y: sp.sinh(s), z: -branch_z}))
    assert residual_x0 == 0 and residual_x0_minus == 0
    assert sp.simplify((z**2 / 16 - y**2 - 1).subs({y: sp.sinh(s), z: 4 * sp.cosh(s)})) == 0
    # Trace z = 0: x^2/4 - y^2 = 1, hyperbola opening along x.
    branch_x = 2 * sp.cosh(s)
    residual_z0 = sp.simplify(
        surface_equation.subs({x: branch_x, y: sp.sinh(s), z: 0}))
    residual_z0_minus = sp.simplify(
        surface_equation.subs({x: -branch_x, y: sp.sinh(s), z: 0}))
    assert residual_z0 == 0 and residual_z0_minus == 0
    assert sp.simplify((x**2 / 4 - y**2 - 1).subs({x: 2 * sp.cosh(s), y: sp.sinh(s)})) == 0
    print("check 3 ok: x = 0 trace is z^2/16 - y^2 = 1; z = 0 trace is x^2/4 - y^2 = 1")


def check_degenerate_line_traces():
    """Verify the line-pair traces at k = +-2 and k = +-4 lie on the surface."""
    line_pairs = [
        (2, t, 4 * t, "x = 2:  z = +4y"),
        (2, t, -4 * t, "x = 2:  z = -4y"),
        (-2, t, 4 * t, "x = -2: z = +4y"),
        (-2, t, -4 * t, "x = -2: z = -4y"),
        (2 * t, t, 4, "z = 4:  x = +2y"),
        (-2 * t, t, 4, "z = 4:  x = -2y"),
        (2 * t, t, -4, "z = -4: x = +2y"),
        (-2 * t, t, -4, "z = -4: x = -2y"),
    ]
    for line_x, line_y, line_z, name in line_pairs:
        residual = sp.simplify(
            surface_equation.subs({x: line_x, y: line_y, z: line_z}))
        assert residual == 0, name
    print("check 4 ok: all 8 degenerate line traces lie on the surface for every t")


def check_tangent_planes():
    """Verify x = +-2 and z = +-4 are tangent planes at the waist vertices."""
    gradient = (sp.diff(surface_equation, x), sp.diff(surface_equation, y),
                sp.diff(surface_equation, z))
    vertices = [(2, 0, 0), (-2, 0, 0), (0, 0, 4), (0, 0, -4)]
    for vx, vy, vz in vertices:
        point_value = surface_equation.subs({x: vx, y: vy, z: vz})
        assert point_value == 0
        grad_at = tuple(sp.simplify(g.subs({x: vx, y: vy, z: vz})) for g in gradient)
        # The gradient at (2, 0, 0) and (-2, 0, 0) is (+-16, 0, 0): tangent plane x = +-2.
        # The gradient at (0, 0, 4) and (0, 0, -4) is (0, 0, +-8): tangent plane z = +-4.
        if vx != 0:
            assert grad_at == (sp.Integer(16) * sp.sign(vx), 0, 0)
        else:
            assert grad_at == (0, 0, sp.Integer(8) * sp.sign(vz))
    print("check 5 ok: x = +-2 and z = +-4 are the tangent planes at the four waist vertices")


def check_coverage_identity():
    """Verify the parametrization covers the whole surface (one connected sheet)."""
    # On the surface, 4x^2 + z^2 = 16(1 + y^2), hence
    # x^2/4 + z^2/16 = 1 + y^2, so (x/(2*sqrt(1+y^2)))^2 + (z/(4*sqrt(1+y^2)))^2 = 1.
    scaled = (x / (2 * sp.sqrt(1 + y**2)))**2 + (z / (4 * sp.sqrt(1 + y**2)))**2
    # The identity holds because scaled - 1 equals surface_equation / (16*(1 + y^2)).
    difference = sp.simplify(sp.together(scaled - 1)
                             - surface_equation / (16 * (1 + y**2)))
    assert difference == 0
    print("check 6 ok: on the surface x^2/4 + z^2/16 = 1 + y^2 holds identically,")
    print("           so the surface is the union of the level ellipses y = k: one sheet")


def main():
    """Run all symbolic checks."""
    check_standard_form()
    check_horizontal_traces()
    check_coordinate_hyperbolas()
    check_degenerate_line_traces()
    check_tangent_planes()
    check_coverage_identity()
    print("all symbolic checks passed")


if __name__ == "__main__":
    main()
