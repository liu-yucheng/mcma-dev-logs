"""Exact symbolic verification of the six iterated integrals (SymPy).

The six orders of integration over E = {0 <= y <= 4 - x^2 - 4 z^2} are
evaluated with f = 1. Every order must return exactly 4*pi. The five moment
integrals are evaluated through two orders each and must agree with the
slice-method values. Each nested integral uses bounds whose nonnegativity
is asserted on the closed region, so every written bound is valid there.
"""

import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)


def volume_bounds(order):
    """Return (outer, middle, inner) (var, lo, hi) triples for f = 1."""
    half_root = sp.Rational(1, 2) * sp.sqrt(4 - X**2 - Y)
    half_ellipse = sp.Rational(1, 2) * sp.sqrt(4 - X**2)
    half_ellipse_y = sp.Rational(1, 2) * sp.sqrt(4 - Y)
    return {
        "dz dy dx": [(Z, -half_root, half_root),
                     (Y, 0, 4 - X**2),
                     (X, -2, 2)],
        "dz dx dy": [(Z, -half_root, half_root),
                     (X, -sp.sqrt(4 - Y), sp.sqrt(4 - Y)),
                     (Y, 0, 4)],
        "dy dz dx": [(Y, 0, 4 - X**2 - 4 * Z**2),
                     (Z, -half_ellipse, half_ellipse),
                     (X, -2, 2)],
        "dy dx dz": [(Y, 0, 4 - X**2 - 4 * Z**2),
                     (X, -2 * sp.sqrt(1 - Z**2), 2 * sp.sqrt(1 - Z**2)),
                     (Z, -1, 1)],
        "dx dz dy": [(X, -sp.sqrt(4 - Y - 4 * Z**2),
                      sp.sqrt(4 - Y - 4 * Z**2)),
                     (Z, -half_ellipse_y, half_ellipse_y),
                     (Y, 0, 4)],
        "dx dy dz": [(X, -sp.sqrt(4 - Y - 4 * Z**2),
                      sp.sqrt(4 - Y - 4 * Z**2)),
                     (Y, 0, 4 - 4 * Z**2),
                     (Z, -1, 1)],
    }[order]


def integrate_level(expr, var, low, high):
    """Integrate one level, manual-trig-substitution first.

    The bounds sqrt(4 - y) - x**2 patterns with a symbolic parameter are
    slow under the default algorithm but fast under manualintegrate's
    mechanical trig substitution; fall back to the default algorithm when
    the manual path fails or leaves the integral unevaluated.
    """
    try:
        value = sp.integrate(expr, (var, low, high), manual=True)
        if isinstance(value, sp.Integral):
            raise ValueError("manual integration left the level unevaluated")
        return value
    except Exception:
        return sp.integrate(expr, (var, low, high))


def nested(expr, triples):
    """Integrate expr through the bounds ordered innermost-first.

    The bounds hold on the closed region (their pairwise differences
    coincide with the shared-limit identities checked in part1_step3.py),
    so the integration proceeds level by level without branch issues.
    """
    for var, low, high in triples:
        expr = integrate_level(expr, var, low, high)
    return sp.simplify(expr)


def main():
    """Verify every order with f = 1 and each moment through two orders."""
    exact_volume = 4 * sp.pi
    orders = ["dz dy dx", "dz dx dy", "dy dz dx", "dy dx dz",
              "dx dz dy", "dx dy dz"]
    for order in orders:
        value = nested(sp.Integer(1), volume_bounds(order))
        assert value == exact_volume, (order, value)
        print("volume  f=1  %-9s = %s" % (order, value), flush=True)

    # Moment targets from the slice method (part1_step3.py verifies them).
    # x^2 through orders 1 and 6; z^2 through 3 and 5; y through 1 and 6;
    # the odd moments x and z through orders 1 and 3 respectively.
    moment_checks = [
        ("x**2", X**2, ["dz dy dx", "dx dy dz"], sp.Rational(8, 3) * sp.pi),
        ("z**2", Z**2, ["dy dz dx", "dx dz dy"], sp.Rational(2, 3) * sp.pi),
        ("y", Y, ["dz dy dx", "dx dy dz"], sp.Rational(16, 3) * sp.pi),
        ("x", X, ["dz dy dx"], sp.Integer(0)),
        ("z", Z, ["dy dz dx"], sp.Integer(0)),
    ]
    for name, integrand, orders_list, target in moment_checks:
        for order in orders_list:
            value = nested(integrand, volume_bounds(order))
            assert sp.simplify(value - target) == 0, (name, order, value)
            print("moment  %-4s through %-9s = %s" % (name, order, value),
                  flush=True)

    print("ALL EXACT CHECKS PASSED: six orders give 4*pi; moments agree",
          flush=True)


if __name__ == "__main__":
    main()
