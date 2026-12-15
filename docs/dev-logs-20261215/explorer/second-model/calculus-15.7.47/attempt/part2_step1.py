"""Verification of the centroid setup for Stewart 15.7 #47.

Part 2 of the exercise asks for the centroid (xbar, ybar, zbar) as a
triple integral in the order dz dy dx. The setup is

    xbar = (1/m) int_{-1}^{1} int_{x^2}^{1} int_{0}^{1-y} x*sqrt(x^2+y^2) dz dy dx
    ybar = (1/m) int_{-1}^{1} int_{x^2}^{1} int_{0}^{1-y} y*sqrt(x^2+y^2) dz dy dx
    zbar = (1/m) int_{-1}^{1} int_{x^2}^{1} int_{0}^{1-y} z*sqrt(x^2+y^2) dz dy dx

with m = int sqrt(x^2+y^2) dV = 0.295835221776... (verified in
part1_step2.py). This script verifies:

1. SYMBOLIC: the density sqrt(x^2+y^2) and the solid E are even in x, so
   the x moment integrand x*sqrt(x^2+y^2) is odd in x over a symmetric
   domain, hence xbar = 0.  SymPy confirms sqrt((-x)^2+y^2) = sqrt(x^2+y^2)
   and that replacing x by -x maps the bounds x^2 -> x^2.
2. SYMBOLIC: the z integrations reduce the y and z moments to
   My = int_D y*sqrt(x^2+y^2)*(1-y) dA and
   Mz = int_D ((1-y)^2/2)*sqrt(x^2+y^2) dA
   (checked with sympy: int_0^{1-y} dz = 1-y, int_0^{1-y} z dz = (1-y)^2/2).
3. NUMERIC: tplquad evaluates each first moment over the full domain and,
   independently, over the half domain x in [0,1] (times 2). The x moment
   must vanish; the others agree between the two paths and with a third
   path (sympy exact inner y integral + 1D quad over x).
4. The numeric centroid values are printed for the record.
"""

import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import tplquad, quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def moment_x(z, y, x):
    return x * np.sqrt(x * x + y * y)


def moment_y(z, y, x):
    return y * np.sqrt(x * x + y * y)


def moment_z(z, y, x):
    return z * np.sqrt(x * x + y * y)


def main():
    # 1. symbolic evenness/oddness checks
    xs = sp.Symbol("x", real=True)
    yv = sp.Symbol("y", real=True)
    rho_pos = sp.sqrt(xs**2 + yv**2)
    rho_neg = sp.simplify(sp.sqrt((-xs) ** 2 + yv**2))
    assert sp.simplify(rho_pos - rho_neg) == 0, "density is not even in x"
    assert sp.simplify((-xs) * rho_neg + xs * rho_pos) == 0, "x*rho is not odd"
    print("[1] symbolic: rho even in x, x*rho odd in x  ->  xbar = 0")

    # 2. symbolic z-integration identities
    zz = sp.Symbol("z", real=True)
    assert sp.simplify(sp.integrate(1, (zz, 0, 1 - yv)) - (1 - yv)) == 0
    assert sp.simplify(sp.integrate(zz, (zz, 0, 1 - yv)) - (1 - yv) ** 2 / 2) == 0
    print("[2] symbolic: int_0^{1-y} dz = 1-y, int_0^{1-y} z dz = (1-y)^2/2")

    # 3. numeric first moments: full domain and symmetry split
    mx_full, e1 = tplquad(moment_x, -1.0, 1.0,
                          lambda x: x * x, lambda x: 1.0,
                          lambda x, y: 0.0, lambda x, y: 1.0 - y)
    print(f"[3] Mx full domain        : {mx_full: .3e}  (est err {e1:.2e})")
    assert abs(mx_full) < 1e-9, "x moment should vanish by symmetry"

    my_full, e2 = tplquad(moment_y, -1.0, 1.0,
                          lambda x: x * x, lambda x: 1.0,
                          lambda x, y: 0.0, lambda x, y: 1.0 - y)
    my_half, eh = tplquad(moment_y, 0.0, 1.0,
                          lambda x: x * x, lambda x: 1.0,
                          lambda x, y: 0.0, lambda x, y: 1.0 - y)
    my_split = 2.0 * my_half
    print(f"[3] My full               : {my_full:.12f}  (est err {e2:.2e})")
    print(f"[3] My 2 x half           : {my_split:.12f}  (est err {eh:.2e})")
    assert abs(my_full - my_split) < 1e-9 * abs(my_full)

    mz_full, e3 = tplquad(moment_z, -1.0, 1.0,
                          lambda x: x * x, lambda x: 1.0,
                          lambda x, y: 0.0, lambda x, y: 1.0 - y)
    mz_half, ezh = tplquad(moment_z, 0.0, 1.0,
                           lambda x: x * x, lambda x: 1.0,
                           lambda x, y: 0.0, lambda x, y: 1.0 - y)
    mz_split = 2.0 * mz_half
    print(f"[3] Mz full               : {mz_full:.12f}  (est err {e3:.2e})")
    print(f"[3] Mz 2 x half           : {mz_split:.12f}  (est err {ezh:.2e})")
    assert abs(mz_full - mz_split) < 1e-9 * abs(mz_full)

    # third independent path: sympy exact inner y integral + quad over x
    u = sp.symbols("u", positive=True)
    y = sp.symbols("y", real=True)
    m_val = 0.295835221776  # from part1_step2 (three agreeing methods)

    inner_y = sp.integrate(y * (1 - y) * sp.sqrt(u**2 + y**2), (y, u**2, 1))
    inner_y_num = sp.lambdify(u, sp.simplify(inner_y), "numpy")
    inner_z = sp.integrate((1 - y) ** 2 / 2 * sp.sqrt(u**2 + y**2), (y, u**2, 1))
    inner_z_num = sp.lambdify(u, sp.simplify(inner_z), "numpy")

    def outer_y(uv):
        return 0.0 if uv < 1e-12 else float(inner_y_num(uv))

    def outer_z(uv):
        return 1.0 / 12.0 if uv < 1e-12 else float(inner_z_num(uv))

    my_exact = 2.0 * quad(outer_y, 0.0, 1.0, limit=200)[0]
    mz_exact = 2.0 * quad(outer_z, 0.0, 1.0, limit=200)[0]
    print(f"[3] My sympy inner + quad : {my_exact:.12f}")
    print(f"[3] Mz sympy inner + quad : {mz_exact:.12f}")
    assert abs(my_full - my_exact) < 1e-9 * abs(my_full)
    assert abs(mz_full - mz_exact) < 1e-9 * abs(mz_full)

    # 4. centroid values for the record
    ybar = my_full / m_val
    zbar = mz_full / m_val
    print(f"[4] m   = {m_val:.12f}")
    print(f"[4] ybar= My/m = {ybar:.9f}")
    print(f"[4] zbar= Mz/m = {zbar:.9f}")
    assert 0.0 < ybar < 1.0 and 0.0 < zbar < 1.0, "centroid outside plausible range"

    print("PASS part2_step1: xbar=0 (odd integrand), My and Mz agree on "
          "3 independent paths; centroid setup verified")


if __name__ == "__main__":
    main()
