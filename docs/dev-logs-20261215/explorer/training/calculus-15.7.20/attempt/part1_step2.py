"""Evaluate the volume with SymPy and with independent SciPy quadrature rules."""

import numpy as np
import sympy as sp
from scipy.integrate import nquad, quad


def main():
    """Check the exact value 16*pi against a numerical triple integral and a slice integral."""
    radius = sp.symbols("radius", nonnegative=True)
    angle = sp.symbols("angle", real=True)
    polar_integrand = (8 - 2 * radius**2) * radius
    exact_polar = sp.integrate(
        sp.integrate(polar_integrand, (radius, 0, 2)), (angle, 0, 2 * sp.pi)
    )

    height = sp.symbols("height", real=True)
    exact_slices = sp.pi * (
        sp.integrate(height, (height, 0, 4))
        + sp.integrate(8 - height, (height, 4, 8))
    )

    print("exact volume from polar coordinates:", exact_polar)
    print("exact volume from horizontal slices:", exact_slices)
    assert sp.simplify(exact_polar - 16 * sp.pi) == 0
    assert sp.simplify(exact_slices - 16 * sp.pi) == 0
    assert sp.simplify(exact_polar - exact_slices) == 0

    def unit_integrand(y, x, z):
        """Return one for the volume integral in the order y, z, x."""
        return 1.0

    numerical_triple, triple_error = nquad(
        unit_integrand,
        [
            lambda x, z: (x * x + z * z, 8 - x * x - z * z),
            lambda x: (
                -np.sqrt(max(0.0, 4.0 - x * x)),
                np.sqrt(max(0.0, 4.0 - x * x)),
            ),
            (-2.0, 2.0),
        ],
        opts={"epsabs": 1e-10, "epsrel": 1e-10},
    )

    first_half, first_error = quad(
        lambda y: np.pi * y, 0.0, 4.0, epsabs=1e-12, epsrel=1e-12
    )
    second_half, second_error = quad(
        lambda y: np.pi * (8.0 - y), 4.0, 8.0, epsabs=1e-12, epsrel=1e-12
    )
    numerical_slices = first_half + second_half

    expected = float(16 * sp.pi)
    print("numerical triple integral:", numerical_triple)
    print("triple integral estimated error:", triple_error)
    print("numerical horizontal-slice integral:", numerical_slices)
    print("slice integral estimated error:", first_error + second_error)
    print("expected value:", expected)
    print("absolute error, triple integral:", abs(numerical_triple - expected))
    print("absolute error, slice integral:", abs(numerical_slices - expected))

    assert abs(numerical_triple - expected) < 1e-7
    assert abs(numerical_slices - expected) < 1e-9
    print("Checked: the volume is 16*pi.")


if __name__ == "__main__":
    main()
