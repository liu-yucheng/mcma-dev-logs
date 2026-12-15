"""Verify the completed-square reduction of the exercise equation.

The original equation ``x^2 - y^2 + z^2 - 2x + 2y + 4z + 2 = 0`` must be
identically equal to ``(x - 1)^2 - (y - 1)^2 + (z + 2)^2 - 2 = 0``.
The script checks the identity with SymPy and, independently, with a
numerical evaluation at random points.
"""

import numpy as np
import sympy as sp


def symbolic_identity() -> sp.Expr:
    """Return the symbolic difference between the original and reduced forms."""
    x, y, z = sp.symbols("x y z", real=True)
    original = x**2 - y**2 + z**2 - 2 * x + 2 * y + 4 * z + 2
    reduced = (x - 1) ** 2 - (y - 1) ** 2 + (z + 2) ** 2 - 2
    return sp.simplify(sp.expand(original - reduced))


def standard_form_identity() -> sp.Expr:
    """Return the symbolic difference between the original and the standard form."""
    x, y, z = sp.symbols("x y z", real=True)
    original = x**2 - y**2 + z**2 - 2 * x + 2 * y + 4 * z + 2
    standard = 2 * ((x - 1) ** 2 / 2 - (y - 1) ** 2 / 2 + (z + 2) ** 2 / 2 - 1)
    return sp.simplify(sp.expand(original - standard))


def numeric_gap(sample_count: int = 500, seed: int = 20261215) -> float:
    """Return the largest absolute gap between both forms at random points."""
    x, y, z = sp.symbols("x y z", real=True)
    original = x**2 - y**2 + z**2 - 2 * x + 2 * y + 4 * z + 2
    reduced = (x - 1) ** 2 - (y - 1) ** 2 + (z + 2) ** 2 - 2
    f_original = sp.lambdify((x, y, z), original, "numpy")
    f_reduced = sp.lambdify((x, y, z), reduced, "numpy")
    rng = np.random.default_rng(seed)
    points = rng.uniform(-5.0, 5.0, size=(sample_count, 3))
    gaps = [abs(float(f_original(*p)) - float(f_reduced(*p))) for p in points]
    return max(gaps)


def main() -> None:
    """Run both checks and report the reduction result."""
    gap_reduced = symbolic_identity()
    gap_standard = standard_form_identity()
    gap_numeric = numeric_gap()
    print(f"symbolic gap, shifted form   : {gap_reduced}")
    print(f"symbolic gap, standard form  : {gap_standard}")
    print(f"max numeric gap (n=500)      : {gap_numeric:.3e}")
    assert gap_reduced == 0
    assert gap_standard == 0
    assert gap_numeric < 1e-9
    print("PASS: (x-1)^2 - (y-1)^2 + (z+2)^2 = 2 is equivalent to the original.")


if __name__ == "__main__":
    main()
