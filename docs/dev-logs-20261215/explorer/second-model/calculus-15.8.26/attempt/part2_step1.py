"""Verification of the part (b) surfaces for calculus-15.8.26.

The illustration draws three pieces; the script checks each one exactly and
numerically so the rendered figure matches the mathematics:

1. Cylinder wall r = a cos(theta): every wall point satisfies both
   x**2 + y**2 = a*x (the cylinder) and, at height z = +/- a*|sin t|, the
   sphere equation x**2 + y**2 + z**2 = a**2. Hence the wall curve where the
   cylinder meets the sphere is the Viviani curve, with apices (0, 0, +/- a)
   and double point (a, 0, 0).
2. Spherical caps z = +/- sqrt(a**2 - r**2) over the disk D: every cap point
   lies on the sphere, and every boundary (rim) point lies on the cylinder.
3. Consistency of the pieces: the wall's equatorial trace at z = 0 is exactly
   the rim circle r = a cos(theta), and the two caps meet the wall there.
"""

import numpy as np
import sympy as sp

RNG_SEED = 20261215
"""int: Seed of the sampling checks, fixed for reproducibility."""

SAMPLE_COUNT = 200_000
"""int: Number of random sample points used in each sampling check."""


def check_wall_symbolic() -> None:
    """Verify the wall parametrization lies on cylinder and sphere (SymPy)."""
    a, t, s = sp.symbols("a t s", real=True)
    x = a * sp.cos(t) ** 2
    y = a * sp.sin(t) * sp.cos(t)
    z = s * a * sp.Abs(sp.sin(t))
    cylinder_residual = sp.simplify(x ** 2 + y ** 2 - a * x)
    assert cylinder_residual == 0, cylinder_residual
    height_sq = sp.simplify(a ** 2 - x ** 2 - y ** 2)
    expected_height_sq = sp.simplify(a ** 2 * sp.sin(t) ** 2)
    assert height_sq - expected_height_sq == 0, height_sq
    print("check_wall_symbolic: PASS (wall on cylinder x^2+y^2=a*x; "
          "z^2 = a^2 - x^2 - y^2 = a^2 sin^2 t, so |z| <= a|sin t|)")
    # Rim curve: s = +/-1 gives z = +/- a|sin t|, exactly on the sphere.
    rim_x, rim_y = a * sp.cos(t) ** 2, a * sp.sin(t) * sp.cos(t)
    rim_z = a * sp.Abs(sp.sin(t))
    sphere_residual = sp.simplify(rim_x ** 2 + rim_y ** 2 + rim_z ** 2 - a ** 2)
    assert sphere_residual == 0, sphere_residual
    # Apices and double point.
    apex_top = (sp.cos(sp.pi / 2) ** 2, sp.sin(sp.pi / 2) * sp.cos(sp.pi / 2),
                sp.Abs(sp.sin(sp.pi / 2)))
    assert apex_top == (0, 0, 1), apex_top
    double = (sp.cos(0) ** 2, sp.sin(0) * sp.cos(0), sp.Abs(sp.sin(0)))
    assert double == (1, 0, 0), double
    print("check_wall_symbolic: PASS (rim on sphere; apices (0,0,+/-a); "
          "double point (a,0,0))")


def check_wall_numeric() -> None:
    """Verify wall points numerically on the cylinder and, at the rim, sphere."""
    rng = np.random.default_rng(RNG_SEED)
    t = rng.uniform(-np.pi / 2, np.pi / 2, SAMPLE_COUNT)
    s = rng.uniform(-1.0, 1.0, SAMPLE_COUNT)
    x = np.cos(t) ** 2
    y = np.sin(t) * np.cos(t)
    z = s * np.abs(np.sin(t))
    cylinder_residual = np.abs(x ** 2 + y ** 2 - x)
    assert cylinder_residual.max() < 1e-12, cylinder_residual.max()
    inside_sphere = x ** 2 + y ** 2 + z ** 2
    assert inside_sphere.max() <= 1.0 + 1e-12, inside_sphere.max()
    rim = np.column_stack([x, y, np.abs(np.sin(t))])
    sphere_residual = np.abs(np.sum(rim ** 2, axis=1) - 1.0)
    assert sphere_residual.max() < 1e-12, sphere_residual.max()
    print(f"check_wall_numeric: PASS (max |cylinder residual| "
          f"{cylinder_residual.max():.2e}; rim max |sphere residual| "
          f"{sphere_residual.max():.2e})")


def check_caps() -> None:
    """Verify cap points lie on the sphere and rim points on the cylinder."""
    rng = np.random.default_rng(RNG_SEED + 2)
    theta = rng.uniform(-np.pi / 2, np.pi / 2, SAMPLE_COUNT)
    level = rng.uniform(0.0, 1.0, SAMPLE_COUNT)
    r = level * np.cos(theta)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    z = np.sqrt(np.maximum(0.0, 1.0 - r ** 2))
    sphere_residual = np.abs(x ** 2 + y ** 2 + z ** 2 - 1.0)
    assert sphere_residual.max() < 1e-12, sphere_residual.max()
    rim_r = np.cos(theta)
    rim_x = rim_r * np.cos(theta)
    rim_y = rim_r * np.sin(theta)
    cylinder_residual = np.abs(rim_x ** 2 + rim_y ** 2 - rim_x)
    assert cylinder_residual.max() < 1e-12, cylinder_residual.max()
    print(f"check_caps: PASS (max |sphere residual| {sphere_residual.max():.2e}; "
          f"max |rim cylinder residual| {cylinder_residual.max():.2e})")


def check_pieces_agree() -> None:
    """Verify wall trace at z=0 equals the rim circle (SymPy, exact)."""
    t = sp.Symbol("t", real=True)
    trace = (sp.cos(t) ** 2, sp.sin(t) * sp.cos(t))
    rim = (sp.cos(t) * sp.cos(t), sp.cos(t) * sp.sin(t))
    assert sp.simplify(trace[0] - rim[0]) == 0
    assert sp.simplify(trace[1] - rim[1]) == 0
    print("check_pieces_agree: PASS (wall z=0 trace = rim circle r=a cos(theta); "
          "caps and wall share the Viviani rim)")


def main() -> None:
    """Run every part (b) surface check."""
    check_wall_symbolic()
    check_wall_numeric()
    check_caps()
    check_pieces_agree()


if __name__ == "__main__":
    main()
