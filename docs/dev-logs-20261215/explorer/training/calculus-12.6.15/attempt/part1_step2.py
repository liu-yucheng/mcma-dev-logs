"""Verify the three trace families of the surface -x**2 + 4*y**2 - z**2 = 4.

Each trace sets one coordinate equal to a constant k, identifies the plane curve,
records the parameter range, and checks sample points with NumPy.
"""

import numpy as np
import sympy as sp

X, Y, Z, K = sp.symbols("x y z k", real=True)


def equation_left_side():
    """Return the left side of the given surface equation."""
    return -X**2 + 4 * Y**2 - Z**2


def check_symbolic_traces():
    """Check the algebraic form of each trace family with SymPy."""
    lhs = equation_left_side() - 4

    # Planes y = k: x**2 + z**2 = 4(k**2 - 1).
    trace_y = sp.expand(lhs.subs(Y, K))
    identity_y = sp.expand(trace_y + (X**2 + Z**2) - 4 * (K**2 - 1))
    assert identity_y == 0
    print("trace y = k: x**2 + z**2 = 4(k**2 - 1)")

    # Planes x = k: y**2/(1 + k**2/4) - z**2/(4 + k**2) = 1.
    trace_x = sp.expand(lhs.subs(X, K))
    normalized_x = Y**2 / (1 + K**2 / 4) - Z**2 / (4 + K**2) - 1
    assert sp.simplify(trace_x - (4 + K**2) * normalized_x) == 0
    print("trace x = k: y**2/(1 + k**2/4) - z**2/(4 + k**2) = 1")

    # Planes z = k: y**2/(1 + k**2/4) - x**2/(4 + k**2) = 1.
    trace_z = sp.expand(lhs.subs(Z, K))
    normalized_z = Y**2 / (1 + K**2 / 4) - X**2 / (4 + K**2) - 1
    assert sp.simplify(trace_z - (4 + K**2) * normalized_z) == 0
    print("trace z = k: y**2/(1 + k**2/4) - x**2/(4 + k**2) = 1")


def check_plane_y():
    """Check circular traces in planes y = k, including the empty and point cases."""
    theta = np.linspace(0.0, 2.0 * np.pi, 721)
    for k in (1.5, -1.5, 2.0, 3.0):
        radius = 2.0 * np.sqrt(k**2 - 1.0)
        x = radius * np.cos(theta)
        z = radius * np.sin(theta)
        y = np.full_like(theta, k)
        residual = -x**2 + 4.0 * y**2 - z**2 - 4.0
        print(f"  y = {k:5.2f}: circle of radius {radius:.6f}, "
              f"max |residual| = {np.max(np.abs(residual)):.2e}")
        assert np.max(np.abs(residual)) < 1e-9

    # |k| = 1 gives the single point (0, k, 0).
    for k in (1.0, -1.0):
        residual = -0.0**2 + 4.0 * k**2 - 0.0**2 - 4.0
        assert abs(residual) < 1e-12
        print(f"  y = {k:5.2f}: single point (0, {k:.0f}, 0)")

    # |k| < 1 gives no real trace because x**2 + z**2 = 4(k**2 - 1) < 0.
    for k in (0.0, 0.5, -0.8):
        assert 4.0 * (k**2 - 1.0) < 0.0
        print(f"  y = {k:5.2f}: right side 4(k**2 - 1) = {4.0 * (k**2 - 1.0):.4f} < 0, no trace")


def check_vertical_traces():
    """Check hyperbolic traces in planes x = k and z = k."""
    for k in (0.0, 1.0, -2.0):
        y_vertex = np.sqrt(1.0 + k**2 / 4.0)
        y_values = np.concatenate([
            np.linspace(y_vertex, 3.0, 400),
            -np.linspace(y_vertex, 3.0, 400),
        ])
        for sign in (1.0, -1.0):
            # Plane x = k: z**2 = 4(y**2 - 1 - k**2/4).
            z_values = sign * 2.0 * np.sqrt(y_values**2 - 1.0 - k**2 / 4.0)
            residual = -k**2 + 4.0 * y_values**2 - z_values**2 - 4.0
            assert np.max(np.abs(residual)) < 1e-8
            # Plane z = k: x**2 = 4(y**2 - 1 - k**2/4).
            x_values = sign * 2.0 * np.sqrt(y_values**2 - 1.0 - k**2 / 4.0)
            residual = -x_values**2 + 4.0 * y_values**2 - k**2 - 4.0
            assert np.max(np.abs(residual)) < 1e-8
        print(f"  k = {k:5.2f}: hyperbolas with vertices at distance {y_vertex:.6f} "
              f"from the origin along the y-axis")

    # The central hyperbola x = 0 has asymptotes z = +/- 2y.
    y_large = 1.0e4
    z_large = 2.0 * np.sqrt(y_large**2 - 1.0)
    print(f"  x = 0 asymptote ratio z/y at y = 1e4: {z_large / y_large:.10f}")
    # The finite offset is 1/y**2 = 1e-8 at y = 1e4, so the tolerance is 1e-6.
    assert abs(z_large / y_large - 2.0) < 1e-6

    # The central hyperbola z = 0 has asymptotes x = +/- 2y.
    x_large = 2.0 * np.sqrt(y_large**2 - 1.0)
    print(f"  z = 0 asymptote ratio x/y at y = 1e4: {x_large / y_large:.10f}")
    assert abs(x_large / y_large - 2.0) < 1e-6


def main():
    """Run the symbolic and numerical checks for all traces."""
    check_symbolic_traces()
    print("Numerical checks for planes y = k:")
    check_plane_y()
    print("Numerical checks for planes x = k and z = k:")
    check_vertical_traces()
    print("part1_step2: all trace families verified")


if __name__ == "__main__":
    main()
