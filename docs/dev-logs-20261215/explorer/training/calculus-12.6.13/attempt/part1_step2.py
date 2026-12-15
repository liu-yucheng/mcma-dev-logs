"""Verify the traces in planes y = k for the surface x^2 = y^2 + 4 z^2.

The exact symbolic check uses SymPy. The independent numerical check samples
both branches of the claimed hyperbola and measures the surface residual.
"""

from __future__ import annotations

import numpy as np
import sympy as sym


def main() -> None:
    """Run the exact and numerical checks for the y-equal-k traces."""
    x, y, z, k, t = sym.symbols("x y z k t", real=True)
    residual = x**2 - y**2 - 4 * z**2

    trace_equation = sym.expand(-residual.subs(y, k))
    print("Trace equation in y = k:", sym.Eq(trace_equation, 0))

    # For k != 0, divide by k^2 to obtain standard hyperbola form.
    standard = sym.simplify(
        (x**2 - 4 * z**2 - k**2) / k**2 - (x**2 / k**2 - z**2 / (k**2 / 4) - 1)
    )
    print("Difference from standard hyperbola form:", standard)
    assert standard == 0

    # For k = 0, factor into the two intersecting lines x = +/- 2 z.
    zero_trace = sym.factor((x**2 - 4 * z**2 - k**2).subs(k, 0))
    print("Trace in y = 0:", sym.Eq(zero_trace, 0))
    assert zero_trace == (x - 2 * z) * (x + 2 * z)

    # The branches have x = +/- sqrt(k^2 + 4 z^2).
    for sign in (1, -1):
        branch = sign * sym.sqrt(k**2 + 4 * t**2)
        exact_residual = sym.simplify(
            residual.subs({y: k, z: t, x: branch})
        )
        print(f"Exact residual on branch with sign {sign}:", exact_residual)
        assert exact_residual == 0

    # Vertices at z = 0 are (+/- |k|, k, 0).
    vertex_residual = sym.simplify(
        residual.subs({x: sym.Abs(k), y: k, z: 0})
    )
    print("Exact residual at vertex (|k|, k, 0):", vertex_residual)
    assert vertex_residual == 0

    # Numerical sampling at k = 2, including both branches.
    rng = np.random.default_rng(20261216)
    z_samples = rng.uniform(-1.2, 1.2, size=5000)
    k_value = 2.0
    branch_x = np.sqrt(k_value**2 + 4.0 * z_samples**2)
    reported_error = 0.0
    for sign in (-1.0, 1.0):
        x_samples = sign * branch_x
        residual_samples = x_samples**2 - k_value**2 - 4.0 * z_samples**2
        reported_error = max(reported_error, float(np.max(np.abs(residual_samples))))
    print("Largest numerical residual over sampled hyperbola branches:", reported_error)
    assert reported_error < 1e-12

    # Independent asymptotic check: x/z tends to +/- 2 on each branch.
    far_z = 1.0e6
    far_ratio = np.sqrt(k_value**2 + 4.0 * far_z**2) / far_z
    error_from_two = abs(far_ratio - 2.0)
    print("At |z| = 1e6, |x/z - 2| =", error_from_two)
    assert error_from_two < 1e-8

    print("PASS: y = k gives x^2 - 4 z^2 = k^2, a hyperbola for k != 0.")


if __name__ == "__main__":
    main()
