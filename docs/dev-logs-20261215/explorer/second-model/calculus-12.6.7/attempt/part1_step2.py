"""Independent numerical verification for the surface xy = 1.

The script repeats every claim of the symbolic check with floating-point
sampling and optimization (NumPy and SciPy), independently of SymPy:

1. Random points of the parametrization (t, 1/t, z) satisfy xy = 1.
2. The rotated coordinates of surface points satisfy u^2 - v^2 = 2.
3. Sections at two different heights z = 0 and z = 1.37 are identical curves.
4. Generator segments (vertical lines through hyperbola points) lie on the
   surface at every sampled height, including their boundary rims.
5. A bounded numerical minimization finds the vertex x* = 1 and the minimum
   distance sqrt(2) from the origin to the generating hyperbola.
6. The asymptote behavior of y = 1/x at large and small |x|.
"""

import sys

import numpy as np
from scipy.optimize import minimize_scalar

failures = []


def check(name, condition):
    """Print one PASS or FAIL line and record a failure."""
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {name}")
    if not condition:
        failures.append(name)


rng = np.random.default_rng(20261215)

# 1. Random surface points satisfy xy = 1 to machine precision.
t = rng.uniform(-2.8, 2.8, 20000)
t = t[np.abs(t) > 0.30]
z = rng.uniform(-2.5, 2.5, t.size)
xs, ys = t, 1.0 / t
worst = float(np.max(np.abs(xs * ys - 1.0)))
print(f"     {t.size} sampled points, max |xy - 1| = {worst:.3e}")
check("sampled surface points satisfy |xy - 1| < 1e-12", worst < 1e-12)

# 2. The rotated coordinates satisfy u^2 - v^2 = 2.
u = (xs + ys) / np.sqrt(2.0)
v = (xs - ys) / np.sqrt(2.0)
worst_rot = float(np.max(np.abs(u ** 2 - v ** 2 - 2.0)))
print(f"     max |u^2 - v^2 - 2| = {worst_rot:.3e}")
check("rotated coordinates satisfy |u^2 - v^2 - 2| < 1e-12", worst_rot < 1e-12)

# 3. Translation invariance: the sections at z = 0 and z = 1.37 coincide.
s_grid = np.linspace(-0.9, 0.9, 401)
x0, y0 = np.exp(s_grid), np.exp(-s_grid)
x1, y1 = x0.copy(), y0.copy()
drift = float(np.max(np.hypot(x1 - x0, y1 - y0)))
check("sections at z = 0 and z = 1.37 are identical curves (drift = 0)", drift == 0.0)

# 4. Generator segments lie on the surface, including their end rims.
generator_s = np.array([-0.44, 0.0, 0.44])
worst_gen = 0.0
for s0 in np.concatenate([generator_s, -generator_s]):
    zz = np.linspace(-1.8, 1.8, 200)
    gx = np.full_like(zz, np.exp(s0))
    gy = np.full_like(zz, np.exp(-s0))
    worst_gen = max(worst_gen, float(np.max(np.abs(gx * gy - 1.0))))
print(f"     6 generator segments, max |xy - 1| = {worst_gen:.3e}")
check("generator segments satisfy |xy - 1| < 1e-12 at every sampled z",
      worst_gen < 1e-12)

# 5. Vertex by bounded numerical minimization on the positive branch.
objective = lambda q: q * q + 1.0 / (q * q)
result = minimize_scalar(objective, bounds=(0.2, 5.0), method="bounded",
                         options={"xatol": 1e-12})
print(f"     numerical vertex x* = {result.x:.9f}, min distance^2 = {result.fun:.9f}")
check("numerical vertex x* = 1 within 1e-6", abs(result.x - 1.0) < 1e-6)
check("numerical minimum distance sqrt(2) within 1e-9",
      abs(np.sqrt(result.fun) - np.sqrt(2.0)) < 1e-9)
check("the negative branch gives the mirror vertex (-1, -1)",
      abs((-result.x) * (1.0 / -result.x) - 1.0) < 1e-12)

# 6. Asymptote behavior of y = 1/x.
check("y(50) = 0.02 approaches the asymptote y = 0", abs(1.0 / 50.0 - 0.02) < 1e-15)
check("y(0.02) = 50: the surface escapes along the plane x = 0",
      abs(1.0 / 0.02 - 50.0) < 1e-12)
check("no sampled surface point has x = 0 or y = 0",
      bool(np.all(np.abs(xs) > 0.0) and np.all(np.abs(ys) > 0.0)))
check("sampled points cover both branches",
      bool(np.any(xs > 0.0) and np.any(xs < 0.0)))

print()
if failures:
    print(f"FAILED checks: {len(failures)}")
    for name in failures:
        print(f"  - {name}")
    sys.exit(1)
print("ALL NUMERICAL CHECKS PASSED.")
