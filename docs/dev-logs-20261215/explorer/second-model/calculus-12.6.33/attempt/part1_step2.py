"""Verify the classification of the reduced surface.

The reduced standard form is x^2 + (y - 2)^2 / 4 + (z - 3)^2 = 1.
The script checks, with SymPy, the completed-square value at the center, the
axis extents through the center, the three central traces, the tangency with
the plane y = 0, and the semiaxis endpoint points. It then re-derives the
extents and the trace bounds numerically from NumPy surface samples.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)

ORIGINAL_LHS = 4 * X**2 + Y**2 + 4 * Z**2 - 4 * Y - 24 * Z + 36
STANDARD_LHS = X**2 + (Y - 2) ** 2 / 4 + (Z - 3) ** 2


def symbolic_checks():
    """Confirm center value, extents, traces, tangency, and endpoints with SymPy."""
    # (a) The completed-square value at the center is the additive constant -4.
    at_center = ORIGINAL_LHS.subs({X: 0, Y: 2, Z: 3})
    print("original LHS at the center (0, 2, 3):", at_center)
    assert at_center == -4, "the completed-square constant is wrong"

    # (b) Extents of the surface along the three center axes.
    xs = sorted(sp.solve(sp.Eq(STANDARD_LHS.subs({Y: 2, Z: 3}), 1), X))
    ys = sorted(sp.solve(sp.Eq(STANDARD_LHS.subs({X: 0, Z: 3}), 1), Y))
    zs = sorted(sp.solve(sp.Eq(STANDARD_LHS.subs({X: 0, Y: 2}), 1), Z))
    print("x extent through the center:", xs)
    print("y extent through the center:", ys)
    print("z extent through the center:", zs)
    assert xs == [-1, 1] and ys == [0, 4] and zs == [2, 4], "extents disagree"

    # (c) The three central traces are the expected conics.
    trace_z = sp.expand(STANDARD_LHS.subs(Z, 3))
    trace_y = sp.expand(STANDARD_LHS.subs(Y, 2))
    trace_x = sp.expand(STANDARD_LHS.subs(X, 0))
    assert sp.simplify(trace_z - (X**2 + (Y - 2) ** 2 / 4)) == 0
    assert sp.simplify(trace_y - (X**2 + (Z - 3) ** 2)) == 0
    assert sp.simplify(trace_x - ((Y - 2) ** 2 / 4 + (Z - 3) ** 2)) == 0
    print("trace z=3: x^2 + (y-2)^2/4 = 1  -> ellipse, semiaxes 1 (x) and 2 (y)")
    print("trace y=2: x^2 + (z-3)^2   = 1  -> circle, radius 1")
    print("trace x=0: (y-2)^2/4 + (z-3)^2 = 1  -> ellipse, semiaxes 2 (y) and 1 (z)")

    # (d) Tangency with the plane y = 0: exactly one real surface point.
    # The slice x^2 + (z - 3)^2 = 0 is a sum of two squares. Solve it, then keep
    # only the parameter values that make both coordinates real.
    families = sp.solve(sp.Eq(STANDARD_LHS.subs(Y, 0), 1), [X, Z], dict=True)
    real_points = set()
    for family in families:
        x_value = sp.simplify(family[X])
        for z_root in sp.solve(sp.Eq(sp.im(x_value), 0), Z):
            z_value = complex(sp.simplify(z_root))
            x_at = complex(sp.simplify(x_value.subs(Z, z_root)))
            if x_at.imag == 0 and z_value.imag == 0:
                real_points.add((int(round(x_at.real)), int(round(z_value.real))))
    print("real surface points with y = 0:", sorted(real_points))
    assert real_points == {(0, 3)}, "tangency point disagrees"

    # (e) The semiaxis endpoints satisfy the original equation exactly.
    endpoints = [(1, 2, 3), (-1, 2, 3), (0, 0, 3), (0, 4, 3), (0, 2, 2), (0, 2, 4)]
    for px, py, pz in endpoints:
        value = ORIGINAL_LHS.subs({X: px, Y: py, Z: pz})
        assert value == 0, "endpoint (%d, %d, %d) is not on the surface" % (px, py, pz)
    print("PASS: all six semiaxis endpoints satisfy the original equation exactly.")


def numerical_checks(count=400_000, seed=777):
    """Re-derive the extents and trace bounds from NumPy surface samples."""
    rng = np.random.default_rng(seed)
    phi = np.arccos(rng.uniform(-1.0, 1.0, count))
    theta = rng.uniform(0.0, 2.0 * np.pi, count)
    xs = np.sin(phi) * np.cos(theta)
    ys = 2.0 * np.sin(phi) * np.sin(theta) + 2.0
    zs = np.cos(phi) + 3.0
    print("sampled x range: [%.6f, %.6f]" % (xs.min(), xs.max()))
    print("sampled y range: [%.6f, %.6f]" % (ys.min(), ys.max()))
    print("sampled z range: [%.6f, %.6f]" % (zs.min(), zs.max()))
    # Random samples approach the exact extremes only within O(1/count), so the
    # tolerance here is 5e-3 rather than machine precision.
    assert abs(xs.min() + 1.0) < 5e-3 and abs(xs.max() - 1.0) < 5e-3
    assert abs(ys.min() - 0.0) < 5e-3 and abs(ys.max() - 4.0) < 5e-3
    assert abs(zs.min() - 2.0) < 5e-3 and abs(zs.max() - 4.0) < 5e-3
    radius = np.sqrt(xs**2 + ((ys - 2.0) / 2.0) ** 2 + (zs - 3.0) ** 2)
    print("max standard-form radius on samples: %.12f (bounded ellipsoid)" % radius.max())
    assert abs(radius.max() - 1.0) < 1e-9, "the parametrization left the standard form"
    # Trace z = 3: the ellipse with x-semiaxis 1 and y-semiaxis 2.
    near = np.abs(zs - 3.0) < 0.02
    x_span = float(xs[near].max() - xs[near].min())
    y_span = float((ys[near] - 2.0).max() - (ys[near] - 2.0).min())
    print("trace z=3 sampled spans: x %.4f, y-2 %.4f" % (x_span, y_span))
    assert x_span > 1.9 and y_span > 3.8, "the central horizontal trace is not the great ellipse"
    # Trace y = 2: the circle of radius 1.
    near = np.abs(ys - 2.0) < 0.02
    circle = np.sqrt(xs[near] ** 2 + (zs[near] - 3.0) ** 2)
    print("trace y=2 sampled radius range: [%.4f, %.4f]" % (circle.min(), circle.max()))
    assert bool(np.all(np.abs(circle - 1.0) < 0.05)), "the vertical trace is not the unit circle"
    print("PASS: numerical extents and traces agree with the classification.")


if __name__ == "__main__":
    symbolic_checks()
    numerical_checks()
