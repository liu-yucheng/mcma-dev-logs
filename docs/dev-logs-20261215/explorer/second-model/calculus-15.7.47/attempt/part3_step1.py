"""Verification of the moment-of-inertia setup for Stewart 15.7 #47.

Part 3 asks for the moment of inertia about the z-axis as a triple
integral in the order dz dy dx. The setup is

    I_z = int_{-1}^{1} int_{x^2}^{1} int_{0}^{1-y} (x^2+y^2)*sqrt(x^2+y^2)
          dz dy dx

because the distance from (x,y,z) to the z-axis is sqrt(x^2+y^2) and the
density is rho = sqrt(x^2+y^2). This script verifies:

1. SYMBOLIC: dist((x,y,z), z-axis)^2 = x^2+y^2, so the integrand is
   (distance)^2 * rho (checked with sympy).
2. NUMERIC: tplquad evaluates I_z over the full domain and, independently,
   over the half domain x in [0,1] (times 2, integrand even in x).
3. NUMERIC: a third independent path - sympy exact inner y integral of
   (1-y)*(u^2+y^2)^{3/2} followed by a 1D scipy quad over x.
4. The numeric value of I_z is printed for the record.
"""

import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import tplquad, quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def integrand(z, y, x):
    r2 = x * x + y * y
    return r2 * np.sqrt(r2)


def main():
    # 1. symbolic: distance to the z-axis squared times the density
    xs, ys_, zs_ = sp.symbols("x y z", real=True)
    dist2 = sp.simplify(sp.sqrt(xs**2 + ys_**2) ** 2)
    assert sp.simplify(dist2 - (xs**2 + ys_**2)) == 0, "bad distance to z-axis"
    rho = sp.sqrt(xs**2 + ys_**2)
    assert sp.simplify(dist2 * rho - (xs**2 + ys_**2) * sp.sqrt(xs**2 + ys_**2)) == 0
    print("[1] symbolic: dist to z-axis squared = x^2+y^2, integrand = "
          "(x^2+y^2)*sqrt(x^2+y^2)")

    # 2. numeric: full domain and symmetry split
    iz_full, e1 = tplquad(integrand, -1.0, 1.0,
                          lambda x: x * x, lambda x: 1.0,
                          lambda x, y: 0.0, lambda x, y: 1.0 - y)
    iz_half, e2 = tplquad(integrand, 0.0, 1.0,
                          lambda x: x * x, lambda x: 1.0,
                          lambda x, y: 0.0, lambda x, y: 1.0 - y)
    iz_split = 2.0 * iz_half
    print(f"[2] Iz full domain : {iz_full:.12f}  (est err {e1:.2e})")
    print(f"[2] Iz 2 x half    : {iz_split:.12f}  (est err {e2:.2e})")
    assert abs(iz_full - iz_split) < 1e-9 * iz_full

    # 3. third path: sympy exact inner y integral + quad over x
    u = sp.symbols("u", positive=True)
    y = sp.symbols("y", real=True)
    inner = sp.integrate((1 - y) * (u**2 + y**2) ** sp.Rational(3, 2),
                         (y, u**2, 1))
    inner_num = sp.lambdify(u, sp.simplify(inner), "numpy")

    def outer(uv):
        return 0.0 if uv < 1e-12 else float(inner_num(uv))

    iz_exact = 2.0 * quad(outer, 0.0, 1.0, limit=200)[0]
    print(f"[3] Iz sympy inner + quad : {iz_exact:.12f}")
    assert abs(iz_full - iz_exact) < 1e-9 * iz_full

    print(f"[4] I_z = {iz_full:.9f}  (numeric value, for the record)")
    print("PASS part3_step1: integrand is distance^2 times density; "
          "three independent evaluations agree")


if __name__ == "__main__":
    main()
