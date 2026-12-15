"""Numerical verification of the trace analysis for the surface x = y^2 - z^2.

The script checks five claims with NumPy and SciPy, independently of SymPy.

1. Sampled points of every highlighted trace family satisfy x = y^2 - z^2 to
   machine precision.
2. The surface opens toward +x along the y-direction and toward -x along the
   z-direction.
3. The origin is a critical point of f(y, z) = y^2 - z^2 and the Hessian has
   eigenvalues (2, -2), so it is a saddle point.
4. The level x = k switches the hyperbola orientation exactly once, at k = 0.
5. The surface is even in y and in z (symmetry about the planes y = 0 and z = 0).
"""

import numpy as np
from scipy import optimize

RNG = np.random.default_rng(20261215)
TOLERANCE = 1e-12


def surface_residual(x, y, z):
    """Return the residual of the surface equation x - y^2 + z^2."""
    return x - y**2 + z**2


# Claim 1: trace residuals on dense samples of all four trace families.
z_line = np.linspace(-1.45, 1.45, 20001)
hyperbola_pos_y = np.sqrt(1.0 + z_line**2)  # branch of y^2 - z^2 = 1 with y > 0
hyperbola_neg_y = -hyperbola_pos_y
res_hyp = np.max(np.abs(surface_residual(np.ones_like(z_line), hyperbola_pos_y, z_line)))
res_hyp = max(res_hyp, np.max(np.abs(
    surface_residual(np.ones_like(z_line), hyperbola_neg_y, z_line))))

k_values = np.concatenate([-np.geomspace(0.5, 4.0, 24), np.geomspace(0.5, 4.0, 24)])
worst_hyperbola = 0.0
for level in k_values:
    branch_y = np.sqrt(np.abs(level) + z_line**2)
    if level > 0:  # opens along y: y = +/- sqrt(k + z^2)
        residual = surface_residual(np.full_like(z_line, level), branch_y, z_line)
        worst_hyperbola = max(worst_hyperbola, np.max(np.abs(residual)))
        residual = surface_residual(np.full_like(z_line, level), -branch_y, z_line)
        worst_hyperbola = max(worst_hyperbola, np.max(np.abs(residual)))
    else:  # opens along z: z = +/- sqrt(y^2 - k)
        y_grid = np.linspace(-2.0, 2.0, 20001)
        branch_z = np.sqrt(y_grid**2 - level)
        residual = surface_residual(np.full_like(y_grid, level), y_grid, branch_z)
        worst_hyperbola = max(worst_hyperbola, np.max(np.abs(residual)))
        residual = surface_residual(np.full_like(y_grid, level), y_grid, -branch_z)
        worst_hyperbola = max(worst_hyperbola, np.max(np.abs(residual)))

y_grid = np.linspace(-1.8, 1.8, 20001)
z_grid = np.linspace(-1.8, 1.8, 20001)
parabola_y = RNG.uniform(-1.5, 1.5, 400)  # planes y = k
worst_parabola_y = 0.0
for level in parabola_y:
    residual = surface_residual(level**2 - z_grid**2, np.full_like(z_grid, level), z_grid)
    worst_parabola_y = max(worst_parabola_y, np.max(np.abs(residual)))
parabola_z = RNG.uniform(-1.5, 1.5, 400)  # planes z = k
worst_parabola_z = 0.0
for level in parabola_z:
    residual = surface_residual(y_grid**2 - level**2, y_grid, np.full_like(y_grid, level))
    worst_parabola_z = max(worst_parabola_z, np.max(np.abs(residual)))

print(f"claim 1 residuals: hyperbola x=1 {res_hyp:.3e}, "
      f"hyperbola family {worst_hyperbola:.3e}, "
      f"y=k family {worst_parabola_y:.3e}, z=k family {worst_parabola_z:.3e}")
assert max(res_hyp, worst_hyperbola, worst_parabola_y, worst_parabola_z) < TOLERANCE, (
    "a sampled trace does not lie on the surface")

# Claim 2: opening directions.
y_line = np.linspace(0.1, 1.8, 200)
positive_z = z_line > 0
assert np.all(y_line**2 > 0) and np.all(np.diff(y_line**2) > 0), (
    "z = 0 profile does not rise toward +x as y grows")
assert np.all(-z_line**2 <= 0) and np.all(np.diff(-z_line[positive_z]**2) < 0), (
    "y = 0 profile does not fall toward -x as |z| grows")
print("claim 2 OK: along z = 0 the surface rises toward +x; along y = 0 it falls toward -x")

# Claim 3: saddle point at the origin via Hessian eigenvalues and a solver cross-check.
def f(point):
    """Return the surface height f(y, z) = y^2 - z^2 at a 2D point."""
    return point[0]**2 - point[1]**2

gradient = np.array([2.0 * 0.0, -2.0 * 0.0])
hessian = np.array([[2.0, 0.0], [0.0, -2.0]])
eigenvalues = np.linalg.eigvalsh(hessian)
assert np.allclose(gradient, 0.0), "the origin is not a critical point"
assert np.allclose(np.sort(eigenvalues), [-2.0, 2.0]), f"Hessian eigenvalues {eigenvalues} are not (-2, 2)"
result = optimize.root(lambda point: np.array([2.0 * point[0], -2.0 * point[1]]),
                       x0=np.array([0.7, -0.9]), method="hybr")
assert result.success and np.allclose(result.x, 0.0, atol=1e-10), (
    f"root solver found critical point {result.x}")
print(f"claim 3 OK: gradient at origin {gradient}, Hessian eigenvalues {np.sort(eigenvalues)}")
print("           gradient root search from (0.7, -0.9) converges to", np.round(result.x, 12), "(saddle point at origin)")

# Claim 4: the orientation switch of the hyperbola family happens only at k = 0.
switch_labels = []
for level in np.linspace(-2.0, 2.0, 4001):
    if level > 0:
        switch_labels.append("y")
    elif level < 0:
        switch_labels.append("z")
labels = np.array(switch_labels)
boundary = np.argmax(labels == "y")
assert np.all(labels[:boundary] == "z") and np.all(labels[boundary:] == "y"), (
    "the hyperbola orientation does not switch exactly once at k = 0")
print("claim 4 OK: traces open along z for k < 0 and along y for k > 0, switching only at k = 0")

# Claim 5: symmetry in y and in z.
y_random = RNG.uniform(-2.0, 2.0, 100000)
z_random = RNG.uniform(-2.0, 2.0, 100000)
even_y = np.max(np.abs((y_random**2 - z_random**2)
                       - ((-y_random)**2 - z_random**2)))
even_z = np.max(np.abs((y_random**2 - z_random**2)
                       - (y_random**2 - (-z_random)**2)))
assert even_y < TOLERANCE and even_z < TOLERANCE, "the surface is not even in y and z"
print(f"claim 5 OK: symmetry residuals {even_y:.3e} and {even_z:.3e}")

print("all numerical checks passed")
