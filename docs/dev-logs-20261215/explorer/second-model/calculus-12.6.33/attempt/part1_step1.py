"""Verify the reduction of the quadric equation to standard form.

The script runs two independent checks of the reduction

    4x^2 + y^2 + 4z^2 - 4y - 24z + 36 = 0
    <=> 4x^2 + (y - 2)^2 + 4(z - 3)^2 = 4
    <=> x^2 + (y - 2)^2 / 4 + (z - 3)^2 = 1.

Check 1 (symbolic, SymPy): expand the completed-square expressions and compare
them with the original left side.

Check 2 (numerical, NumPy): sample many points on the parametrized surface and
evaluate the original left side at every sampled point.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)

ORIGINAL_LHS = 4 * X**2 + Y**2 + 4 * Z**2 - 4 * Y - 24 * Z + 36
COMPLETED = 4 * X**2 + (Y - 2) ** 2 + 4 * (Z - 3) ** 2 - 4
STANDARD = X**2 + (Y - 2) ** 2 / 4 + (Z - 3) ** 2 - 1


def symbolic_reduction_check():
    """Confirm with SymPy that both reduced forms equal the original equation."""
    gap_completed = sp.expand(ORIGINAL_LHS - COMPLETED)
    gap_standard = sp.expand(ORIGINAL_LHS - 4 * STANDARD)
    print("expand(original - completed)    =", gap_completed)
    print("expand(original - 4 * standard) =", gap_standard)
    assert gap_completed == 0, "completed-square form disagrees with the original"
    assert gap_standard == 0, "standard form disagrees with the original"
    print("PASS: 4x^2+(y-2)^2+4(z-3)^2-4 and 4*(standard form) both expand to the original left side.")


def surface_samples(count=200_000, seed=12345):
    """Sample points on the ellipsoid with NumPy.

    The parametrization is x = sin(phi) cos(theta), y = 2 sin(phi) sin(theta) + 2,
    z = cos(phi) + 3, with center (0, 2, 3) and semiaxes 1, 2, 1.
    """
    rng = np.random.default_rng(seed)
    phi = np.arccos(rng.uniform(-1.0, 1.0, count))
    theta = rng.uniform(0.0, 2.0 * np.pi, count)
    xs = np.sin(phi) * np.cos(theta)
    ys = 2.0 * np.sin(phi) * np.sin(theta) + 2.0
    zs = np.cos(phi) + 3.0
    return xs, ys, zs


def numerical_surface_check():
    """Evaluate the original equation on sampled surface points."""
    xs, ys, zs = surface_samples()
    residual = 4.0 * xs**2 + ys**2 + 4.0 * zs**2 - 4.0 * ys - 24.0 * zs + 36.0
    worst = float(np.max(np.abs(residual)))
    print("max |original LHS| over %d sampled surface points = %.3e" % (xs.size, worst))
    assert worst < 1e-8, "sampled surface points violate the original equation"
    # Non-vacuousness: a radially stretched copy (factor 1.01) must miss the surface.
    sx = 1.01 * xs
    sy = 1.01 * (ys - 2.0) + 2.0
    sz = 1.01 * (zs - 3.0) + 3.0
    stretched = 4.0 * sx**2 + sy**2 + 4.0 * sz**2 - 4.0 * sy - 24.0 * sz + 36.0
    median_out = float(np.median(np.abs(stretched)))
    print("median |original LHS| on the stretched copy      = %.4f" % median_out)
    assert median_out > 0.01, "the numerical check is vacuous"
    print("PASS: every sampled surface point satisfies the original equation.")


if __name__ == "__main__":
    symbolic_reduction_check()
    numerical_surface_check()
