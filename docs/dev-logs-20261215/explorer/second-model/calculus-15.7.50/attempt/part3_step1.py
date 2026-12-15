"""Verify the moment of inertia of E about the z-axis.

The distance squared from the z-axis is x^2 + y^2, so
I_z = int_E (x^2 + y^2) rho dV = int_E (x^2 + y^2)^2 dV.
Expected exact value: 10464/175 = 59.794285...
"""

import numpy as np
import sympy as sp
from scipy.integrate import tplquad

X, Y, Z = sp.symbols("x y z", real=True, nonnegative=True)
RHO = X**2 + Y**2


def exact_inertia() -> sp.Expr:
    """Return the exact SymPy moment of inertia about the z-axis."""
    inner = sp.integrate((X**2 + Y**2) ** 2, (X, 0, Y / 3))
    inner_simplified = sp.simplify(inner)
    print("inner x-integral of (x^2+y^2)^2 =", inner_simplified)
    direct = sp.integrate(
        (X**2 + Y**2) ** 2,
        (X, 0, Y / 3), (Z, 0, sp.sqrt(9 - Y**2)), (Y, 0, 3),
    )
    direct_simplified = sp.simplify(direct)
    print("direct triple integral =", direct_simplified,
          "=", sp.N(direct_simplified, 12))
    substitution = sp.integrate(Y**5 * sp.sqrt(9 - Y**2), (Y, 0, 3),
                                meijerg=False)
    print("int_0^3 y^5 sqrt(9-y^2) dy =", sp.simplify(substitution))
    wallis = sp.integrate(sp.sin(sp.Symbol("t", positive=True)) ** 5 *
                          sp.cos(sp.Symbol("t", positive=True)) ** 2,
                          (sp.Symbol("t", positive=True), 0, sp.pi / 2))
    print("int_0^{pi/2} sin^5 t cos^2 t dt =", sp.simplify(wallis))
    return direct_simplified


def numerical_inertia() -> float:
    """Return I_z from scipy tplquad with the same bounds."""
    value, error = tplquad(
        lambda x_inner, z_mid, y_outer:
            (x_inner**2 + y_outer**2) ** 2,
        0.0, 3.0,
        lambda y_outer: 0.0,
        lambda y_outer: np.sqrt(9.0 - y_outer**2),
        lambda y_outer, z_mid: 0.0,
        lambda y_outer, z_mid: y_outer / 3.0,
    )
    print(f"scipy tplquad I_z = {value:.9f} (estimated abs error {error:.2e})")
    return value


def monte_carlo_inertia(samples: int = 4_000_000, seed: int = 715) -> float:
    """Estimate I_z with seeded hit-or-miss sampling."""
    rng = np.random.default_rng(seed)
    box = np.column_stack(
        [rng.uniform(0.0, 1.0, samples), rng.uniform(0.0, 3.0, samples),
         rng.uniform(0.0, 3.0, samples)]
    )
    inside = (
        (box[:, 0] <= box[:, 1] / 3.0)
        & (box[:, 1] ** 2 + box[:, 2] ** 2 <= 9.0)
    )
    integrand = (box[:, 0] ** 2 + box[:, 1] ** 2) ** 2
    weighted = np.where(inside, integrand, 0.0)
    estimate = 9.0 * weighted.mean()
    standard_error = 9.0 * weighted.std() / np.sqrt(samples)
    print(f"Monte Carlo I_z   = {estimate:.4f} +/- {standard_error:.4f}")
    return estimate


def main() -> None:
    """Run every check and compare against the exact value 10464/175."""
    exact = exact_inertia()
    expected = sp.Rational(10464, 175)
    assert sp.simplify(exact - expected) == 0, "SymPy I_z disagrees"
    numeric = numerical_inertia()
    assert abs(numeric - float(expected.evalf())) < 1e-6, "tplquad I_z disagrees"
    monte = monte_carlo_inertia()
    assert abs(monte - float(expected.evalf())) < 0.4, "Monte Carlo I_z off"
    print(f"I_z checks agree: 10464/175 = {float(expected.evalf()):.6f} "
          f"-> {float(expected.evalf()):.3f}")


if __name__ == "__main__":
    main()
