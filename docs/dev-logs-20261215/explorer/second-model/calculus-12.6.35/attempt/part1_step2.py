"""Numerical NumPy/SciPy verification for the cone (Stewart 12.6 #35).

The script samples the parametrized double cone, measures horizontal
cross-section radii with a root finder, and checks the line traces in the
planes x = 2 and z = 1 against the original equation.
"""

import numpy as np
from scipy.optimize import brentq

SURFACE = lambda x, y, z: x**2 - y**2 + z**2 - 4 * x - 2 * y - 2 * z + 4


def surface_points(count: int, rho_max: float, seed: int) -> np.ndarray:
    """Sample points on both nappes of the cone y+1 = +/- sqrt((x-2)^2+(z-1)^2)."""
    generator = np.random.default_rng(seed)
    theta = generator.uniform(0.0, 2.0 * np.pi, count)
    rho = generator.uniform(0.0, rho_max, count)
    sign = generator.choice((-1.0, 1.0), count)
    x = 2.0 + rho * np.cos(theta)
    y = -1.0 + sign * rho
    z = 1.0 + rho * np.sin(theta)
    return np.column_stack([x, y, z])


def check_on_surface(points: np.ndarray, tolerance: float) -> None:
    """Confirm every sampled surface point satisfies the original equation."""
    values = np.abs(SURFACE(*points.T))
    print(f"on-surface sample: {points.shape[0]} points, max |F| = {values.max():.3e}")
    assert values.max() < tolerance, "surface sampling failed the equation"


def check_off_surface(count: int = 20_000) -> None:
    """Confirm points moved off the meridian radius do not satisfy the equation.

    The cone is scale invariant about the vertex, so a radial shift is used:
    with rho' = rho + 0.2 at the same theta and nappe sign, F = (rho+0.2)^2 - rho^2
    = 0.4*rho + 0.04, which is bounded away from zero for every rho >= 0.
    """
    generator = np.random.default_rng(23)
    theta = generator.uniform(0.0, 2.0 * np.pi, count)
    rho = generator.uniform(0.0, 5.0, count)
    sign = generator.choice((-1.0, 1.0), count)
    x = 2.0 + (rho + 0.2) * np.cos(theta)
    y = -1.0 + sign * rho
    z = 1.0 + (rho + 0.2) * np.sin(theta)
    values = np.abs(SURFACE(x, y, z))
    theory = 0.4 * rho + 0.04
    print(f"off-surface control: min |F| = {values.min():.3e}, "
          f"max |F - (0.4 rho + 0.04)| = {np.abs(values - theory).max():.3e}")
    assert values.min() > 1e-2, "off-surface control unexpectedly small"
    assert np.abs(values - theory).max() < 1e-9, "radial control formula mismatch"


def cross_section_radius(level: float, theta: float) -> float:
    """Measure the radius of the cross-section F=0, y=level along one ray."""
    def along_ray(offset: float) -> float:
        return SURFACE(2.0 + offset * np.cos(theta), level,
                       1.0 + offset * np.sin(theta))

    expected = abs(level + 1.0)
    root = brentq(along_ray, expected - 0.5, expected + 0.5, xtol=1e-14)
    return root


def check_cross_sections(levels: list[float]) -> None:
    """Confirm each horizontal cross-section is a circle of radius |k+1|."""
    generator = np.random.default_rng(7)
    for level in levels:
        expected = abs(level + 1.0)
        theta = generator.uniform(0.0, 2.0 * np.pi, 6)
        circle = np.column_stack([2.0 + expected * np.cos(theta), np.full(6, level),
                                  1.0 + expected * np.sin(theta)])
        residual = np.abs(SURFACE(*circle.T)).max()
        if expected == 0.0:
            # The plane y = -1 cuts the cone in the single vertex point.
            probe = generator.uniform(-0.8, 0.8, (50, 2))
            plane_values = SURFACE(2.0 + probe[:, 0], level, 1.0 + probe[:, 1])
            error = float(np.abs(plane_values).min())
            print(f"y={level:+g}: degenerate section, min |F| off vertex = {error:.2e}, "
                  f"vertex residual {residual:.2e}")
            assert error > 1e-3 and residual < 1e-9, "degenerate section mismatch"
            continue
        measured = [cross_section_radius(level, angle) for angle in theta]
        error = max(abs(value - expected) for value in measured)
        print(f"y={level:+g}: expected radius {expected:.1f}, "
              f"max radius error {error:.2e}, circle residual {residual:.2e}")
        assert error < 1e-9 and residual < 1e-9, "cross-section radius mismatch"


def check_line_traces() -> None:
    """Confirm the two line traces in planes x=2 and z=1 lie on the surface."""
    t = np.linspace(-4.0, 2.0, 200)
    plane_x = SURFACE(np.full_like(t, 2.0), t, 1.0 + t + 1.0)
    plane_z = SURFACE(2.0 + t + 1.0, t, np.full_like(t, 1.0))
    print(f"line z-1=+(y+1) at x=2: max |F| = {np.abs(plane_x).max():.2e}")
    print(f"line x-2=+(y+1) at z=1: max |F| = {np.abs(plane_z).max():.2e}")
    assert np.abs(plane_x).max() < 1e-10 and np.abs(plane_z).max() < 1e-10
    plane_x2 = SURFACE(np.full_like(t, 2.0), t, 1.0 - (t + 1.0))
    plane_z2 = SURFACE(2.0 - (t + 1.0), t, np.full_like(t, 1.0))
    print(f"line z-1=-(y+1) at x=2: max |F| = {np.abs(plane_x2).max():.2e}")
    print(f"line x-2=-(y+1) at z=1: max |F| = {np.abs(plane_z2).max():.2e}")
    assert np.abs(plane_x2).max() < 1e-10 and np.abs(plane_z2).max() < 1e-10
    print("PASS: both line traces lie on the surface")


def main() -> None:
    """Run every numerical check."""
    points = surface_points(200_000, 5.0, seed=20261215)
    check_on_surface(points, tolerance=1e-9)
    check_off_surface()
    check_cross_sections([-3.0, -2.0, -1.0, 0.0, 1.0, 2.0])
    check_line_traces()
    print("ALL NUMERICAL CHECKS PASSED")


if __name__ == "__main__":
    main()
