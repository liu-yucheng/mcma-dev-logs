"""Symbolic and numerical verification for Exercise 15.7.18.

The solid E lies in the first octant and is bounded by the cylinder
y^2 + z^2 = 9 and the planes x = 0, y = 3x, and z = 0.  The hand value of
the triple integral is 27/8.  This script confirms the value with three
exact SymPy iterated orders, an adaptive SciPy quadrature, a Gauss-Legendre
quadrature of the reduced one-dimensional integral, and a seeded Monte
Carlo estimate over the bounding box.  It also checks the boundary
vertices of the projection and the volume and mean-value side results.
"""

import numpy as np
import sympy as sp
from scipy import integrate

X, Y, Z = sp.symbols("x y z")

TARGET = sp.Rational(27, 8)


def exact_value(order_name):
    """Return the exact SymPy integral for one named iterated order."""
    if order_name == "dz_dx_dy":
        value = sp.integrate(Z, (Z, 0, sp.sqrt(9 - Y**2)), (X, 0, Y / 3), (Y, 0, 3))
    elif order_name == "dz_dy_dx":
        value = sp.integrate(Z, (Z, 0, sp.sqrt(9 - Y**2)), (Y, 3 * X, 3), (X, 0, 1))
    elif order_name == "dy_dz_dx":
        value = sp.integrate(Z, (Y, 3 * X, sp.sqrt(9 - Z**2)),
                             (Z, 0, sp.sqrt(9 - 9 * X**2)), (X, 0, 1))
    else:
        raise ValueError("unknown order: %s" % order_name)
    return sp.simplify(value)


def exact_side_results():
    """Return the exact volume of E and the exact mean value of z on E."""
    volume = sp.integrate(1, (Z, 0, sp.sqrt(9 - Y**2)), (X, 0, Y / 3), (Y, 0, 3))
    mean_z = sp.simplify(TARGET / volume)
    return sp.simplify(volume), mean_z


def scipy_adaptive():
    """Return the adaptive quadrature value of the triple integral."""
    value, error = integrate.tplquad(
        lambda zv, mv, ov: zv,
        0.0, 3.0,
        lambda ov: 0.0,
        lambda ov: ov / 3.0,
        lambda ov, mv: 0.0,
        lambda ov, mv: np.sqrt(9.0 - ov * ov),
    )
    return value, error


def gauss_legendre_reduced():
    """Return the 48-node Gauss-Legendre value of the reduced integral."""
    nodes, weights = np.polynomial.legendre.leggauss(48)
    nodes = 1.5 * (nodes + 1.0)
    weights = 1.5 * weights
    values = nodes * (9.0 - nodes**2) / 6.0
    return float(np.sum(weights * values))


def monte_carlo(sample_count=4_000_000):
    """Return a seeded Monte Carlo estimate of the integral over the bounding box."""
    rng = np.random.default_rng(20261215)
    xs = rng.uniform(0.0, 1.0, sample_count)
    ys = rng.uniform(0.0, 3.0, sample_count)
    zs = rng.uniform(0.0, 3.0, sample_count)
    inside = (ys * ys + zs * zs <= 9.0) & (xs <= ys / 3.0)
    box_volume = 9.0
    integrand = zs * inside
    estimate = box_volume * float(np.mean(integrand))
    stderr = box_volume * float(np.std(integrand)) / np.sqrt(sample_count)
    inside_fraction = float(np.mean(inside))
    return estimate, stderr, inside_fraction


def check_vertices():
    """Verify that the three decisive vertices lie on their bounding surfaces."""
    vertices = {
        "(1, 3, 0)": (1.0, 3.0, 0.0),
        "(0, 3, 0)": (0.0, 3.0, 0.0),
        "(0, 0, 3)": (0.0, 0.0, 3.0),
    }
    for name, (vx, vy, vz) in vertices.items():
        cylinder_residual = vy * vy + vz * vz - 9.0
        assert abs(cylinder_residual) < 1e-12, (name, cylinder_residual)
    assert abs(3.0 * 1.0 - 3.0) < 1e-12, "vertex (1, 3, 0) fails y = 3x"
    assert abs(0.0 - 0.0) < 1e-12, "vertex (0, 3, 0) fails x = 0"
    assert abs(0.0 - 0.0) < 1e-12, "vertex (0, 0, 3) fails x = 0"
    return True


def main():
    """Run every check and print a pass or fail summary."""
    print("hand target =", TARGET, "=", float(TARGET))

    for name in ("dz_dx_dy", "dz_dy_dx", "dy_dz_dx"):
        value = exact_value(name)
        matches = sp.simplify(value - TARGET) == 0
        print("SymPy order %-9s = %s -> %s" % (name, value, "PASS" if matches else "FAIL"))
        assert matches

    volume, mean_z = exact_side_results()
    print("SymPy volume of E =", volume, "(expect 3) ->",
          "PASS" if volume == 3 else "FAIL")
    assert volume == 3
    print("SymPy mean of z on E =", mean_z, "(expect 9/8) ->",
          "PASS" if mean_z == sp.Rational(9, 8) else "FAIL")
    assert mean_z == sp.Rational(9, 8)

    adaptive, error = scipy_adaptive()
    adaptive_ok = abs(adaptive - 3.375) < 1e-7
    print("SciPy tplquad = %.12f (est. error %.2e) -> %s"
          % (adaptive, error, "PASS" if adaptive_ok else "FAIL"))
    assert adaptive_ok

    reduced = gauss_legendre_reduced()
    reduced_ok = abs(reduced - 3.375) < 1e-10
    print("Gauss-Legendre reduced integral = %.12f -> %s"
          % (reduced, "PASS" if reduced_ok else "FAIL"))
    assert reduced_ok

    estimate, stderr, fraction = monte_carlo()
    estimate_ok = abs(estimate - 3.375) < 4.0 * stderr + 1e-9
    print("Monte Carlo (4e6 points) = %.4f +/- %.4f -> %s"
          % (estimate, stderr, "PASS" if estimate_ok else "FAIL"))
    print("Monte Carlo inside fraction = %.5f (expect about 1/3 = 0.33333)" % fraction)
    assert estimate_ok
    assert abs(fraction - 1.0 / 3.0) < 0.01

    assert check_vertices()
    print("Boundary vertex checks -> PASS")
    print("ALL CHECKS PASSED: integral = 27/8 = 3.375")


if __name__ == "__main__":
    main()
