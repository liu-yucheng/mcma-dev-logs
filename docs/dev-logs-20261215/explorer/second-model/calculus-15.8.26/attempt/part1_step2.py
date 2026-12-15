"""Exact and numerical evaluation of the volume for calculus-15.8.26, part (a).

The volume of the solid cut out of the sphere by the cylinder is

    V = int_{-pi/2}^{pi/2} int_0^{a cos(theta)}
        int_{-sqrt(a^2-r^2)}^{+sqrt(a^2-r^2)} r dz dr dtheta
      = 2 * integral over D of sqrt(a**2 - r**2) dA.

The script evaluates V with a = 1 in several independent ways and compares:

1. SymPy, exact: inner radial integral, then the even symmetry of
   |sin(theta)|**3 and the substitution u = cos(t) for
   int_0^{pi/2} sin**3 = 2/3.
2. SymPy, direct: the full iterated integral, letting SymPy handle the
   absolute value.
3. SciPy dblquad in polar coordinates.
4. SciPy dblquad in Cartesian coordinates over the disk x**2 + y**2 <= x.
5. SciPy quad of the closed-form theta integrand.
6. A seeded Monte Carlo count of points of the bounding box that lie inside
   both the solid cylinder and the sphere.

The exact answer is V = (2/9)*(3*pi - 4) for a = 1; the general answer
scales as a**3.
"""

import numpy as np
import sympy as sp
from scipy import integrate

RNG_SEED = 20261215
"""int: Seed of the Monte Carlo count, fixed for reproducibility."""

MONTE_CARLO_POINTS = 2_000_000
"""int: Number of Monte Carlo sample points in the bounding box."""

EXACT_TARGET = 2.0 * (3.0 * np.pi - 4.0) / 9.0
"""float: Exact volume for a = 1, that is (2/9)*(3*pi - 4), as a float."""


def sympy_split_check() -> sp.Expr:
    """Evaluate V exactly with SymPy, splitting the even symmetry by hand.

    On theta in [0, pi/2] the quantity (a^2 - a^2 cos^2 theta)**(3/2) equals
    a**3 * sin(theta)**3, because sin(theta) >= 0 there.
    """
    a, rr, t = sp.symbols("a r t", positive=True)
    antiderivative = -(a ** 2 - rr ** 2) ** sp.Rational(3, 2) / 3
    inner = sp.simplify(antiderivative.subs(rr, a * sp.cos(t))
                        - antiderivative.subs(rr, 0))
    # inner = (a**3 - a**3*|sin(t)|**3)/3; on [0, pi/2] sin(t) >= 0, so the
    # absolute value may be dropped, which the numeric line below confirms.
    expected_inner = a ** 3 * (1 - sp.Abs(sp.sin(t)) ** 3) / 3
    assert sp.simplify(inner - expected_inner) == 0, inner
    # Wallis-type integral via the substitution u = cos(t).
    third = sp.integrate(sp.sin(t) ** 3, (t, 0, sp.pi / 2))
    assert sp.simplify(third - sp.Rational(2, 3)) == 0, third
    volume = sp.simplify(4 * expected_inner.subs(t, sp.Symbol("u", positive=True))
                         .subs(sp.Symbol("u", positive=True), t).integrate((t, 0, sp.pi / 2)))
    return volume


def sympy_direct_check() -> sp.Expr:
    """Evaluate the full iterated integral with SymPy, including the Abs."""
    r_pos = sp.Symbol("r", positive=True)
    th = sp.Symbol("theta", real=True)
    direct = sp.integrate(2 * r_pos * sp.sqrt(1 - r_pos ** 2),
                          (r_pos, 0, sp.cos(th)), (th, -sp.pi / 2, sp.pi / 2))
    return sp.simplify(direct)


def scipy_polar_check() -> float:
    """Evaluate V by SciPy dblquad in polar coordinates."""
    value, _error = integrate.dblquad(
        lambda rho, theta: 2.0 * rho * np.sqrt(max(0.0, 1.0 - rho * rho)),
        -np.pi / 2, np.pi / 2,
        lambda theta: 0.0, lambda theta: np.cos(theta),
        epsabs=1e-11, epsrel=1e-11)
    return value


def scipy_cartesian_check() -> float:
    """Evaluate V by SciPy dblquad in Cartesian coordinates over the disk."""
    value, _error = integrate.dblquad(
        lambda y, x: 2.0 * np.sqrt(max(0.0, 1.0 - x * x - y * y)),
        0.0, 1.0,
        lambda x: -np.sqrt(max(0.0, x - x * x)),
        lambda x: np.sqrt(max(0.0, x - x * x)),
        epsabs=1e-11, epsrel=1e-11)
    return value


def scipy_theta_check() -> float:
    """Evaluate V from the closed-form theta integrand with SciPy quad."""
    value, _error = integrate.quad(
        lambda t: (2.0 / 3.0) * (1.0 - abs(np.sin(t)) ** 3),
        -np.pi / 2, np.pi / 2, epsabs=1e-12, epsrel=1e-12)
    return value


def monte_carlo_check() -> float:
    """Estimate V by counting points inside the cylinder and inside the sphere."""
    rng = np.random.default_rng(RNG_SEED)
    x = rng.uniform(0.0, 1.0, MONTE_CARLO_POINTS)
    y = rng.uniform(-0.5, 0.5, MONTE_CARLO_POINTS)
    z = rng.uniform(-1.0, 1.0, MONTE_CARLO_POINTS)
    box_volume = 1.0 * 1.0 * 2.0
    inside = ((x * x + y * y) <= x) & ((x * x + y * y + z * z) <= 1.0)
    return box_volume * float(np.mean(inside))


def main() -> None:
    """Run every volume check and compare with the exact value."""
    exact_symbolic = sympy_split_check()
    print(f"sympy split  : {sp.simplify(exact_symbolic)}")
    target_symbolic = 2 * sp.Symbol("a", positive=True) ** 3 * (3 * sp.pi - 4) / 9
    assert sp.simplify(exact_symbolic - target_symbolic) == 0, exact_symbolic
    print("sympy split  : PASS (equals 2*a**3*(3*pi - 4)/9)")
    direct = sympy_direct_check()
    direct_value = float(sp.N(direct))
    print(f"sympy direct : {direct}  ->  {direct_value:.12f}")
    assert abs(direct_value - EXACT_TARGET) < 1e-12, direct_value
    print("sympy direct : PASS (matches the exact value to 1e-12)")
    polar = scipy_polar_check()
    cartesian = scipy_cartesian_check()
    theta_quad = scipy_theta_check()
    monte_carlo = monte_carlo_check()
    print(f"scipy polar  : {polar:.12f}  (diff {abs(polar - EXACT_TARGET):.2e})")
    print(f"scipy cartes : {cartesian:.12f}  "
          f"(diff {abs(cartesian - EXACT_TARGET):.2e})")
    print(f"scipy theta  : {theta_quad:.12f}  "
          f"(diff {abs(theta_quad - EXACT_TARGET):.2e})")
    print(f"monte carlo  : {monte_carlo:.6f}  "
          f"(diff {abs(monte_carlo - EXACT_TARGET):.2e})")
    assert abs(polar - EXACT_TARGET) < 1e-8
    assert abs(cartesian - EXACT_TARGET) < 1e-8
    assert abs(theta_quad - EXACT_TARGET) < 1e-8
    assert abs(monte_carlo - EXACT_TARGET) < 3e-3
    sphere_volume = 4.0 * np.pi / 3.0
    print(f"ratio to the whole sphere: {EXACT_TARGET / sphere_volume:.4f}")
    print("volume checks: ALL PASS")


if __name__ == "__main__":
    main()
