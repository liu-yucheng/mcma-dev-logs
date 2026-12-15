"""Independent numerical re-evaluation for part (b).

The script re-evaluates the reduced integral (1-y) sqrt(1-y^2) with three
numerical schemes and compares each with the exact value pi/4 - 1/3.
The trapezoid scheme applies the substitution y = sin(theta), which turns the
integrand into the smooth function (1 - sin(theta)) cos^2(theta) and removes
the square-root endpoint singularity at y = 1.
"""

import math

import mpmath
import numpy as np
from scipy.integrate import quad

EXACT = math.pi / 4.0 - 1.0 / 3.0


def integrand(y: float) -> float:
    """Return (1 - y) sqrt(1 - y^2), the reduced integrand of part (b)."""
    return (1.0 - y) * math.sqrt(max(0.0, 1.0 - y * y))


def main() -> None:
    """Run the three numerical schemes and compare with the exact value."""
    print(f"exact volume pi/4 - 1/3 = {EXACT:.17g}")

    quad_value, quad_error = quad(integrand, 0.0, 1.0, epsabs=1e-12, limit=200)
    print(f"scipy.quad             = {quad_value:.17g} (error {quad_error:.2e})")
    assert abs(quad_value - EXACT) < 1e-9, "scipy.quad differs from the exact value"
    print("scipy.quad agrees with the exact volume within 1e-9: OK")

    grid = np.linspace(0.0, math.pi / 2.0, 20_001)
    transformed = (1.0 - np.sin(grid)) * np.cos(grid) ** 2
    trapezoid_value = float(np.trapezoid(transformed, grid))
    print(f"trapezoid after y=sin(theta), 20001 nodes = {trapezoid_value:.17g}")
    assert abs(trapezoid_value - EXACT) < 1e-9, "trapezoid differs from the exact value"
    print("trapezoid agrees with the exact volume within 1e-9: OK")

    mpmath.mp.dps = 50
    mpmath_value = mpmath.quad(
        lambda node: (1 - node) * mpmath.sqrt(1 - node * node), [0, 1]
    )
    mpmath_exact = mpmath.pi / 4 - mpmath.mpf(1) / 3
    print(f"mpmath, 50 digits      = {mpmath.nstr(mpmath_value, 20)}")
    print(f"exact at 50 digits     = {mpmath.nstr(mpmath_exact, 20)}")
    tolerance = mpmath.mpf(10) ** (-45)
    assert abs(mpmath_value - mpmath_exact) < tolerance, "mpmath differs at 50 digits"
    print("mpmath matches the exact volume to 45 digits: OK")
    print("all part (b) numerical checks passed")


if __name__ == "__main__":
    main()
