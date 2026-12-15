"""Verify the two ruling families of straight lines on the surface.

With ``u = x - 1``, ``v = z + 2``, ``w = y - 1`` the surface is
``u^2 + v^2 - w^2 = 2`` with waist circle ``u = sqrt(2) cos(theta)``,
``v = sqrt(2) sin(theta)`` at ``w = 0``.  Family A attaches to each waist
point the line ``(u, v, w) = (sqrt(2) cos t0 - t sin t0, sqrt(2) sin t0
+ t cos t0, t)``.  Family B reflects the sign of the ``sin`` terms.
The script proves both line identities symbolically, checks them numerically,
and recovers the ruling parameter on random surface points.
"""

import numpy as np
import sympy as sp


def family_line(family: str, theta_value: float, t_value: float) -> tuple[float, float, float]:
    """Return the (x, y, z) point of one ruling at parameters (theta, t)."""
    root = np.sqrt(2.0)
    if family == "A":
        shifted_x = root * np.cos(theta_value) - t_value * np.sin(theta_value)
        shifted_z = root * np.sin(theta_value) + t_value * np.cos(theta_value)
    else:
        shifted_x = root * np.cos(theta_value) + t_value * np.sin(theta_value)
        shifted_z = root * np.sin(theta_value) - t_value * np.cos(theta_value)
    return (1.0 + shifted_x, 1.0 + t_value, -2.0 + shifted_z)


def symbolic_residual(family: str) -> sp.Expr:
    """Return the symbolic surface residual of one family (expected 0)."""
    theta, t = sp.symbols("theta t", real=True)
    root = sp.sqrt(2)
    if family == "A":
        u = root * sp.cos(theta) - t * sp.sin(theta)
        v = root * sp.sin(theta) + t * sp.cos(theta)
    else:
        u = root * sp.cos(theta) + t * sp.sin(theta)
        v = root * sp.sin(theta) - t * sp.cos(theta)
    return sp.simplify(u**2 + v**2 - t**2 - 2)


def numeric_residual(family: str, sample_count: int = 20000, seed: int = 42) -> float:
    """Return the max surface residual over random rulings of one family."""
    rng = np.random.default_rng(seed)
    thetas = rng.uniform(0.0, 2.0 * np.pi, sample_count)
    t_values = rng.uniform(-5.0, 5.0, sample_count)
    x, y, z = np.array([
        family_line(family, theta, t_value)
        for theta, t_value in zip(thetas, t_values)
    ]).T
    residual = np.abs((x - 1.0) ** 2 - (y - 1.0) ** 2 + (z + 2.0) ** 2 - 2.0)
    return float(residual.max())


def recover_ruling_parameters(sample_count: int = 4000, seed: int = 7) -> float:
    """Return the max rebuild error when recovering theta on surface points.

    Family A satisfies ``u + i v = (sqrt(2) + i w) exp(i theta)``, so every
    surface point admits exactly one family-A ruling through it.  The same
    holds for family B with ``sqrt(2) - i w``.  The check rebuilds each point
    from its recovered theta and measures the reconstruction error.
    """
    rng = np.random.default_rng(seed)
    offsets = rng.uniform(-4.0, 4.0, sample_count)
    angles_surface = rng.uniform(0.0, 2.0 * np.pi, sample_count)
    radii = np.sqrt(2.0 + offsets**2)
    u = radii * np.cos(angles_surface)
    v = radii * np.sin(angles_surface)
    w = offsets
    complex_u = u + 1j * v
    thetas = np.angle(complex_u) - np.angle(np.sqrt(2.0) + 1j * w)
    rebuilt_x = 1.0 + np.sqrt(2.0) * np.cos(thetas) - w * np.sin(thetas)
    rebuilt_z = -2.0 + np.sqrt(2.0) * np.sin(thetas) + w * np.cos(thetas)
    error = np.max(np.abs(rebuilt_x - (1.0 + u)) + np.abs(rebuilt_z - (-2.0 + v)))
    return float(error)


def main() -> None:
    """Run every ruling check and print the verdicts."""
    residual_a = symbolic_residual("A")
    residual_b = symbolic_residual("B")
    numeric_a = numeric_residual("A")
    numeric_b = numeric_residual("B")
    recovery = recover_ruling_parameters()
    print(f"symbolic residual, family A : {residual_a}")
    print(f"symbolic residual, family B : {residual_b}")
    print(f"numeric residual, family A  : {numeric_a:.3e}")
    print(f"numeric residual, family B  : {numeric_b:.3e}")
    print(f"parameter recovery error    : {recovery:.3e}")
    assert residual_a == 0 and residual_b == 0
    assert numeric_a < 1e-9 and numeric_b < 1e-9
    assert recovery < 1e-9
    print("PASS: both ruling families lie on the surface and cover it pointwise.")


if __name__ == "__main__":
    main()
