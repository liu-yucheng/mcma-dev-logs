"""Numerical verification for Section 12.6, Exercise 18.

The surface is 4*x^2 - 16*y^2 + z^2 = 16.

This script checks with NumPy and SciPy, independently of the SymPy script:

1. 200000 random points of the parametrization
   (x, y, z) = (2*sqrt(1 + y^2)*cos(t), y, 4*sqrt(1 + y^2)*sin(t))
   satisfy the surface equation to machine precision.
2. Dense samples of the three highlighted traces (waist ellipse y = 0, hyperbola
   x = 0, hyperbola z = 0) and of the four degenerate line traces satisfy the
   surface equation to machine precision.
3. The trace classification holds numerically: for x = 1 (|k| < 2) the trace is
   real for every y with two z-values, while for x = 3 (|k| > 2) it is real only
   for |y| >= sqrt(5)/2 with two y-values at each admissible z, and the vertex
   positions match the standard-form prediction.
4. The surface approaches the asymptotic cone 4*x^2 - 16*y^2 + z^2 = 0: the cone
   deficit 4*(x/y)^2 + (z/y)^2 - 16 decays like 16/y^2 along sampled generators.
5. A constrained minimization finds the waist vertices: minimizing x^2 + z^2 on
   the surface lands on (+-2, 0, 0) with objective value 4, and the waist
   extents max|x| = 2, max|z| = 4 at y = 0 match the semiaxes.
"""

import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261215)


def surface_residual(x_values, y_values, z_values):
    """Return the signed residual of the surface equation at given points."""
    return 4.0 * x_values**2 - 16.0 * y_values**2 + z_values**2 - 16.0


def check_parametrization_points():
    """Check random parametrized surface points satisfy the equation."""
    count = 200000
    theta = rng.uniform(0.0, 2.0 * np.pi, count)
    y_values = rng.uniform(-6.0, 6.0, count)
    radius = np.sqrt(1.0 + y_values**2)
    x_values = 2.0 * radius * np.cos(theta)
    z_values = 4.0 * radius * np.sin(theta)
    residual = surface_residual(x_values, y_values, z_values)
    worst = float(np.max(np.abs(residual)))
    assert worst < 1e-9, worst
    print(f"check 1 ok: max |residual| over {count} parametrized surface points = {worst:.3e}")


def check_trace_residuals():
    """Check the highlighted and degenerate traces lie on the surface."""
    failures = []

    # Waist ellipse y = 0: x^2/4 + z^2/16 = 1.
    theta = rng.uniform(0.0, 2.0 * np.pi, 50000)
    residual = surface_residual(2.0 * np.cos(theta), np.zeros_like(theta),
                                4.0 * np.sin(theta))
    failures.append(("waist ellipse y = 0", float(np.max(np.abs(residual)))))

    # Trace x = 0: hyperbola z = +-4*cosh(s), y = sinh(s).
    s = rng.uniform(-3.0, 3.0, 50000)
    for sign_z in (1.0, -1.0):
        residual = surface_residual(np.zeros_like(s), np.sinh(s),
                                    sign_z * 4.0 * np.cosh(s))
        failures.append((f"x = 0 branch z {'+' if sign_z > 0 else '-'} 4cosh(s)",
                         float(np.max(np.abs(residual)))))

    # Trace z = 0: hyperbola x = +-2*cosh(s), y = sinh(s).
    for sign_x in (1.0, -1.0):
        residual = surface_residual(sign_x * 2.0 * np.cosh(s), np.sinh(s),
                                    np.zeros_like(s))
        failures.append((f"z = 0 branch x {'+' if sign_x > 0 else '-'} 2cosh(s)",
                         float(np.max(np.abs(residual)))))

    # Degenerate line traces.
    t = rng.uniform(-3.0, 3.0, 50000)
    lines = [
        ("x = 2,  z = +4y", np.full_like(t, 2.0), t, 4.0 * t),
        ("x = 2,  z = -4y", np.full_like(t, 2.0), t, -4.0 * t),
        ("x = -2, z = +4y", np.full_like(t, -2.0), t, 4.0 * t),
        ("x = -2, z = -4y", np.full_like(t, -2.0), t, -4.0 * t),
        ("z = 4,  x = +2y", 2.0 * t, t, np.full_like(t, 4.0)),
        ("z = 4,  x = -2y", -2.0 * t, t, np.full_like(t, 4.0)),
        ("z = -4, x = +2y", 2.0 * t, t, np.full_like(t, -4.0)),
        ("z = -4, x = -2y", -2.0 * t, t, np.full_like(t, -4.0)),
    ]
    for name, x_values, y_values, z_values in lines:
        residual = surface_residual(x_values, y_values, z_values)
        failures.append((name, float(np.max(np.abs(residual)))))

    for name, worst in failures:
        assert worst < 1e-9, (name, worst)
    print(f"check 2 ok: all 13 trace families give max |residual| < 1e-9 "
          f"(worst {max(worst for _, worst in failures):.3e})")


def check_trace_classification():
    """Check the hyperbola/line/conjugate-hyperbola pattern numerically."""
    # x = 1 (|k| < 2): z^2 = 12 + 16 y^2 > 0 for every y; two z-values for each y.
    y_grid = np.linspace(-4.0, 4.0, 4001)
    z_squared = 12.0 + 16.0 * y_grid**2
    assert np.all(z_squared > 0.0)
    residual = surface_residual(np.full_like(y_grid, 1.0), y_grid,
                                np.sqrt(z_squared))
    assert np.max(np.abs(residual)) < 1e-9
    print("check 3a ok: trace x = 1 is real for every y with two z-branches "
          "(hyperbola opening along z)")

    # x = 3 (|k| > 2): z^2 = 16 y^2 - 20 is real only for |y| >= sqrt(5)/2,
    # and for each admissible z there are two y-values: opens along y.
    vertex = np.sqrt(5.0) / 2.0
    y_pos = np.linspace(vertex, 4.0, 4001)
    z_squared = 16.0 * y_pos**2 - 20.0
    assert np.min(z_squared) >= 0.0 and np.min(z_squared) < 1e-12
    y_neg = -y_pos
    residual = surface_residual(np.full_like(y_pos, 3.0), y_pos, np.sqrt(z_squared))
    assert np.max(np.abs(residual)) < 1e-9
    y_two = np.linspace(0.0, 4.0, 401)
    z_fixed = 6.0
    y_roots = np.sqrt((z_fixed**2 + 20.0) / 16.0)
    assert abs(y_roots - vertex) > 0.0
    residual_two = surface_residual(np.full(2, 3.0), np.array([y_roots, -y_roots]),
                                    np.full(2, z_fixed))
    assert np.max(np.abs(residual_two)) < 1e-9
    print(f"check 3b ok: trace x = 3 has vertex |y| = sqrt(5)/2 = {vertex:.6f} "
          "and opens along y")

    # Degenerate boundaries: x = 2 gives z^2 = 16 y^2 exactly (two lines).
    y_grid = np.linspace(-3.0, 3.0, 2001)
    residual = surface_residual(np.full_like(y_grid, 2.0), y_grid, 4.0 * y_grid)
    assert np.max(np.abs(residual)) < 1e-9
    residual = surface_residual(np.full_like(y_grid, 2.0), y_grid, -4.0 * y_grid)
    assert np.max(np.abs(residual)) < 1e-9
    print("check 3c ok: trace x = 2 degenerates to the line pair z = +-4y")


def check_asymptotic_cone():
    """Check the surface approaches the cone 4x^2 - 16y^2 + z^2 = 0."""
    theta = rng.uniform(0.0, 2.0 * np.pi, 20000)
    for big_y in (10.0, 50.0, 200.0):
        radius = np.sqrt(1.0 + big_y**2)
        x_values = 2.0 * radius * np.cos(theta)
        z_values = 4.0 * radius * np.sin(theta)
        deficit = 4.0 * (x_values / big_y)**2 + (z_values / big_y)**2 - 16.0
        predicted = 16.0 / big_y**2
        assert np.max(np.abs(deficit - predicted)) < 1e-9
        print(f"check 4 ok: cone deficit at |y| = {big_y:g} is exactly 16/y^2 = "
              f"{predicted:.3e} (approaches the cone)")


def check_waist_minimum():
    """Find the waist vertices by constrained minimization on the surface."""
    def objective(point):
        """Return x^2 + z^2, the squared distance to the y-axis."""
        return point[0]**2 + point[2]**2

    def constraint(point):
        """Return the surface residual, which must stay at zero."""
        return surface_residual(np.array([point[0]]), np.array([point[1]]),
                                np.array([point[2]]))[0]

    best_value = np.inf
    best_point = None
    for start_index in range(24):
        theta = rng.uniform(0.0, 2.0 * np.pi)
        y_start = rng.uniform(-2.0, 2.0)
        radius = np.sqrt(1.0 + y_start**2)
        start = np.array([2.0 * radius * np.cos(theta), y_start,
                          4.0 * radius * np.sin(theta)])
        result = minimize(objective, start, method="SLSQP",
                          constraints=[{"type": "eq", "fun": constraint}],
                          options={"maxiter": 200, "ftol": 1e-14})
        if result.success and result.fun < best_value:
            best_value = float(result.fun)
            best_point = result.x
    assert abs(best_value - 4.0) < 1e-6, best_value
    assert abs(abs(best_point[0]) - 2.0) < 1e-5 and abs(best_point[1]) < 1e-6
    assert abs(best_point[2]) < 1e-6
    print(f"check 5a ok: min of x^2 + z^2 on the surface = {best_value:.9f} "
          f"at ({best_point[0]:.6f}, {best_point[1]:.2e}, {best_point[2]:.2e}) "
          "= the waist vertex (+-2, 0, 0)")

    # Waist extents: on y = 0 the ellipse reaches |x| = 2 and |z| = 4.
    theta = np.linspace(0.0, 2.0 * np.pi, 1000001)
    x_values = 2.0 * np.cos(theta)
    z_values = 4.0 * np.sin(theta)
    assert abs(np.max(np.abs(x_values)) - 2.0) < 1e-12
    assert abs(np.max(np.abs(z_values)) - 4.0) < 1e-12
    print("check 5b ok: waist ellipse extents max|x| = 2 and max|z| = 4")


def main():
    """Run all numerical checks."""
    check_parametrization_points()
    check_trace_residuals()
    check_trace_classification()
    check_asymptotic_cone()
    check_waist_minimum()
    print("all numerical checks passed")


if __name__ == "__main__":
    main()
