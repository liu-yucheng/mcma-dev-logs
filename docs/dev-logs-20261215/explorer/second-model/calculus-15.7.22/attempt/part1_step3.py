"""Confirm the volume with two independent slice computations.

Check A (slices perpendicular to y): at fixed y the solid's section in the
(x, z)-plane is {(x, z): x^2 + z^2 <= 4, z <= 4 - y}. For -1 <= y <= 2 the line
z = 4 - y clears the whole disk, so A(y) = 4*pi; for 2 <= y <= 6 the slice is
the circular segment below the line z = 4 - y with c = 4 - y, and
A(y) = 2*pi + c*sqrt(4 - c^2) + 4*arcsin(c/2).
Check B (slices perpendicular to x): at fixed x the section in (z, y) has
height (4 - z) - (-1) = 5 - z over -sqrt(4-x^2) <= z <= sqrt(4-x^2), so
A(x) = 10*sqrt(4 - x^2).
"""

import numpy as np
import scipy.integrate as spi
import sympy as sp


def segment_area(c: float) -> float:
    """Area of the disk x^2+z^2<=4 below the line z = c, for -2 <= c <= 2."""
    return float(2 * np.pi + c * np.sqrt(4.0 - c * c) + 4.0 * np.arcsin(c / 2.0))


def slice_area_y(y: float) -> float:
    """Cross-sectional area A(y) used in Check A."""
    if y <= 2.0:
        return 4.0 * np.pi
    return segment_area(4.0 - y)


def disk_slices_symbolic() -> sp.Expr:
    """V = int_(y=-1..2) 4 pi dy + int_(y=2..6) A(y) dy, evaluated exactly."""
    y, c = sp.symbols("y c", real=True)
    A_segment = 2 * sp.pi + c * sp.sqrt(4 - c**2) + 4 * sp.asin(c / 2)
    part1 = sp.integrate(4 * sp.pi, (y, -1, 2))
    part2 = sp.integrate(A_segment.subs(c, 4 - y), (y, 2, 6))
    V = sp.simplify(part1 + part2)
    print(f"disk slices: prism part = {part1}, cap part = {sp.simplify(part2)}")
    print(f"disk slices: V = {V}")
    assert sp.simplify(V - 20 * sp.pi) == 0, "slices perpendicular to y must give 20*pi"
    return V


def disk_slices_numeric() -> float:
    """Integrate the piecewise A(y) with adaptive quadrature."""
    value, error = spi.quad(slice_area_y, -1.0, 6.0, limit=200)
    reference = float(20 * np.pi)
    print(f"slices perpendicular to y (quad) = {value:.12f} (error {error:.2e}) "
          f"vs 20*pi = {reference:.12f}")
    assert abs(value - reference) < 1e-8
    return value


def parabolic_slice_area(x: float) -> float:
    """Area of the (z, y) cross-section at fixed x: integral of 5 - z over the chord."""
    a = np.sqrt(max(0.0, 4.0 - x * x))
    return 10.0 * a


def parabolic_slices_symbolic() -> sp.Expr:
    """V = int_(x=-2..2) 10*sqrt(4-x^2) dx, evaluated exactly."""
    x = sp.Symbol("x", real=True)
    V = sp.simplify(sp.integrate(10 * sp.sqrt(4 - x**2), (x, -2, 2)))
    print(f"slices perpendicular to x: V = {V}")
    assert sp.simplify(V - 20 * sp.pi) == 0, "slices perpendicular to x must give 20*pi"
    return V


def parabolic_slices_numeric() -> float:
    """Integrate A(x) = 10*sqrt(4-x^2) with adaptive quadrature."""
    value, error = spi.quad(parabolic_slice_area, -2.0, 2.0, limit=200)
    reference = float(20 * np.pi)
    print(f"slices perpendicular to x (quad) = {value:.12f} (error {error:.2e})")
    assert abs(value - reference) < 1e-9
    return value


def segment_pointwise_check() -> None:
    """Compare segment_area against a direct chord-width quadrature.

    The slice at fixed y is z <= 4 - y (below the line), so its area is the
    integral of the chord width 2*sqrt(4 - z^2) from z = -2 up to z = c.
    """
    def chord_integral(c: float) -> float:
        value, _ = spi.quad(lambda z: 2.0 * np.sqrt(4.0 - z * z), -2.0, c,
                            limit=200)
        return value

    for c in (2.0, 1.0, 0.5, 0.0, -1.0, -2.0):
        formula = segment_area(c)
        direct = chord_integral(c)
        print(f"segment_area({c:+.1f}) = {formula:.9f}, chord integral = "
              f"{direct:.9f}")
        assert abs(formula - direct) < 1e-9, "segment_area must be the below-side area"
    # y = 3 (c = 1): the slice keeps most of the disk.
    assert abs(segment_area(1.0) - 10.109631) < 1e-5
    # y = 5 (c = -1): only a small cap remains.
    assert abs(segment_area(-1.0) - 2.456739) < 1e-5


if __name__ == "__main__":
    segment_pointwise_check()
    disk_slices_symbolic()
    disk_slices_numeric()
    parabolic_slices_symbolic()
    parabolic_slices_numeric()
    print("part1_step3: all checks passed")
