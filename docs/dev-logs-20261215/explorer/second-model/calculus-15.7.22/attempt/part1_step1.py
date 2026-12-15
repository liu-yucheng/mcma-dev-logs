"""Verify the description of the solid and the inner y-integral.

The solid is E = {(x, y, z) : (x, z) in D, -1 <= y <= 4 - z} with D the disk
x^2 + z^2 <= 4 in the xz-plane. This script checks symbolically that the upper
bound 4 - z stays above the lower bound -1 on all of D and that the inner
integral equals 5 - z, and numerically that sampled points on each boundary
surface satisfy the defining inequalities.
"""

import numpy as np
import sympy as sp


def check_bounds_symbolically() -> None:
    """Show 4 - z > -1 on the closed disk and integrate the inner y-interval exactly."""
    t = sp.Symbol("t", real=True)
    # The largest value of z on the closed disk x^2 + z^2 <= 4 is reached on the
    # boundary circle x = 2 cos(t), z = 2 sin(t), so the smallest gap
    # (4 - z) - (-1) = 5 - z on the disk equals the minimum of 5 - 2 sin(t).
    gap_min = sp.minimum(5 - 2 * sp.sin(t), t, sp.Interval(0, 2 * sp.pi))
    print(f"symbolic minimum of (4 - z) - (-1) on the disk boundary: {gap_min}")
    assert gap_min == 3, "the top plane must stay strictly above the bottom plane"

    y, z = sp.symbols("y z", real=True)
    inner = sp.integrate(sp.Integer(1), (y, -1, 4 - z))
    print(f"symbolic inner integral int_(y=-1)^(4-z) dy = {sp.simplify(inner)}")
    assert sp.simplify(inner - (5 - z)) == 0, "inner integral must equal 5 - z"


def sample_disk(count: int, rng: np.random.Generator) -> np.ndarray:
    """Return `count` uniform random points (x, z) in the disk x^2 + z^2 <= 4."""
    radius = 2.0 * np.sqrt(rng.random(count))
    angle = 2.0 * np.pi * rng.random(count)
    return np.column_stack((radius * np.cos(angle), radius * np.sin(angle)))


def check_boundary_sampling() -> None:
    """Check sampled wall, bottom, top, and interior points against the inequalities."""
    rng = np.random.default_rng(20261215)
    count = 20000

    # Cylinder wall: x = 2 cos(u), z = 2 sin(u), y uniform in [-1, 4 - z].
    u = 2.0 * np.pi * rng.random(count)
    wall_x = 2.0 * np.cos(u)
    wall_z = 2.0 * np.sin(u)
    wall_y = -1.0 + (5.0 - 2.0 * np.sin(u)) * rng.random(count)
    wall_radial = np.abs(wall_x**2 + wall_z**2 - 4.0).max()
    wall_y_ok = bool(np.all(wall_y >= -1.0) and np.all(wall_y <= 4.0 - wall_z + 1e-12))
    print(f"wall: max |x^2+z^2-4| = {wall_radial:.3e}, y-bounds respected: {wall_y_ok}")
    assert wall_radial < 1e-9 and wall_y_ok

    # Bottom face: y = -1 over random disk points.
    disk = sample_disk(count, rng)
    bottom_radial = np.abs(disk[:, 0] ** 2 + disk[:, 1] ** 2).max()
    print(f"bottom: max x^2+z^2 = {bottom_radial:.6f} (must be <= 4), y = -1 fixed")
    assert bottom_radial <= 4.0

    # Top face: y = 4 - z over random disk points, always above the bottom plane.
    top_y = 4.0 - disk[:, 1]
    top_res = np.abs(top_y + disk[:, 1] - 4.0).max()
    top_ok = bool(np.all(top_y >= -1.0))
    print(f"top: max |y+z-4| = {top_res:.3e}, y >= -1 everywhere: {top_ok}")
    assert top_res < 1e-12 and top_ok

    # Interior points satisfy every inequality strictly.
    interior_y = -1.0 + (5.0 - disk[:, 1]) * rng.random(count)
    strict = (
        (disk[:, 0] ** 2 + disk[:, 1] ** 2 < 4.0)
        & (interior_y > -1.0)
        & (interior_y < 4.0 - disk[:, 1])
    )
    print(f"interior: {int(strict.sum())} of {count} random points strictly inside")
    assert strict.all(), "every sampled point must lie strictly inside E"


if __name__ == "__main__":
    check_bounds_symbolically()
    check_boundary_sampling()
    print("part1_step1: all checks passed")
