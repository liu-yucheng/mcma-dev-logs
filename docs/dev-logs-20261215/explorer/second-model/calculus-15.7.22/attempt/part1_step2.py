"""Evaluate the iterated triple integral exactly and numerically.

The volume is V = integral_(x=-2..2) integral_(z=-sqrt(4-x^2)..sqrt(4-x^2))
integral_(y=-1..4-z) dy dz dx. SymPy evaluates it exactly; SciPy adaptive
quadrature evaluates the same bounds numerically. Both must equal 20*pi.
"""

import numpy as np
import sympy as sp
from scipy import integrate


def evaluate_symbolically() -> sp.Expr:
    """Return the exact iterated integral and print each stage."""
    x, y, z = sp.symbols("x y z", real=True)
    inner = sp.integrate(sp.Integer(1), (y, -1, 4 - z))
    middle = sp.integrate(inner, (z, -sp.sqrt(4 - x**2), sp.sqrt(4 - x**2)))
    outer = sp.integrate(middle, (x, -2, 2))
    print(f"inner  (y): {sp.simplify(inner)}")
    print(f"middle (z): {sp.simplify(middle)}")
    print(f"outer  (x): {sp.simplify(outer)}")
    assert sp.simplify(outer - 20 * sp.pi) == 0, "exact value must be 20*pi"
    return outer


def evaluate_numerically() -> float:
    """Integrate the indicator of E with SciPy tplquad over the same bounds."""
    # tplquad integrates func(z, y, x) with x outermost. We integrate y
    # innermost, so tplquad's middle variable plays the role of our z.
    value, error = integrate.tplquad(
        lambda y_inner, z_mid, x_out: 1.0,
        -2.0, 2.0,
        lambda x_out: -np.sqrt(4.0 - x_out**2),
        lambda x_out: np.sqrt(4.0 - x_out**2),
        lambda x_out, z_mid: -1.0,
        lambda x_out, z_mid: 4.0 - z_mid,
    )
    reference = float(20 * np.pi)
    print(f"tplquad volume = {value:.12f} (estimated error {error:.2e})")
    print(f"20*pi          = {reference:.12f}")
    assert abs(value - reference) < 1e-8, "tplquad must reproduce 20*pi"
    return value


if __name__ == "__main__":
    evaluate_symbolically()
    evaluate_numerically()
    print("part1_step2: all checks passed")
