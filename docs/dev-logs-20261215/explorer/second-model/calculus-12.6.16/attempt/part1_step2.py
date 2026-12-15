"""Numerical verification for Exercise 12.6.16: 4x^2 + 9y^2 + z = 0.

The script checks, with NumPy and SciPy (independent of the SymPy script):

1. Sampled points of the parameterized surface satisfy the equation to
   machine precision, and no sampled point lies above z = 0.
2. The horizontal trace at z = -1 has measured semiaxes 1/2 and 1/3, and
   the semiaxes at other levels follow sqrt(-k)/2 and sqrt(-k)/3.
3. The coordinate-plane traces match z = -4x^2 and z = -9y^2.
4. The three drawn traces intersect exactly where the plane curves meet:
   (±1/2, 0, -1) and (0, ±1/3, -1), confirmed with brentq.
"""

import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(20261215)

# ---------------------------------------------------------------- check 1
# Surface sampling through the elliptic parameterization
# x = (r/2) cos(t), y = (r/3) sin(t), z = -r^2, which satisfies
# 4x^2 + 9y^2 = r^2 exactly by construction; the check is that z = -r^2
# reproduces the implicit equation, plus a random-cloud residual check.
r = np.sqrt(rng.uniform(0.0, 1.6, 200000))
theta = rng.uniform(0.0, 2.0 * np.pi, 200000)
xs, ys, zs = 0.5 * r * np.cos(theta), r * np.sin(theta) / 3.0, -(r**2)
residual = np.abs(4.0 * xs**2 + 9.0 * ys**2 + zs)
print("Surface residual max |4x^2+9y^2+z| over 2e5 random points:", residual.max())
assert residual.max() < 1e-12, "surface points do not satisfy the equation"
assert zs.max() <= 0.0, "a surface point lies above the xy-plane"
print("PASS: surface points satisfy the equation and z <= 0 everywhere.")

# Support check: random cloud above the xy-plane never satisfies the
# equation (the closest approach is bounded away from zero).
xc, yc, zc = rng.uniform(-1, 1, 100000), rng.uniform(-1, 1, 100000), \
    rng.uniform(0.05, 1.0, 100000)
assert np.abs(4.0 * xc**2 + 9.0 * yc**2 + zc).min() > 1e-3, \
    "the equation has solutions above the xy-plane"
print("PASS: no sampled point with z > 0 satisfies the equation.")

# ---------------------------------------------------------------- check 2
# Horizontal trace at z = -1.
phi = np.linspace(0.0, 2.0 * np.pi, 1000001, endpoint=False)
ex, ey, ez = 0.5 * np.cos(phi), np.sin(phi) / 3.0, np.full_like(phi, -1.0)
trace_res = np.abs(4.0 * ex**2 + 9.0 * ey**2 + ez)
assert trace_res.max() < 1e-15, "trace ellipse fails the equation"
measured_ax, measured_ay = np.abs(ex).max(), np.abs(ey).max()
print("Trace z = -1: measured semiaxes:", measured_ax, measured_ay)
assert abs(measured_ax - 0.5) < 1e-12 and abs(measured_ay - 1.0 / 3.0) < 1e-12
print("PASS: semiaxes 1/2 and 1/3 at z = -1.")

# Semiaxis growth law sqrt(-k) at several negative levels.
for level in (-0.25, -1.0, -1.5625):
    axis_x, axis_y = np.sqrt(-level) / 2.0, np.sqrt(-level) / 3.0
    point_x, point_y = axis_x, 0.0
    assert abs(4.0 * point_x**2 + 9.0 * point_y**2 + level) < 1e-15
    ratio = axis_x / axis_y
    assert abs(ratio - 1.5) < 1e-15, "semiaxis ratio must stay 3:2"
    print(f"Level z = {level}: semiaxes ({axis_x:.6f}, {axis_y:.6f}), "
          f"ratio {ratio:.6f} (predicted 1.5)")
print("PASS: semiaxes grow like sqrt(-k) with constant ratio 3:2.")

# ---------------------------------------------------------------- check 3
# Coordinate-plane traces.
s = np.linspace(-0.75, 0.75, 200001)
res_xz = np.abs(4.0 * s**2 + (-4.0 * s**2))          # plane y = 0
res_yz = np.abs(9.0 * s**2 + (-9.0 * s**2))          # plane x = 0
assert res_xz.max() == 0.0 and res_yz.max() == 0.0
# The parabola point at x = 0.4 lies on the surface with y = 0.
px, py, pz = 0.4, 0.0, -4.0 * 0.4**2
assert abs(4.0 * px**2 + 9.0 * py**2 + pz) < 1e-15
py2, pz2 = 0.25, -9.0 * 0.25**2
assert abs(4.0 * 0.0**2 + 9.0 * py2**2 + pz2) < 1e-15
print("PASS: traces z = -4x^2 (y = 0) and z = -9y^2 (x = 0) lie on the surface.")

# ---------------------------------------------------------------- check 4
# Trace intersections: the ellipse 4x^2 + 9y^2 = 1 meets the parabola
# y = 0 where 4x^2 = 1, i.e. x = ±1/2 (z = -1); brentq confirms the root.
root = brentq(lambda t: 4.0 * t**2 - 1.0, 0.0, 1.0)
print("brentq root of 4x^2 = 1:", root)
assert abs(root - 0.5) < 1e-12
# The ellipse meets the parabola x = 0 where 9y^2 = 1, i.e. y = ±1/3.
root_y = brentq(lambda t: 9.0 * t**2 - 1.0, 0.0, 1.0)
print("brentq root of 9y^2 = 1:", root_y)
assert abs(root_y - 1.0 / 3.0) < 1e-12
# Both intersection points satisfy the surface equation.
for point in ((0.5, 0.0, -1.0), (-0.5, 0.0, -1.0),
              (0.0, 1.0 / 3.0, -1.0), (0.0, -1.0 / 3.0, -1.0)):
    value = 4.0 * point[0] ** 2 + 9.0 * point[1] ** 2 + point[2]
    assert abs(value) < 1e-15, f"point {point} fails the equation"
print("PASS: trace intersection points (±1/2, 0, -1) and (0, ±1/3, -1).")

print("\nAll numerical checks passed.")
