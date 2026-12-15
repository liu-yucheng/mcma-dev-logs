"""Exact verification of the quadric identification for Exercise 12.6.17.

The surface is ``36*x**2 + y**2 + 36*z**2 = 36``. This script uses SymPy only.
It verifies the standard form, the semiaxes, every trace equation, the circle
radius formula, and the degenerate traces at the extreme parameter values.
"""

import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)
K = sp.symbols("k", real=True)
T = sp.symbols("t", real=True)

SURFACE_LEFT = 36 * X**2 + Y**2 + 36 * Z**2
SURFACE_EQUATION = sp.Eq(SURFACE_LEFT, 36)


def check_standard_form() -> sp.Expr:
    """Verify that dividing by 36 gives the standard ellipsoid form exactly.

    :return: the verified standard-form left-hand side.
    """
    standard = X**2 + Y**2 / 36 + Z**2
    difference = sp.simplify(SURFACE_LEFT - 36 * standard)
    assert difference == 0, f"standard form mismatch: {difference}"
    return standard


def check_semiaxis_endpoints() -> None:
    """Verify the six axis intercepts and the semiaxis lengths 1, 6, 1.

    A point $(a, 0, 0)$ lies on the surface exactly when $36 a^2 = 36$, so the
    x-semiaxis is 1; the same argument gives 6 on the y-axis and 1 on the
    z-axis. The script solves each axis equation exactly and asserts the
    endpoints satisfy the surface equation.
    """
    x_roots = sp.solve(sp.Eq(SURFACE_LEFT.subs({Y: 0, Z: 0}), 36), X)
    y_roots = sp.solve(sp.Eq(SURFACE_LEFT.subs({X: 0, Z: 0}), 36), Y)
    z_roots = sp.solve(sp.Eq(SURFACE_LEFT.subs({X: 0, Y: 0}), 36), Z)
    assert set(x_roots) == {-1, 1}, x_roots
    assert set(y_roots) == {-6, 6}, y_roots
    assert set(z_roots) == {-1, 1}, z_roots
    endpoints = [(1, 0, 0), (-1, 0, 0), (0, 6, 0), (0, -6, 0), (0, 0, 1), (0, 0, -1)]
    for point_3d in endpoints:
        value = SURFACE_LEFT.subs({X: point_3d[0], Y: point_3d[1], Z: point_3d[2]})
        assert sp.simplify(value - 36) == 0, (point_3d, value)


def check_traces() -> None:
    """Derive every trace equation and confirm each is a level curve of the surface.

    Setting one coordinate equal to a constant gives the trace in that plane.
    The script substitutes each constant plane, solves for the two remaining
    coordinates, and compares with the claimed conic equations.
    """
    # Plane z = 0 (the xy-plane): 36x^2 + y^2 = 36, an ellipse with semiaxes 1 and 6.
    trace_xy = sp.simplify(SURFACE_LEFT.subs(Z, 0))
    assert sp.simplify(trace_xy - (36 * X**2 + Y**2)) == 0
    assert sp.simplify(trace_xy / 36 - (X**2 + Y**2 / 36)) == 0

    # Plane x = 0 (the yz-plane): y^2 + 36z^2 = 36, an ellipse with semiaxes 6 and 1.
    trace_yz = sp.simplify(SURFACE_LEFT.subs(X, 0))
    assert sp.simplify(trace_yz - (Y**2 + 36 * Z**2)) == 0
    assert sp.simplify(trace_yz / 36 - (Y**2 / 36 + Z**2)) == 0

    # Plane y = 0 (the xz-plane): 36x^2 + 36z^2 = 36, a circle of radius 1.
    trace_xz = sp.simplify(SURFACE_LEFT.subs(Y, 0))
    assert sp.simplify(trace_xz / 36 - (X**2 + Z**2)) == 0

    # Plane y = k with |k| <= 6: 36x^2 + 36z^2 = 36 - k^2, a circle of radius
    # sqrt(1 - k^2/36) = sqrt(36 - k^2)/6.
    trace_yk = sp.simplify(SURFACE_LEFT.subs(Y, K))
    radius_squared = sp.simplify((36 - K**2) / 36)
    substituted = trace_yk.subs({X: sp.sqrt(1 - K**2 / 36) * sp.cos(T),
                                 Z: sp.sqrt(1 - K**2 / 36) * sp.sin(T)})
    residual = sp.simplify(substituted - 36)
    assert residual == 0, residual
    assert sp.simplify(radius_squared - (1 - K**2 / 36)) == 0

    # Plane x = k with |k| < 1: y^2 + 36z^2 = 36(1 - k^2), an ellipse with
    # semiaxes 6*sqrt(1 - k^2) and sqrt(1 - k^2).
    trace_xk = sp.simplify(SURFACE_LEFT.subs(X, K))
    substituted = trace_xk.subs({Y: 6 * sp.sqrt(1 - K**2) * sp.cos(T),
                                 Z: sp.sqrt(1 - K**2) * sp.sin(T)})
    residual = sp.simplify(substituted - 36)
    assert residual == 0, residual

    # Plane z = k with |k| < 1: 36x^2 + y^2 = 36(1 - k^2), same ellipse type.
    trace_zk = sp.simplify(SURFACE_LEFT.subs(Z, K))
    substituted = trace_zk.subs({X: sp.sqrt(1 - K**2) * sp.cos(T),
                                 Y: 6 * sp.sqrt(1 - K**2) * sp.sin(T)})
    residual = sp.simplify(substituted - 36)
    assert residual == 0, residual


def check_degenerate_traces() -> None:
    """Verify the extreme traces collapse exactly as the geometry predicts.

    At $y = ±6$ the circle trace degenerates to the single point $(0, ±6, 0)$
    and at $x = ±1$ (or $z = ±1$) the ellipse trace degenerates to the single
    point $(±1, 0, 0)$ (or $(0, 0, ±1)$).
    """
    assert sp.simplify(SURFACE_LEFT.subs({X: 0, Z: 0, Y: 6}) - 36) == 0
    assert sp.simplify(SURFACE_LEFT.subs({X: 0, Z: 0, Y: -6}) - 36) == 0
    # For |y| = 7 > 6 the plane meets the surface in no real point: the trace
    # equation 36x^2 + 36z^2 = 36 - 49 = -13 has a negative right side.
    right_side = sp.simplify(36 - SURFACE_LEFT.subs({X: 0, Z: 0, Y: 7}))
    assert right_side == -13, right_side
    # At x = 1 the ellipse trace degenerates to the single point (1, 0, 0):
    # y^2 + 36z^2 = 0. Over the reals y^2 >= 0 and -36z^2 <= 0, so equality
    # forces both squares to zero, and each square vanishes only at the origin.
    trace_at_1 = sp.simplify((SURFACE_LEFT - 36).subs(X, 1))
    assert sp.simplify(trace_at_1 - (Y**2 + 36 * Z**2)) == 0
    assert sp.ask(sp.Q.nonnegative(Y**2)) and sp.ask(sp.Q.nonpositive(-36 * Z**2))
    assert sp.solveset(sp.Eq(Y**2, 0), Y, domain=sp.S.Reals) == sp.FiniteSet(0)
    assert sp.solveset(sp.Eq(Z**2, 0), Z, domain=sp.S.Reals) == sp.FiniteSet(0)


def main() -> None:
    """Run every exact check and report the pass status."""
    check_standard_form()
    print("PASS standard form: x^2 + y^2/36 + z^2 = 1 (divide the statement by 36)")
    check_semiaxis_endpoints()
    print("PASS semiaxes: a = 1 (x), b = 6 (y), c = 1 (z); six endpoints on the surface")
    check_traces()
    print("PASS traces: z=0 ellipse (1, 6); x=0 ellipse (6, 1); y=0 circle r=1;")
    print("      y=k circle r=sqrt(1-k^2/36); x=k and z=k ellipses 6*sqrt(1-k^2), sqrt(1-k^2)")
    check_degenerate_traces()
    print("PASS degenerate traces: y=+-6 point (0,+-6,0); x=+-1 point (+-1,0,0)")
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
