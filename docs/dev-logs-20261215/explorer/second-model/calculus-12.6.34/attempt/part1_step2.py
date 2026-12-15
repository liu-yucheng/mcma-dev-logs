"""Step 2: numerical verification of the paraboloid and its traces.

The script samples the parametrization of the surface, checks the residual of
the original equation, measures the trace semiaxes, and confirms that the
half-space x < 0 is empty and that the plane x = 0 touches the surface only
at the vertex.
"""

import numpy as np

RNG = np.random.default_rng(20261215)


def original_residual(x, y, z):
    """Return 4 y^2 + z^2 - x - 16 y - 4 z + 20 evaluated elementwise."""
    return 4.0 * y**2 + z**2 - x - 16.0 * y - 4.0 * z + 20.0


def surface_points(count):
    """Sample points on x = t^2, y = 2 + (t/2) cos(theta), z = 2 + t sin(theta)."""
    t = RNG.uniform(0.0, 3.0, count)
    theta = RNG.uniform(0.0, 2.0 * np.pi, count)
    return t**2, 2.0 + 0.5 * t * np.cos(theta), 2.0 + t * np.sin(theta)


# Check 1: the original equation vanishes on sampled surface points.
xs, ys, zs = surface_points(100_000)
residuals = original_residual(xs, ys, zs)
print("surface residual: max |res| = %.3e over %d points"
      % (np.max(np.abs(residuals)), len(xs)))
assert np.max(np.abs(residuals)) < 1e-9

# Negative control: perturbing x off the surface gives a nonzero residual.
xs_perturbed = xs + 0.3
residuals_perturbed = original_residual(xs_perturbed, ys, zs)
print("perturbed points: min |res| = %.3e" % np.min(np.abs(residuals_perturbed)))
assert np.min(np.abs(residuals_perturbed)) > 1e-6

# Check 2: the trace ellipses at x = k have semiaxes sqrt(k)/2 and sqrt(k).
for level in (1.0, 4.0, 9.0):
    theta = np.linspace(0.0, 2.0 * np.pi, 400_001)
    ellipse_y = 2.0 + 0.5 * np.sqrt(level) * np.cos(theta)
    ellipse_z = 2.0 + np.sqrt(level) * np.sin(theta)
    ellipse_x = np.full_like(theta, level)
    trace_residual = original_residual(ellipse_x, ellipse_y, ellipse_z)
    y_semiaxis_measured = np.max(np.abs(ellipse_y - 2.0))
    z_semiaxis_measured = np.max(np.abs(ellipse_z - 2.0))
    print("trace x = %g: max |res| = %.3e, y-semiaxis %.12f (exact %.12f), "
          "z-semiaxis %.12f (exact %.12f)"
          % (level, np.max(np.abs(trace_residual)),
             y_semiaxis_measured, np.sqrt(level) / 2.0,
             z_semiaxis_measured, np.sqrt(level)))
    assert np.max(np.abs(trace_residual)) < 1e-9
    assert abs(y_semiaxis_measured - np.sqrt(level) / 2.0) < 1e-9
    assert abs(z_semiaxis_measured - np.sqrt(level)) < 1e-9
    ratio = z_semiaxis_measured / y_semiaxis_measured
    print("  ratio z/y = %.12f" % ratio)
    assert abs(ratio - 2.0) < 1e-9

# Check 3: no surface point has x < 0.
probe_x = np.full(50_000, -0.05)
probe_y = RNG.uniform(-2.0, 6.0, 50_000)
probe_z = RNG.uniform(-2.0, 6.0, 50_000)
probe_residual = original_residual(probe_x, probe_y, probe_z)
print("slice x = -0.05: min residual = %.6f (must stay positive)" % probe_residual.min())
assert probe_residual.min() > 0.0

# Check 4: the plane x = 0 meets the surface only at the vertex (0, 2, 2).
plane_x = np.zeros(20_000)
plane_y = RNG.uniform(-1.0, 5.0, 20_000)
plane_z = RNG.uniform(-1.0, 5.0, 20_000)
plane_residual = original_residual(plane_x, plane_y, plane_z)
argmin = int(np.argmin(plane_residual))
print("plane x = 0: min residual = %.3e at (y, z) = (%.6f, %.6f)"
      % (plane_residual[argmin], plane_y[argmin], plane_z[argmin]))
# The residual on the plane x = 0 is 4 (y - 2)^2 + (z - 2)^2 >= 0, with
# equality only at the vertex (2, 2). The random sample only approaches it.
assert plane_residual.min() >= 0.0
assert plane_residual.min() < 5e-3
identity_error = np.max(np.abs(plane_residual
                               - (4.0 * (plane_y - 2.0) ** 2
                                  + (plane_z - 2.0) ** 2)))
print("plane identity |res - (4(y-2)^2 + (z-2)^2)| max = %.3e" % identity_error)
assert identity_error < 1e-12
vertex_value = float(original_residual(np.array([0.0]), np.array([2.0]), np.array([2.0]))[0])
print("exact vertex value on the plane x = 0: %.3e" % vertex_value)
assert vertex_value == 0.0

# Check 5: the axis line y = 2, z = 2 meets the surface only at the vertex.
axis_residual = original_residual(np.linspace(0.1, 9.0, 100), 2.0, 2.0)
print("axis points x in (0, 9]: residual sign = %s (nonzero everywhere)"
      % np.all(axis_residual != 0.0))
assert np.all(axis_residual != 0.0)

print("STEP 2 PASSED")
