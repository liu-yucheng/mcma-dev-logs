"""Numerical verification of the mass integral for Stewart 15.7 #47.

The mass is set up as

    m = int_{-1}^{1} int_{x^2}^{1} int_{0}^{1-y} sqrt(x^2 + y^2) dz dy dx.

This script confirms the setup by computing m with three independent
methods and checking that they agree:

1. scipy tplquad over the full domain,
2. scipy tplquad over the half domain x in [0, 1] with factor 2
   (the integrand is even in x),
3. SymPy exact evaluation of the inner y integral followed by a 1D
   scipy quad over x.

It also checks that the integrand is nonnegative on E and prints the
numeric value of m for the record (the exercise only asks for the setup).
"""

import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import tplquad, quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def density(z, y, x):
    return np.sqrt(x * x + y * y)


def main():
    # 1. full-domain triple integral
    m_full, err_full = tplquad(density,
                               -1.0, 1.0,
                               lambda x: x * x, lambda x: 1.0,
                               lambda x, y: 0.0, lambda x, y: 1.0 - y)
    print(f"[1] tplquad full domain    : m = {m_full:.12f}  (est err {err_full:.2e})")

    # 2. symmetry split: integrand even in x, domain symmetric
    m_half, err_half = tplquad(density,
                               0.0, 1.0,
                               lambda x: x * x, lambda x: 1.0,
                               lambda x, y: 0.0, lambda x, y: 1.0 - y)
    m_split = 2.0 * m_half
    print(f"[2] 2 x tplquad half domain: m = {m_split:.12f}  (est err {err_half:.2e})")

    # 3. SymPy exact inner integral over y (x taken positive; the integrand
    #    and the bounds are even in x), then 1D quad over the half domain
    u = sp.symbols("u", positive=True)
    y = sp.symbols("y", real=True)
    inner = sp.integrate(sp.sqrt(u**2 + y**2) * (1 - y), (y, u**2, 1))
    inner = sp.simplify(inner)
    print(f"[3] sympy inner y-integral : {sp.sstr(inner)[:72]} ...")
    inner_num = sp.lambdify(u, inner, "numpy")

    def outer(uv):
        if uv < 1e-12:
            return 1.0 / 6.0  # limit: int_0^1 y(1-y) dy = 1/6
        return float(inner_num(uv))

    m_half_exact, err_q = quad(outer, 0.0, 1.0, limit=200)
    m_exact_inner = 2.0 * m_half_exact
    print(f"[3] sympy inner + quad x   : m = {m_exact_inner:.12f}  (est err {err_q:.2e})")

    # agreement of the three independent values
    d12 = abs(m_full - m_split) / m_full
    d13 = abs(m_full - m_exact_inner) / m_full
    print(f"    |1-2|/m = {d12:.3e}   |1-3|/m = {d13:.3e}")
    assert d12 < 1e-9 and d13 < 1e-9, "independent mass values disagree"

    # integrand nonnegative on a dense sample of E
    rng = np.random.default_rng(4747)
    xs = rng.uniform(-1.0, 1.0, 200000)
    lo = xs * xs
    ys = rng.uniform(0.0, 1.0, 200000)
    ys = lo + (1.0 - lo) * rng.random(200000)
    zs = (1.0 - ys) * rng.random(200000)
    vals = np.sqrt(xs**2 + ys**2)
    assert np.all(vals >= 0.0)
    inside = (ys >= lo - 1e-12) & (ys <= 1.0 + 1e-12) & (zs >= -1e-12) & \
             (zs <= 1.0 - ys + 1e-12)
    print(f"    sampled 200000 points: inside fraction {inside.mean():.4f}, "
          f"min sqrt(x^2+y^2) on E = {vals[inside].min():.4f}")

    print("PASS part1_step2: three independent mass evaluations agree")


if __name__ == "__main__":
    main()
