"""Verify the traces in planes z = k for the surface x^2 = y^2 + 4 z^2.

The exact symbolic check uses SymPy. The independent numerical check samples
both branches of the claimed hyperbola and measures the surface residual.
"""

from __future__ import annotations

import numpy as np
import sympy as sym


def main() -> None:
    """Run the exact and numerical checks for the z-equal-k traces."""
    x, y, z, k, t = sym.symbols("x y z k t", real=True)
    residual = x**2 - y**2 - 4 * z**2

    print("Trace equation in z = k:", sym.Eq(x**2 - y**2, 4 * k**2))

    # For k != 0, divide by 4 k^2 to obtain standard hyperbola form.
    standard = sym.simplify(
        (x**2 - y**2 - 4 * k**2) / (4 * k**2) - (x**2 / (4 * k**2) - y**2 / (4 * k**2) - 1)
    )
    print("Difference from standard hyperbola form:", standard)
    assert standard == 0

    # For k = 0, factor into the two intersecting lines x = +/- y.
    zero_trace = sym.factor((x**2 - y**2 - 4 * k**2).subs(k, 0))
    print("Trace in z = 0:", sym.Eq(zero_trace, 0))
    assert zero_trace == (x - y) * (x + y)

    # The branches have x = +/- sqrt(y^2 + 4 k^2).
    for sign in (1, -1):
        branch = sign * sym.sqrt(t**2 + 4 * k**2)
        exact_residual = sym.simplify(
            residual.subs({x: branch, y: t, z: k})
        )
        print(f"Exact residual on branch with sign {sign}:", exact_residual)
        assert exact_residual == 0

    # Vertices at y = 0 are (+/- 2 |k|, 0, k).
    vertex_residual = sym.simplify(
        residual.subs({x: 2 * sym.Abs(k), y: 0, z: k})
    )
    print("Exact residual at vertex (2|k|, 0, k):", vertex_residual)
    assert vertex_residual == 0

    # Numerical sampling at k = 1, including both branches.
    rng = np.random.default_rng(20261217)
    y_samples = rng.uniform(-1.5, 1.5, size=5000)
    k_value = 1.0
    branch_x = np.sqrt(y_samples**2 + 4.0 * k_value**2)
    reported_error = 0.0
    for sign in (-1.0, 1.0):
        x_samples = sign * branch_x
        residual_samples = x_samples**2 - y_samples**2 - 4.0 * k_value**2
        reported_error = max(reported_error, float(np.max(np.abs(residual_samples))))
    print("Largest numerical residual over sampled hyperbola branches:", reported_error)
    assert reported_error < 1e-12

    # Independent asymptotic check: x/y tends to +/- 1 on each branch.
    far_y = 1.0e6
    far_ratio = np.sqrt(far_y**2 + 4.0 * k_value**2) / far_y
    error_from_one = abs(far_ratio - 1.0)
    print("At |y| = 1e6, |x/y - 1| =", error_from_one)
    assert error_from_one < 1e-8

    print("PASS: z = k gives x^2 - y^2 = 4 k^2, a hyperbola for k != 0.")


if __name__ == "__main__":
    main()
