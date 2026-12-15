"""Verify the traces in planes x = k for the surface x^2 = y^2 + 4 z^2.

The exact symbolic check uses SymPy. The independent numerical check samples
points on the claimed ellipse and measures the residual of the surface equation.
"""

from __future__ import annotations

import numpy as np
import sympy as sym


def main() -> None:
    """Run the exact and numerical checks for the x-equal-k traces."""
    x, y, z, k, theta = sym.symbols("x y z k theta", real=True)
    residual = x**2 - y**2 - 4 * z**2

    trace_equation = sym.expand(residual.subs(x, k))
    rearranged = sym.expand(-trace_equation)
    print("Trace in x = k:", sym.Eq(rearranged, 0))

    # For k != 0, divide the trace equation by k^2 to obtain standard form.
    standard_difference = sym.simplify(
        rearranged / k**2 - (y**2 / k**2 + z**2 / (k**2 / 4) - 1)
    )
    print("Difference from standard ellipse form:", standard_difference)
    assert standard_difference == 0

    # Parametrization of the ellipse in the plane x = k.
    ellipse_residual = sym.simplify(
        residual.subs({x: k, y: k * sym.cos(theta), z: k * sym.sin(theta) / 2})
    )
    print("Exact residual on (k, k cos(theta), (k/2) sin(theta)):", ellipse_residual)
    assert ellipse_residual == 0

    # At k = 0, a sum of squares equals zero, so y = z = 0.
    zero_trace = sym.factor(rearranged.subs(k, 0))
    print("Trace in x = 0:", sym.Eq(zero_trace, 0))
    assert zero_trace == y**2 + 4 * z**2

    # Numerical sampling for several nonzero k values.
    rng = np.random.default_rng(20261215)
    theta_samples = rng.uniform(0.0, 2.0 * np.pi, size=4000)
    worst_residual = 0.0
    for k_value in (-3.7, -1.0, 0.25, 2.0, 4.5):
        y_samples = k_value * np.cos(theta_samples)
        z_samples = 0.5 * k_value * np.sin(theta_samples)
        x_samples = np.full_like(theta_samples, k_value)
        residual_samples = x_samples**2 - y_samples**2 - 4.0 * z_samples**2
        worst_residual = max(worst_residual, float(np.max(np.abs(residual_samples))))
    print("Largest numerical residual over sampled ellipses:", worst_residual)
    assert worst_residual < 1e-12

    print("PASS: x = k gives y^2 + 4 z^2 = k^2, an ellipse for k != 0.")


if __name__ == "__main__":
    main()
