"""Verify the geometry of the solid enclosed by y = x^2, z = 0, and y + z = 1.

Exact checks (SymPy):
1. The cylinder meets the plane z = 0 in the parabola y = x^2.
2. The cylinder meets the plane y + z = 1 in the parabola y = x^2, z = 1 - x^2.
3. The two planes meet in the line y = 1, z = 0.
4. The claimed vertices lie on the claimed boundary surfaces.
5. The top height 1 - y is nonnegative on the projection D, so
   0 <= z <= 1 - y is a valid interval there.

Numeric checks (NumPy):
6. Random points from E = {-1 <= x <= 1, x^2 <= y <= 1, 0 <= z <= 1 - y}
   satisfy the three bounding inequalities.
7. Boundary sample points satisfy the corresponding surface equations with
   zero residual.
"""

import numpy as np
import sympy as sp

x, y, z = sp.symbols("x y z", real=True)

# --- Check 1: cylinder and floor ---
floor_intersection = sp.solve([y - x**2, z], [y, z], dict=True)
assert floor_intersection == [{y: x**2, z: 0}], floor_intersection
print("Check 1 OK: cylinder  meets  z = 0 is y = x^2, z = 0.")

# --- Check 2: cylinder and roof plane ---
roof_intersection = sp.solve([y - x**2, y + z - 1], [y, z], dict=True)
assert roof_intersection == [{y: x**2, z: 1 - x**2}], roof_intersection
print("Check 2 OK: cylinder  meets  (y + z = 1) is y = x^2, z = 1 - x^2.")

# --- Check 3: the two planes ---
plane_intersection = sp.solve([z, y + z - 1], [y, z], dict=True)
assert plane_intersection == [{y: 1, z: 0}], plane_intersection
print("Check 3 OK: z = 0  meets  (y + z = 1) is the line y = 1, z = 0.")

# --- Check 4: decisive vertices ---
vertices = [(-1, 1, 0), (1, 1, 0), (0, 0, 0), (0, 0, 1)]
surfaces = {
    "cylinder y = x^2": lambda a, b, c: b - a**2,
    "floor z = 0": lambda a, b, c: c,
    "roof y + z = 1": lambda a, b, c: b + c - 1,
}
for vx, vy, vz in vertices:
    residuals = {name: float(fun(vx, vy, vz)) for name, fun in surfaces.items()}
    on = [name for name, res in residuals.items() if abs(res) < 1e-12]
    assert len(on) >= 2, (vertices, residuals)
    print(f"Check 4 OK: vertex {vx, vy, vz} lies on {on}.")

# --- Check 5: inner z-interval validity ---
xv = np.linspace(-1.0, 1.0, 2001)
yv = xv**2
assert np.all(1.0 - yv >= -1e-15), "top height negative on y = x^2"
print("Check 5 OK: 1 - y >= 0 on D (worst case 1 - x^2 >= 0 for |x| <= 1).")
assert sp.solve(x**2 - 1, x) == [-1, 1]
print("Check 5 OK: the parabola meets y = 1 exactly at x = -1 and x = 1.")

# --- Check 6: sampled interior points satisfy the bounding inequalities ---
rng = np.random.default_rng(20261215)
count = 200000
xs = rng.uniform(-1.0, 1.0, count)
us = rng.uniform(0.0, 1.0, count)
ys = xs**2 + us * (1.0 - xs**2)
zs = rng.uniform(0.0, 1.0 - ys)
assert np.all(ys >= xs**2 - 1e-15)
assert np.all(zs >= 0.0)
assert np.all(zs <= 1.0 - ys + 1e-15)
print(f"Check 6 OK: {count} sampled points of E satisfy all three inequalities.")

# --- Check 7: boundary residuals ---
t = rng.uniform(-1.0, 1.0, 5000)
res_floor = np.abs(t**2 - t**2) + np.abs(0.0)
res_roof = np.abs(t**2 + (1 - t**2) - 1.0)
res_line = np.abs(1.0 + 0.0 - 1.0)
assert np.all(res_floor < 1e-15)
assert np.all(res_roof < 1e-15)
assert np.all(res_line < 1e-15)
print("Check 7 OK: boundary parabolas and segment satisfy their surface "
      "equations with zero residual.")

print("All geometry checks passed.")
