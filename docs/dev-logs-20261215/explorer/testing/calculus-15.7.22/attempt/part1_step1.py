"""Verify the volume enclosed by x^2 + z^2 = 4, y = -1, and y + z = 4.

The solid E has the bounds -1 <= y <= 4 - z over the disk x^2 + z^2 <= 4.
The script uses exact symbolic integration and an independent numerical check.
"""

import mpmath as mp
import sympy as sp


def main() -> None:
    """Compute the volume exactly and numerically, then check both results."""
    x, y, z, r, theta = sp.symbols("x y z r theta", real=True)
    exact = sp.integrate(
        sp.integrate(
            sp.integrate(1, (y, -1, 4 - z)),
            (x, -sp.sqrt(4 - z**2), sp.sqrt(4 - z**2)),
        ),
        (z, -2, 2),
    )
    polar = sp.integrate(
        sp.integrate((5 - r * sp.sin(theta)) * r, (r, 0, 2)),
        (theta, 0, 2 * sp.pi),
    )
    print("exact =", sp.simplify(exact))
    print("polar =", sp.simplify(polar))
    assert sp.simplify(exact - 20 * sp.pi) == 0
    assert sp.simplify(polar - 20 * sp.pi) == 0

    numeric = mp.quad(lambda zz: (5 - zz) * 2 * mp.sqrt(4 - zz**2), [-2, 2])
    print("numeric =", numeric)
    assert abs(numeric - 20 * mp.pi) < 1e-12
    print("All exact and numerical checks passed.")


if __name__ == "__main__":
    main()
