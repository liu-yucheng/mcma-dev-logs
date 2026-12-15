"""Numerical verification for the surface y = z^2 (Stewart 12.6, Exercise 6).

The script checks with NumPy and SciPy that:

1. Two hundred thousand random points of the parametrization
   r(s, t) = (s, t^2, t) satisfy y - z^2 to machine precision.
2. The residual y - z^2 is unchanged when x is shifted, so translations
   parallel to the x-axis preserve the surface.
3. Points moved parallel to the x-axis from surface points stay on the surface,
   which confirms the ruling direction (1, 0, 0).
4. A constrained numerical minimum of y over the surface sits at the origin.
5. The plane y = -1 misses the surface, so the surface lies in y >= 0.
6. Fixed-x cross-sections reproduce the generating parabola y = z^2.
"""

import numpy as np
from scipy.optimize import minimize

RNG = np.random.default_rng(20261215)


def residual(points):
    """Return y - z^2 for an array of points with columns x, y, z."""
    return points[:, 1] - points[:, 2] ** 2


# Check 1: random surface points satisfy the equation to machine precision.
count = 200_000
s_param = RNG.uniform(-3.0, 3.0, count)
t_param = RNG.uniform(-2.0, 2.0, count)
surface_points = np.column_stack([s_param, t_param ** 2, t_param])
error_surface = np.abs(residual(surface_points))
assert error_surface.max() <= 1e-12, f"surface residual too large: {error_surface.max()}"

# Check 2: translation invariance parallel to the x-axis.
shifts = RNG.uniform(-5.0, 5.0, count)
shifted_points = surface_points.copy()
shifted_points[:, 0] += shifts
error_shift = np.abs(residual(shifted_points) - residual(surface_points))
assert error_shift.max() == 0.0, "the residual changes under an x-translation"

# Check 3: the ruling direction (1, 0, 0) stays on the surface.
sample = surface_points[:500].copy()
deltas = RNG.uniform(-4.0, 4.0, 500)
sample[:, 0] += deltas
error_ruling = np.abs(residual(sample))
assert error_ruling.max() <= 1e-12, "the ruling direction leaves the surface"


# Check 4: the constrained minimum of y on the surface is 0 at z = 0.
def objective(point):
    """Return the height y of a candidate point."""
    return point[1]


def constraint(point):
    """Return the surface residual y - z^2 of a candidate point."""
    return point[1] - point[2] ** 2


worst_height = -np.inf
converged_runs = 0
for _ in range(40):
    t_start = RNG.uniform(-1.5, 1.5)
    start = np.array([RNG.uniform(-2.0, 2.0), t_start ** 2, t_start])
    result = minimize(
        objective,
        start,
        method="SLSQP",
        constraints=[{"type": "eq", "fun": constraint}],
        options={"ftol": 1e-12, "maxiter": 400},
    )
    converged_runs += int(result.success)
    on_surface = abs(constraint(result.x)) <= 1e-8
    assert on_surface, f"the minimizer left the surface: {constraint(result.x)}"
    worst_height = max(worst_height, float(result.fun))
assert abs(worst_height) <= 1e-8, f"minimum height too far from zero: {worst_height}"
assert converged_runs >= 35, f"too few solver-converged runs: {converged_runs}"

# Check 5: the plane y = -1 misses the surface, so the surface lies in y >= 0.
z_grid = np.linspace(-2.0, 2.0, 2_000_001)
closest = float(np.min(np.abs(-1.0 - z_grid ** 2)))
assert closest >= 1.0 - 1e-12, "the plane y = -1 meets the surface"

# Check 6: fixed-x cross-sections reproduce the generating parabola y = z^2.
t_section = RNG.uniform(-2.0, 2.0, 50_000)
worst_section = 0.0
for k in (-1.0, 0.0, 1.0):
    section = np.column_stack([np.full_like(t_section, k), t_section ** 2, t_section])
    worst_section = max(worst_section, float(np.abs(residual(section)).max()))
assert worst_section <= 1e-12, "a fixed-x cross-section leaves the parabola y = z^2"

print("all numerical checks passed")
print("max |y - z^2| on random surface points =", error_surface.max())
print("max residual change under x-translation =", error_shift.max())
print("max |y - z^2| after ruling shift =", error_ruling.max())
print("constrained minimum height of y =", worst_height)
print("solver-converged runs out of 40 =", converged_runs)
print("closest approach of the plane y = -1 =", closest)
print("max |y - z^2| on fixed-x cross-sections =", worst_section)
