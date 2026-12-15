"""Verify the mass of the solid E with SymPy and two numerical checks.

The solid is E = {0 <= y <= 3, 0 <= z <= sqrt(9 - y^2), 0 <= x <= y/3}
with density rho = x^2 + y^2.  The expected exact mass is 56/5.
"""

import numpy as np
import sympy as sp
from scipy.integrate import tplquad

X, Y, Z = sp.symbols("x y z", real=True, nonnegative=True)
RHO = X**2 + Y**2


def exact_mass() -> sp.Expr:
    """Return the exact SymPy mass and print the intermediate forms."""
    inner = sp.integrate(RHO, (X, 0, Y / 3))
    inner_simplified = sp.simplify(inner)
    print("inner x-integral  int_0^{y/3} (x^2+y^2) dx =", inner_simplified)
    reduced = sp.integrate(inner * sp.sqrt(9 - Y**2), (Y, 0, 3))
    reduced_simplified = sp.simplify(reduced)
    print("reduced 1D integral (28/81) int y^3 sqrt(9-y^2) dy =", reduced_simplified)
    direct = sp.integrate(
        RHO, (X, 0, Y / 3), (Z, 0, sp.sqrt(9 - Y**2)), (Y, 0, 3)
    )
    direct_simplified = sp.simplify(direct)
    print("direct triple integral =", direct_simplified, "=", sp.N(direct_simplified, 12))
    substitution = sp.integrate(Y**3 * sp.sqrt(9 - Y**2), (Y, 0, 3))
    print("int_0^3 y^3 sqrt(9-y^2) dy =", sp.simplify(substitution))
    return direct_simplified


def numerical_mass() -> float:
    """Return the mass from scipy tplquad with the same bounds."""
    integrand = lambda x_inner, z_mid, y_outer: x_inner**2 + y_outer**2
    value, error = tplquad(
        integrand,
        0.0, 3.0,
        lambda y_outer: 0.0,
        lambda y_outer: np.sqrt(9.0 - y_outer**2),
        lambda y_outer, z_mid: 0.0,
        lambda y_outer, z_mid: y_outer / 3.0,
    )
    print(f"scipy tplquad mass = {value:.9f} (estimated abs error {error:.2e})")
    return value


def monte_carlo_mass(samples: int = 4_000_000, seed: int = 20261215) -> float:
    """Estimate the mass with a seeded Monte Carlo hit-or-miss sampling."""
    rng = np.random.default_rng(seed)
    box = np.column_stack(
        [rng.uniform(0.0, 1.0, samples), rng.uniform(0.0, 3.0, samples),
         rng.uniform(0.0, 3.0, samples)]
    )
    inside = (
        (box[:, 0] <= box[:, 1] / 3.0)
        & (box[:, 1] ** 2 + box[:, 2] ** 2 <= 9.0)
    )
    density = box[:, 0] ** 2 + box[:, 1] ** 2
    box_volume = 9.0
    # Hit-or-miss estimator: mean of rho * indicator over ALL box points.
    weighted = np.where(inside, density, 0.0)
    estimate = box_volume * weighted.mean()
    standard_error = box_volume * weighted.std() / np.sqrt(samples)
    print(
        f"Monte Carlo mass   = {estimate:.5f} +/- {standard_error:.5f} "
        f"({inside.sum()} of {samples} box points inside E)"
    )
    return estimate


def main() -> None:
    """Run every check and compare against the exact value 56/5."""
    exact = exact_mass()
    expected = sp.Rational(56, 5)
    assert sp.simplify(exact - expected) == 0, "SymPy mass disagrees with 56/5"
    numeric = numerical_mass()
    assert abs(numeric - 11.2) < 1e-6, "tplquad mass disagrees with 56/5"
    monte = monte_carlo_mass()
    assert abs(monte - 11.2) < 0.05, "Monte Carlo mass disagrees with 56/5"
    print("mass checks agree: 56/5 = 11.200")


if __name__ == "__main__":
    main()
