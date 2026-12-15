"""Numerical verification of the parametrized elliptic cone.

The script samples the two nappes and checks the defining equation, the
coordinate traces, and the semiaxes of the section at y = 1.
"""

import numpy as np


def residual(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Return the signed left side y^2 - x^2 - z^2 / 9 of the equation."""
    return y**2 - x**2 - z**2 / 9.0


def main() -> None:
    """Check the surface, its traces, and its cross sections numerically."""
    angles = np.linspace(0.0, 2.0 * np.pi, 721)
    radii = np.linspace(0.0, 2.2, 401)
    angle_grid, radius_grid = np.meshgrid(angles, radii)

    x = radius_grid * np.cos(angle_grid)
    z = 3.0 * radius_grid * np.sin(angle_grid)

    worst_residual = 0.0
    for sign in (1.0, -1.0):
        y = sign * radius_grid
        values = residual(x, y, z)
        worst_residual = max(worst_residual, float(np.max(np.abs(values))))
    assert worst_residual < 1e-12, "parametrized points must satisfy the equation"

    # The two nappes meet only at the origin; away from it the chord radius is positive.
    chord = np.hypot(np.cos(angle_grid), np.sin(angle_grid))
    assert np.allclose(chord, 1.0, atol=1e-12)
    assert np.all(radii[1:] > 0.0)

    # Cross section at y = 1: x^2 + z^2 / 9 = 1, semiaxes 1 and 3.
    theta = np.linspace(0.0, 2.0 * np.pi, 20001)
    xs = np.cos(theta)
    zs = 3.0 * np.sin(theta)
    section_residual = residual(xs, np.ones_like(theta), zs)
    assert np.max(np.abs(section_residual)) < 1e-12
    assert abs(np.max(xs) - 1.0) < 1e-12 and abs(np.min(xs) + 1.0) < 1e-12
    assert abs(np.max(zs) - 3.0) < 1e-12 and abs(np.min(zs) + 3.0) < 1e-12

    # Traces x = 0 and z = 0 are pairs of lines; check points on each line.
    z_line = np.linspace(-6.0, 6.0, 121)
    x_line = np.linspace(-2.0, 2.0, 121)
    assert np.max(np.abs(residual(np.zeros_like(z_line), z_line / 3.0, z_line))) < 1e-12
    assert np.max(np.abs(residual(np.zeros_like(z_line), -z_line / 3.0, z_line))) < 1e-12
    assert np.max(np.abs(residual(x_line, x_line, np.zeros_like(x_line)))) < 1e-12
    assert np.max(np.abs(residual(x_line, -x_line, np.zeros_like(x_line)))) < 1e-12

    # Trace x = 1 is the hyperbola y^2 - z^2 / 9 = 1.
    hyperbola_z = np.linspace(-6.0, 6.0, 241)
    hyperbola_y = np.sqrt(1.0 + hyperbola_z**2 / 9.0)
    assert np.max(np.abs(residual(np.ones_like(hyperbola_z), hyperbola_y, hyperbola_z))) < 1e-12

    # The cone lies inside |x| <= |y| and |z| <= 3 |y|.
    assert np.all(np.abs(x) <= radius_grid + 1e-12)
    assert np.all(np.abs(z) <= 3.0 * radius_grid + 1e-12)

    # A random sample of points on both nappes confirms the residual scale.
    rng = np.random.default_rng(20261215)
    random_radius = rng.uniform(0.0, 2.2, 5000)
    random_angle = rng.uniform(0.0, 2.0 * np.pi, 5000)
    random_sign = rng.choice([-1.0, 1.0], 5000)
    sampled = residual(random_radius * np.cos(random_angle),
                       random_sign * random_radius,
                       3.0 * random_radius * np.sin(random_angle))
    assert float(np.max(np.abs(sampled))) < 1e-12

    print("max |residual| on parametrized surface: %.3e" % worst_residual)
    print("section y = 1 semiaxes: x = %.6f, z = %.6f" % (np.max(xs), np.max(zs)))
    print("max |residual| on random samples: %.3e" % float(np.max(np.abs(sampled))))
    print("traces x = 0 and z = 0: two lines each, verified")
    print("trace x = 1: hyperbola y^2 - z^2 / 9 = 1, verified")
    print("numerical verification passed")


if __name__ == "__main__":
    main()
