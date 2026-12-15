"""Verify the moments and the center of mass of the solid E.

SymPy gives the exact moments. SciPy adaptive quadrature gives independent
numerical moments. The balance identity m * xbar = M_yz and m * zbar = M_xy
reconnects the center of mass with the moments.
"""

import sympy as sp
from scipy import integrate


def exact_moments():
    """Return the exact moments and the exact center of mass."""
    x, y, z = sp.symbols("x y z", real=True)
    density = sp.Integer(4)
    bounds = [(x, 0, 1 - z), (z, 0, 1 - y ** 2), (y, -1, 1)]
    m_yz = sp.integrate(density * x, *bounds)
    m_xz = sp.integrate(density * y, *bounds)
    m_xy = sp.integrate(density * z, *bounds)
    mass = sp.Rational(16, 5)
    center = (sp.simplify(m_yz / mass), sp.simplify(m_xz / mass),
              sp.simplify(m_xy / mass))
    return m_yz, m_xz, m_xy, center


def numerical_moments():
    """Return the three moments from SciPy adaptive quadrature.

    The projection order keeps every bound smooth, so the quadrature converges.
    """
    common = (
        -1.0, 1.0,
        lambda y: 0.0, lambda y: 1.0 - y * y,
        lambda y, z: 0.0, lambda y, z: 1.0 - z,
    )
    m_yz, _ = integrate.tplquad(lambda x, z, y: 4.0 * x, *common,
                                epsabs=1e-10, epsrel=1e-10)
    m_xz, _ = integrate.tplquad(lambda x, z, y: 4.0 * y, *common,
                                epsabs=1e-10, epsrel=1e-10)
    m_xy, _ = integrate.tplquad(lambda x, z, y: 4.0 * z, *common,
                                epsabs=1e-10, epsrel=1e-10)
    return float(m_yz), float(m_xz), float(m_xy)


def main():
    """Run every check and print one verdict per check."""
    m_yz, m_xz, m_xy, center = exact_moments()
    print("exact M_yz =", m_yz, " M_xz =", m_xz, " M_xy =", m_xy)
    assert m_yz == sp.Rational(8, 7), m_yz
    assert m_xz == 0, m_xz
    assert m_xy == sp.Rational(32, 35), m_xy
    assert center == (sp.Rational(5, 14), sp.Integer(0), sp.Rational(2, 7)), center
    print("exact center of mass:", center)
    n_yz, n_xz, n_xy = numerical_moments()
    print(f"numeric M_yz = {n_yz:.12f}")
    print(f"numeric M_xz = {n_xz:.3e}")
    print(f"numeric M_xy = {n_xy:.12f}")
    assert abs(n_yz - 8.0 / 7.0) < 1e-8, n_yz
    assert abs(n_xz) < 1e-8, n_xz
    assert abs(n_xy - 32.0 / 35.0) < 1e-8, n_xy
    # Balance identity: the mass times each coordinate must reproduce the moment.
    mass = 16.0 / 5.0
    assert abs(mass * (5.0 / 14.0) - n_yz) < 1e-8
    assert abs(mass * 0.0 - n_xz) < 1e-8
    assert abs(mass * (2.0 / 7.0) - n_xy) < 1e-8
    print("PASS: moments and center agree, (xbar, ybar, zbar) = (5/14, 0, 2/7)")


if __name__ == "__main__":
    main()
