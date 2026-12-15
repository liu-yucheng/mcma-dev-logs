"""Verify the description of the solid and compute its mass.

The exact mass comes from SymPy in two independent integration orders.
The numerical mass comes from SciPy adaptive quadrature and from a
fixed-seed Monte Carlo estimate over the bounding box.
"""

import numpy as np
import sympy as sp
from scipy import integrate


def exact_mass_two_orders():
    """Return the exact mass from two independent SymPy iterated integrals."""
    x, y, z = sp.symbols("x y z", real=True)
    # Order dx dz dy over the parabolic projection D on the yz-plane.
    inner = sp.integrate(sp.Integer(1), (x, 0, 1 - z))
    middle = sp.simplify(sp.integrate(inner, (z, 0, 1 - y ** 2)))
    mass_first = sp.integrate(sp.Rational(4) * middle, (y, -1, 1))
    # Order dz dx dy over the square projection, split at x = y^2.
    piece = sp.simplify(
        sp.integrate(1 - y ** 2, (x, 0, y ** 2)) + sp.integrate(1 - x, (x, y ** 2, 1))
    )
    mass_second = sp.integrate(sp.Rational(4) * piece, (y, -1, 1))
    return mass_first, mass_second, middle, piece


def numerical_mass():
    """Return the mass from SciPy adaptive quadrature and Monte Carlo."""
    # Smooth projection order: bounds are smooth, so the quadrature converges tightly.
    quad, _ = integrate.tplquad(
        lambda x, z, y: 4.0,
        -1.0, 1.0,
        lambda y: 0.0, lambda y: 1.0 - y * y,
        lambda y, z: 0.0, lambda y, z: 1.0 - z,
        epsabs=1e-11, epsrel=1e-11,
    )
    # Kinked square order: min(1 - y^2, 1 - x) has a corner, so only 1e-5 is fair.
    quad_kinked, _ = integrate.tplquad(
        lambda z, y, x: 4.0,
        0.0, 1.0,
        lambda x: -1.0, lambda x: 1.0,
        lambda x, y: 0.0, lambda x, y: min(1.0 - y * y, 1.0 - x),
        epsabs=1e-6, epsrel=1e-6,
    )
    rng = np.random.default_rng(20261215)
    count = 4_000_000
    px = rng.random(count)
    py = rng.uniform(-1.0, 1.0, count)
    pz = rng.random(count)
    inside = (pz <= 1.0 - py ** 2) & (px <= 1.0 - pz)
    volume_box = 2.0
    monte_carlo_mass = 4.0 * volume_box * np.count_nonzero(inside) / count
    return float(quad), float(quad_kinked), float(monte_carlo_mass)


def main():
    """Run every check and print one verdict per check."""
    mass_first, mass_second, middle, piece = exact_mass_two_orders()
    y = sp.symbols("y", real=True)
    print("middle z-integral simplified:", middle)
    print("top-height piece simplified:", piece)
    assert sp.simplify(middle - (1 - y ** 4) / 2) == 0, middle
    assert sp.simplify(piece - (1 - y ** 4) / 2) == 0, piece
    assert mass_first == sp.Rational(16, 5), mass_first
    assert mass_second == sp.Rational(16, 5), mass_second
    print("exact mass (order dx dz dy):", mass_first)
    print("exact mass (order dz dx dy):", mass_second)
    quad, quad_kinked, monte = numerical_mass()
    print(f"SciPy adaptive quadrature mass (smooth order): {quad:.12f}")
    print(f"SciPy adaptive quadrature mass (kinked order):  {quad_kinked:.9f}")
    print(f"Monte Carlo mass (4e6 samples): {monte:.6f}")
    assert abs(quad - 3.2) < 1e-8, quad
    assert abs(quad_kinked - 3.2) < 1e-4, quad_kinked
    assert abs(monte - 3.2) < 0.01, monte
    print("PASS: all mass checks agree, m = 16/5 = 3.2")


if __name__ == "__main__":
    main()
