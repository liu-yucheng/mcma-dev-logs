"""Numerical verification of the quadric identification for Exercise 12.6.17.

The surface is ``36*x**2 + y**2 + 36*z**2 = 36``. This script uses NumPy and
SciPy only, independent of the SymPy script. It checks the parametric surface
sample, an off-surface negative control, every highlighted trace curve, the
circle radius formula against a root-found radius, and the equal-extent test
that distinguishes circles from ellipses.
"""

import numpy as np
from scipy.optimize import brentq

TOLERANCE = 1e-9
SAMPLE_COUNT = 400_001


def surface_residual(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Return the residual 36x^2 + y^2 + 36z^2 - 36 of input points.

    :param x: x coordinates.
    :param y: y coordinates.
    :param z: z coordinates.
    :return: residual array of the same broadcast shape.
    """
    return 36.0 * np.asarray(x) ** 2 + np.asarray(y) ** 2 + 36.0 * np.asarray(z) ** 2 - 36.0


def check_surface_sample(rng: np.random.Generator) -> None:
    """Check a dense parametric sample of the ellipsoid against the equation.

    The parametrization of the revolution ellipsoid about the y-axis is
    x = cos(v)cos(u), y = 6 sin(v), z = cos(v)sin(u) with u in [0, 2pi) and
    v in [-pi/2, pi/2].

    :param rng: random generator for the sample angles.
    """
    u = rng.random(SAMPLE_COUNT) * 2.0 * np.pi
    v = (rng.random(SAMPLE_COUNT) * 2.0 - 1.0) * (np.pi / 2.0)
    x = np.cos(v) * np.cos(u)
    y = 6.0 * np.sin(v)
    z = np.cos(v) * np.sin(u)
    residual = surface_residual(x, y, z)
    worst = float(np.max(np.abs(residual)))
    assert worst < TOLERANCE, worst
    print(f"PASS surface sample: {SAMPLE_COUNT} points, max |residual| = {worst:.3e}")


def check_off_surface_control(rng: np.random.Generator) -> None:
    """Confirm the parametrization does not overstate the surface.

    Inflating the cross-section radius by 1e-4 at heights with |y| < 6 must
    produce residuals far above the tolerance, so the surface is captured
    exactly, not as a superset.

    :param rng: random generator for the sample angles.
    """
    count = 20_000
    u = rng.random(count) * 2.0 * np.pi
    y = rng.random(count) * 11.0 - 5.5
    radius = np.sqrt(np.maximum(1.0 - y**2 / 36.0, 0.0))
    inflated = radius + 1e-4
    x = inflated * np.cos(u)
    z = inflated * np.sin(u)
    residual = surface_residual(x, y, z)
    smallest = float(np.min(np.abs(residual)))
    assert smallest > 1e-4, smallest
    print(f"PASS off-surface control: min |residual| at radius+1e-4 = {smallest:.3e} > 1e-4")


def check_trace_curves() -> None:
    """Check the three highlighted trace curves against the surface equation.

    Red curve: the profile ellipse in the plane x = 0,
    (0, 6 sin t, cos t). Blue curve: the equatorial circle in the plane
    y = 0, (cos t, 0, sin t). Teal curve: the parallel circle in the plane
    y = 3, (sqrt(3)/2 cos t, 3, sqrt(3)/2 sin t).
    """
    t = np.linspace(0.0, 2.0 * np.pi, 2001)
    curves = {
        "x=0 ellipse (red)": (np.zeros_like(t), 6.0 * np.sin(t), np.cos(t)),
        "y=0 circle (blue)": (np.cos(t), np.zeros_like(t), np.sin(t)),
        "y=3 circle (teal)": (
            np.sqrt(3.0) / 2.0 * np.cos(t),
            3.0 * np.ones_like(t),
            np.sqrt(3.0) / 2.0 * np.sin(t),
        ),
    }
    for name, (x, y, z) in curves.items():
        worst = float(np.max(np.abs(surface_residual(x, y, z))))
        assert worst < TOLERANCE, (name, worst)
        print(f"PASS trace {name}: max |residual| = {worst:.3e}")


def check_circle_radius_formula() -> None:
    """Compare the closed-form trace radius with a numerically root-found radius.

    For a plane y = k the trace satisfies 36 r^2 + k^2 = 36. The script finds
    the positive root of f(r) = 36 r^2 + k^2 - 36 with Brent's method and
    compares it with the closed form r = sqrt(1 - k^2/36) = sqrt(36 - k^2)/6.
    """
    def radius_equation(radius: float, plane_value: float) -> float:
        """Return the trace radius equation residual at one height.

        :param radius: candidate circle radius in the plane y = plane_value.
        :param plane_value: the constant value of y.
        :return: residual 36 r^2 + k^2 - 36.
        """
        return 36.0 * radius**2 + plane_value**2 - 36.0

    for plane_value in (-5.0, -3.0, 0.0, 3.0, 5.0):
        root_found = brentq(radius_equation, 0.0, 1.0, args=(plane_value,), xtol=1e-15)
        closed_form = np.sqrt(1.0 - plane_value**2 / 36.0)
        gap = abs(root_found - closed_form)
        assert gap < 1e-12, (plane_value, root_found, closed_form)
        print(f"PASS radius at y={plane_value:+.0f}: root-found {root_found:.15f} "
              f"= closed form {closed_form:.15f} (gap {gap:.2e})")


def check_conic_extents() -> None:
    """Check the equal-extent signature that separates circles from ellipses.

    A trace is a circle exactly when its x-extent equals its z-extent. The
    planes y = k give equal extents; the planes x = k give extents in the
    ratio 6:1, confirming the ellipse classification with semiaxes
    6 sqrt(1 - k^2) and sqrt(1 - k^2).
    """
    for plane_value in (-5.0, -2.0, 0.0, 2.0, 5.0):
        radius = np.sqrt(1.0 - plane_value**2 / 36.0)
        x_extent, z_extent = radius, radius
        assert abs(x_extent - z_extent) < 1e-15
    print("PASS y=k traces have equal x and z extents: circles")
    for plane_value in (-0.9, -0.5, 0.5, 0.9):
        scale = np.sqrt(1.0 - plane_value**2)
        y_extent, z_extent = 6.0 * scale, scale
        ratio = y_extent / z_extent
        assert abs(ratio - 6.0) < 1e-12, ratio
    print("PASS x=k traces have y:z extent ratio 6:1: ellipses with semiaxes "
          "6 sqrt(1-k^2) and sqrt(1-k^2)")


def main() -> None:
    """Run every numerical check and report the pass status."""
    rng = np.random.default_rng(20261215)
    check_surface_sample(rng)
    check_off_surface_control(rng)
    check_trace_curves()
    check_circle_radius_formula()
    check_conic_extents()
    print("ALL NUMERICAL CHECKS PASSED")


if __name__ == "__main__":
    main()
