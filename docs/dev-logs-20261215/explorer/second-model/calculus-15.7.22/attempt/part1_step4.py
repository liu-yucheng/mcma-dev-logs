"""Reconfirm the volume with a cylindrical-coordinate integral and a Monte Carlo count.

Cylindrical coordinates with the cylinder axis along y: x = r*cos(theta),
z = r*sin(theta), Jacobian r. The solid becomes
0 <= r <= 2, 0 <= theta <= 2*pi, -1 <= y <= 4 - r*sin(theta), so
V = integral_(theta=0..2pi) integral_(r=0..2) (5 - r*sin(theta)) r dr dtheta.
A Monte Carlo box count over [-2,2] x [-1,6] x [-2,2] (box volume 112)
estimates the same number.
"""

import numpy as np
import sympy as sp


def cylindrical_symbolic() -> sp.Expr:
    """Evaluate the cylindrical integral exactly and assert it equals 20*pi."""
    r, t = sp.symbols("r theta", real=True, nonnegative=True)
    inner = sp.integrate((5 - r * sp.sin(t)) * r, (r, 0, 2))
    total = sp.simplify(sp.integrate(inner, (t, 0, 2 * sp.pi)))
    print(f"cylindrical inner (r): {sp.simplify(inner)}")
    print(f"cylindrical total    : {total}")
    assert sp.simplify(total - 20 * sp.pi) == 0, "cylindrical integral must be 20*pi"
    return total


def cylindrical_numeric() -> float:
    """Integrand ((5 - r*sin(t))*r) integrated by fixed-rule quadrature."""
    theta = np.linspace(0.0, 2.0 * np.pi, 4001)
    r = np.linspace(0.0, 2.0, 2001)
    T, R = np.meshgrid(theta, r, indexing="ij")
    values = (5.0 - R * np.sin(T)) * R
    value = float(np.trapezoid(np.trapezoid(values, r, axis=1), theta, axis=0))
    reference = float(20 * np.pi)
    print(f"cylindrical grid sum = {value:.10f} vs 20*pi = {reference:.10f}")
    assert abs(value - reference) < 1e-6
    return value


def monte_carlo_volume(points: int = 4_000_000, seed: int = 15) -> float:
    """Estimate V by counting uniform samples in the bounding box."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-2.0, 2.0, points)
    y = rng.uniform(-1.0, 6.0, points)
    z = rng.uniform(-2.0, 2.0, points)
    inside = (x * x + z * z <= 4.0) & (y >= -1.0) & (y <= 4.0 - z)
    box_volume = 4.0 * 7.0 * 4.0
    estimate = box_volume * inside.sum() / points
    standard_error = box_volume * np.sqrt(inside.mean() * (1.0 - inside.mean()) / points)
    reference = float(20 * np.pi)
    print(f"Monte Carlo estimate = {estimate:.4f} +/- {standard_error:.4f} "
          f"(sample mean {inside.mean():.6f})")
    assert abs(estimate - reference) < 4.0 * standard_error + 0.05
    return estimate


if __name__ == "__main__":
    cylindrical_symbolic()
    cylindrical_numeric()
    monte_carlo_volume()
    print("part1_step4: all checks passed")
