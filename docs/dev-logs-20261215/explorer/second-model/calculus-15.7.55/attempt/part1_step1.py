"""Verification for part (a): the region that maximizes the triple integral.

The script checks three independent facts.

1. Symbolic: the set where the integrand is nonnegative is exactly the solid ellipsoid
   x^2 + 2*y^2 + 3*z^2 <= 1, in standard form with semiaxes 1, 1/sqrt(2), 1/sqrt(3).
2. Numerical: Monte Carlo sampling confirms the sign structure of the integrand, and
   confirms with common random numbers that each tested strictly larger region scores a
   strictly smaller integral.
3. Symbolic and numerical: among the one-parameter family of scaled ellipsoids
   E_s = {x^2 + 2*y^2 + 3*z^2 <= s^2}, the integral is maximized exactly at s = 1.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)
F = 1 - X**2 - 2 * Y**2 - 3 * Z**2
SEMIAXES = (sp.Integer(1), 1 / sp.sqrt(2), 1 / sp.sqrt(3))


def check_region_characterization() -> None:
    """Verify symbolically that f >= 0 is the solid ellipsoid with the stated semiaxes."""
    quadratic = X**2 + 2 * Y**2 + 3 * Z**2
    assert sp.simplify(F + quadratic) == 1, "f >= 0 must be equivalent to quadratic <= 1"
    a, b, c = SEMIAXES
    standard = X**2 / a**2 + Y**2 / b**2 + Z**2 / c**2
    assert sp.simplify(quadratic - standard) == 0, "boundary is not the standard ellipsoid"
    print("[ok] f >= 0  <=>  x^2 + 2*y^2 + 3*z^2 <= 1  (ellipsoid, semiaxes 1, 1/sqrt2, 1/sqrt3)")


def check_sign_structure(samples: int = 400_000, seed: int = 20261215) -> None:
    """Check by Monte Carlo that interior points give f >= 0 and exterior points give f < 0."""
    rng = np.random.default_rng(seed)
    box_low = np.array([-1.0, -1 / np.sqrt(2.0), -1 / np.sqrt(3.0)])
    box_high = -box_low
    pts = rng.uniform(box_low, box_high, size=(samples, 3))
    inside = pts[:, 0] ** 2 + 2 * pts[:, 1] ** 2 + 3 * pts[:, 2] ** 2 <= 1.0
    f_vals = 1 - pts[:, 0] ** 2 - 2 * pts[:, 1] ** 2 - 3 * pts[:, 2] ** 2
    assert np.all(f_vals[inside] >= -1e-12), "an interior point has f < 0"
    assert np.all(f_vals[~inside] <= 1e-12), "an exterior point has f > 0"
    print(f"[ok] sign structure on {samples} box samples: interior f >= 0, exterior f <= 0")


def monte_carlo_integral(predicate, box_low, box_high, pts) -> float:
    """Estimate the integral of f over a region by evaluating a fixed proposal sample.

    Args:
        predicate: boolean function marking membership of an (n, 3) points array.
        box_low: lower corner of the proposal box that produced the points.
        box_high: upper corner of the proposal box that produced the points.
        pts: the (n, 3) array of proposal points.

    Returns:
        The Monte Carlo estimate of the integral of f over the region.
    """
    mask = predicate(pts)
    f_vals = 1 - pts[:, 0] ** 2 - 2 * pts[:, 1] ** 2 - 3 * pts[:, 2] ** 2
    box_volume = float(np.prod(np.asarray(box_high) - np.asarray(box_low)))
    return box_volume * float(np.mean(np.where(mask, f_vals, 0.0)))


def check_optimality_against_larger_regions(samples: int = 3_000_000) -> None:
    """Confirm with common random numbers that larger test regions score smaller integrals."""
    rng = np.random.default_rng(77)
    box_low, box_high = np.full(3, -1.25), np.full(3, 1.25)
    pts = rng.uniform(box_low, box_high, size=(samples, 3))
    quad = pts[:, 0] ** 2 + 2 * pts[:, 1] ** 2 + 3 * pts[:, 2] ** 2
    regions = {
        "E (ellipsoid, s=1)": quad <= 1.0,
        "unit ball (contains E)": np.sum(pts**2, axis=1) <= 1.0,
        "scaled ellipsoid E_1.2": quad <= 1.2**2,
    }
    # Over the unit ball the coordinate second moments are each 4*pi/15, so the integral of
    # f there is 4*pi/3 - 6*(4*pi/15) = -4*pi/15: the added shell carries negative mass.
    exact = {
        "E (ellipsoid, s=1)": 8 * np.pi / (15 * np.sqrt(6.0)),
        "unit ball (contains E)": -4 * np.pi / 15.0,
    }
    estimates = {}
    for name, mask in regions.items():
        estimates[name] = monte_carlo_integral(lambda p, m=mask: m, box_low, box_high, pts)
        shown = exact.get(name)
        tail = f"   exact {shown:.6f}" if shown is not None else ""
        print(f"     MC integral over {name:26s}: {estimates[name]:.6f}{tail}")
    base = estimates["E (ellipsoid, s=1)"]
    for name, value in estimates.items():
        if name != "E (ellipsoid, s=1)":
            assert base > value, f"region {name} does not score below E"
    assert abs(base - exact["E (ellipsoid, s=1)"]) < 0.1
    print("[ok] every tested strictly larger region gives a smaller integral")


def check_scaled_family() -> None:
    """Show that on E_s the integral is (4*pi/sqrt(6))*(s^3/3 - s^5/5), maximized at s = 1."""
    s = sp.symbols("s", positive=True)
    rho = sp.symbols("rho", nonnegative=True)
    # x = s*u, y = s*v/sqrt2, z = s*w/sqrt3 maps E_s to the unit ball with Jacobian s^3/sqrt6,
    # and the integrand becomes 1 - s^2*rho^2 in the ball radius rho.
    ball_value = 4 * sp.pi * sp.integrate((1 - s**2 * rho**2) * rho**2, (rho, 0, 1))
    i_of_s = sp.simplify((s**3 / sp.sqrt(6)) * ball_value)
    reference = 4 * sp.pi / sp.sqrt(6) * (s**3 / 3 - s**5 / 5)
    assert sp.simplify(i_of_s - reference) == 0, f"unexpected I(s) = {i_of_s}"
    derivative = sp.factor(sp.diff(i_of_s, s))
    critical = sp.solve(sp.Eq(sp.diff(i_of_s, s), 0), s)
    print(f"     I(s) = {sp.factor(i_of_s)},  I'(s) = {derivative},  critical points: {critical}")
    assert sp.Integer(1) in critical, "the optimum of the scaled family is not s = 1"
    grid = np.linspace(0.4, 1.6, 241)
    values = 4 * np.pi / np.sqrt(6.0) * (grid**3 / 3 - grid**5 / 5)
    assert np.isclose(grid[int(np.argmax(values))], 1.0, atol=0.01), "numerical scan disagrees"
    print("[ok] the scaled family I(s) is maximized exactly at s = 1 (the claimed region)")


def main() -> None:
    """Run all part (a) checks."""
    print("=== part1_step1: region characterization and optimality ===")
    check_region_characterization()
    check_sign_structure()
    check_optimality_against_larger_regions()
    check_scaled_family()
    print("=== all part (a) checks passed ===")


if __name__ == "__main__":
    main()
