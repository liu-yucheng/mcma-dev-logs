"""Geometric setup checks for calculus-15.8.26, part (a).

The script verifies, with SymPy and with NumPy, the three facts that the
volume solution uses:

1. The cylinder r = a*cos(theta) is the vertical cylinder over the disk
   (x - a/2)**2 + y**2 <= (a/2)**2, that is, x**2 + y**2 <= a*x.
2. The trace disk D lies inside the closed disk r <= a; the farthest point of
   D from the origin is the tangency point (a, 0), and the nearest is the
   origin itself.
3. The sphere height sqrt(a**2 - r**2) is real at every point of D, so the
   z-limits of the solid are valid over the whole projection.
"""

import numpy as np
import sympy as sp

RNG_SEED = 20261215
"""int: Seed of the sampling checks, fixed for reproducibility."""

SAMPLE_COUNT = 400_000
"""int: Number of random sample points used in each sampling check."""


def check_cylinder_conversion() -> None:
    """Verify r = a*cos(theta) describes the cylinder x**2 + y**2 = a*x (SymPy)."""
    a, x, y, t = sp.symbols("a x y t", positive=True)
    # Parametrize the trace circle of radius a/2 centered at (a/2, 0).
    circle_x = a / 2 + (a / 2) * sp.cos(t)
    circle_y = (a / 2) * sp.sin(t)
    radius_squared = sp.expand(circle_x ** 2 + circle_y ** 2)
    difference = sp.simplify(radius_squared - a * circle_x)
    assert difference == 0, difference
    # Conversely, (x - a/2)**2 + y**2 - (a/2)**2 expands to x**2 + y**2 - a*x.
    expanded = sp.expand((x - a / 2) ** 2 + y ** 2 - (a / 2) ** 2)
    assert sp.simplify(expanded - (x ** 2 + y ** 2 - a * x)) == 0, expanded
    print("check_cylinder_conversion: PASS "
          "(trace circle satisfies x^2 + y^2 = a*x; the disk equation matches)")


def check_containment() -> None:
    """Verify the disk D lies inside r <= a and touches it only at (a, 0)."""
    a, t = sp.symbols("a t", positive=True)
    circle_x = a / 2 + (a / 2) * sp.cos(t)
    circle_y = (a / 2) * sp.sin(t)
    radius_squared = sp.simplify(circle_x ** 2 + circle_y ** 2)
    # radius_squared = (a**2/2)*(1 + cos t), so its maximum is a**2 at t = 0.
    form = sp.simplify(radius_squared - (a ** 2 / 2) * (1 + sp.cos(t)))
    assert form == 0, form
    # Numerical sweep over the disk D in polar form (drawn with a = 1).
    rng = np.random.default_rng(RNG_SEED)
    theta = rng.uniform(-np.pi / 2, np.pi / 2, SAMPLE_COUNT)
    level = rng.uniform(0.0, 1.0, SAMPLE_COUNT)
    radius = level * np.cos(theta)
    assert radius.max() <= 1.0 + 1e-12, radius.max()
    # Sweep the boundary circle r = cos(theta).
    boundary_t = np.linspace(-np.pi / 2, np.pi / 2, SAMPLE_COUNT + 1)
    boundary_r = np.cos(boundary_t)
    assert abs(boundary_r.max() - 1.0) < 1e-12
    assert abs(boundary_r.min()) < 1e-12
    print("check_containment: PASS (max r on D is 1 at (a, 0); "
          "min is 0 at the origin)")


def check_height_real() -> None:
    """Verify a**2 - r**2 >= 0 at every sampled point of the disk D."""
    rng = np.random.default_rng(RNG_SEED + 1)
    theta = rng.uniform(-np.pi / 2, np.pi / 2, SAMPLE_COUNT)
    level = rng.uniform(0.0, 1.0, SAMPLE_COUNT)
    radius = level * np.cos(theta)
    slack = 1.0 - radius ** 2
    assert slack.min() >= -1e-12, slack.min()
    print(f"check_height_real: PASS (min of a^2 - r^2 on sampled D is "
          f"{slack.min():.3e})")


def main() -> None:
    """Run every setup check."""
    check_cylinder_conversion()
    check_containment()
    check_height_real()


if __name__ == "__main__":
    main()
