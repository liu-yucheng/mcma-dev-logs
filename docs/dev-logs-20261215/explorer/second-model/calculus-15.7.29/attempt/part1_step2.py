"""Numerical verification of the six iterated integrals and of the solid.

Three independent numerical checks support the exact results:

1. Nested SciPy quadrature evaluates each of the six iterated integrals with
   ``f = 1``; every order must return the volume ``4*pi``.
2. A seeded Monte-Carlo sample of the bounding box estimates the volume and two
   moments of ``E``.
3. A membership cross-check classifies random points by the direct inequality
   and by every one of the six nested descriptions; the classifications must
   agree point by point, and boundary probes must lie in the closed solid.
"""

import numpy as np
from scipy.integrate import quad

VOLUME_EXACT = 4.0 * np.pi
MOMENT_X2_EXACT = 8.0 * np.pi / 3.0
MOMENT_Z2_EXACT = 2.0 * np.pi / 3.0


def nested_quad(outer_bounds, mid_bounds, inner_bounds, integrand):
    """Integrate ``integrand`` over a three-level nested region.

    ``outer_bounds`` is a constant pair, ``mid_bounds`` a pair of functions of
    the outer variable, and ``inner_bounds`` a pair of functions of the outer
    and middle variables. The integrand takes ``(outer, middle, inner)``.
    """

    def middle_value(first):
        low, high = mid_bounds[0](first), mid_bounds[1](first)

        def inner_value(second):
            low2, high2 = inner_bounds[0](first, second), inner_bounds[1](first, second)
            value, _ = quad(lambda third: integrand(first, second, third), low2, high2)
            return value

        value, _ = quad(inner_value, low, high)
        return value

    value, error = quad(middle_value, outer_bounds[0], outer_bounds[1])
    return value, error


def order_quadratures():
    """Return the six nested-quadrature evaluations with ``f = 1``."""
    half = 0.5
    specs = {
        "dy dz dx": (
            (-2.0, 2.0),
            (lambda x: -np.sqrt(max(4.0 - x * x, 0.0)) * half,
             lambda x: np.sqrt(max(4.0 - x * x, 0.0)) * half),
            (lambda x, z: 0.0, lambda x, z: 4.0 - x * x - 4.0 * z * z),
            lambda x, z, y: 1.0,
        ),
        "dy dx dz": (
            (-1.0, 1.0),
            (lambda z: -2.0 * np.sqrt(max(1.0 - z * z, 0.0)),
             lambda z: 2.0 * np.sqrt(max(1.0 - z * z, 0.0))),
            (lambda z, x: 0.0, lambda z, x: 4.0 - x * x - 4.0 * z * z),
            lambda z, x, y: 1.0,
        ),
        "dz dy dx": (
            (-2.0, 2.0),
            (lambda x: 0.0, lambda x: 4.0 - x * x),
            (lambda x, y: -np.sqrt(max(4.0 - x * x - y, 0.0)) * half,
             lambda x, y: np.sqrt(max(4.0 - x * x - y, 0.0)) * half),
            lambda x, y, z: 1.0,
        ),
        "dz dx dy": (
            (0.0, 4.0),
            (lambda y: -np.sqrt(max(4.0 - y, 0.0)),
             lambda y: np.sqrt(max(4.0 - y, 0.0))),
            (lambda y, x: -np.sqrt(max(4.0 - y - x * x, 0.0)) * half,
             lambda y, x: np.sqrt(max(4.0 - y - x * x, 0.0)) * half),
            lambda y, x, z: 1.0,
        ),
        "dx dy dz": (
            (-1.0, 1.0),
            (lambda z: 0.0, lambda z: 4.0 - 4.0 * z * z),
            (lambda z, y: -np.sqrt(max(4.0 - y - 4.0 * z * z, 0.0)),
             lambda z, y: np.sqrt(max(4.0 - y - 4.0 * z * z, 0.0))),
            lambda z, y, x: 1.0,
        ),
        "dx dz dy": (
            (0.0, 4.0),
            (lambda y: -np.sqrt(max(4.0 - y, 0.0)) * half,
             lambda y: np.sqrt(max(4.0 - y, 0.0)) * half),
            (lambda y, z: -np.sqrt(max(4.0 - y - 4.0 * z * z, 0.0)),
             lambda y, z: np.sqrt(max(4.0 - y - 4.0 * z * z, 0.0))),
            lambda y, z, x: 1.0,
        ),
    }
    results = {}
    for name, (outer, mid, inner, integrand) in specs.items():
        value, error = nested_quad(outer, mid, inner, integrand)
        results[name] = value
        print("quadrature %-9s = %.10f   (estimated error %.2e)"
              % (name, value, error))
        assert abs(value - VOLUME_EXACT) < 1.0e-5, (name, value)
    return results


def order_membership_tests(x, y, z, tol=1.0e-12):
    """Return the six boolean membership verdicts for one point."""
    s = np.sqrt
    half = 0.5
    return {
        "dy dz dx": (abs(x) <= 2.0 + tol
                     and abs(z) <= s(max(4.0 - x * x, 0.0)) * half + tol
                     and -tol <= y <= 4.0 - x * x - 4.0 * z * z + tol),
        "dy dx dz": (abs(z) <= 1.0 + tol
                     and abs(x) <= 2.0 * s(max(1.0 - z * z, 0.0)) + tol
                     and -tol <= y <= 4.0 - x * x - 4.0 * z * z + tol),
        "dz dy dx": (abs(x) <= 2.0 + tol
                     and -tol <= y <= 4.0 - x * x + tol
                     and abs(z) <= s(max(4.0 - x * x - y, 0.0)) * half + tol),
        "dz dx dy": (-tol <= y <= 4.0 + tol
                     and abs(x) <= s(max(4.0 - y, 0.0)) + tol
                     and abs(z) <= s(max(4.0 - y - x * x, 0.0)) * half + tol),
        "dx dy dz": (abs(z) <= 1.0 + tol
                     and -tol <= y <= 4.0 - 4.0 * z * z + tol
                     and abs(x) <= s(max(4.0 - y - 4.0 * z * z, 0.0)) + tol),
        "dx dz dy": (-tol <= y <= 4.0 + tol
                     and abs(z) <= s(max(4.0 - y, 0.0)) * half + tol
                     and abs(x) <= s(max(4.0 - y - 4.0 * z * z, 0.0)) + tol),
    }


def membership_cross_check(samples=40000, seed=20261215):
    """Compare direct membership with all six nested descriptions."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-2.6, 2.6, samples)
    y = rng.uniform(-0.5, 4.5, samples)
    z = rng.uniform(-1.4, 1.4, samples)
    direct = (y >= 0.0) & (y <= 4.0 - x * x - 4.0 * z * z)
    mismatches = {name: 0 for name in
                  ("dy dz dx", "dy dx dz", "dz dy dx", "dz dx dy",
                   "dx dy dz", "dx dz dy")}
    inside_counts = {name: 0 for name in mismatches}
    for xi, yi, zi, di in zip(x, y, z, direct):
        verdicts = order_membership_tests(float(xi), float(yi), float(zi))
        for name, verdict in verdicts.items():
            if verdict != bool(di):
                mismatches[name] += 1
            inside_counts[name] += int(verdict)
    fraction = float(direct.mean())
    print("direct membership fraction over the sample box: %.6f" % fraction)
    for name in mismatches:
        print("order %-9s: %d mismatches, %d points inside"
              % (name, mismatches[name], inside_counts[name]))
        assert mismatches[name] == 0, name
        assert inside_counts[name] == int(direct.sum()), name
    probes = [
        (0.0, 4.0, 0.0),      # vertex on the paraboloid
        (2.0, 0.0, 0.0),      # rim end on the x-axis
        (-2.0, 0.0, 0.0),
        (0.0, 0.0, 1.0),      # rim end on the z-axis
        (0.0, 0.0, -1.0),
        (1.0, 3.0, 0.0),      # generic point on the paraboloid
        (0.0, 3.75, 0.25),    # generic point on the paraboloid
        (0.5, 0.0, 0.3),      # interior point of the base disk
    ]
    for px, py, pz in probes:
        verdicts = order_membership_tests(px, py, pz)
        for name, verdict in verdicts.items():
            assert verdict, (name, px, py, pz)
    print("all %d boundary and interior probes lie in the closed solid under "
          "every order description" % len(probes))


def monte_carlo(draws=600000, seed=152026):
    """Estimate the volume and two moments of E from one seeded sample."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-2.0, 2.0, draws)
    y = rng.uniform(0.0, 4.0, draws)
    z = rng.uniform(-1.0, 1.0, draws)
    box_volume = 4.0 * 4.0 * 2.0
    inside = (y >= 0.0) & (y <= 4.0 - x * x - 4.0 * z * z)
    fraction = inside.mean()
    standard_error = np.sqrt(fraction * (1.0 - fraction) / draws)
    volume = box_volume * fraction
    volume_error = box_volume * standard_error
    print("Monte-Carlo volume   = %.4f  +/- %.4f (one standard error)"
          % (volume, volume_error))
    assert abs(volume - VOLUME_EXACT) < 4.0 * volume_error + 1.0e-9
    moment_x2 = box_volume * np.mean(np.where(inside, x * x, 0.0))
    moment_z2 = box_volume * np.mean(np.where(inside, z * z, 0.0))
    print("Monte-Carlo moment x^2 = %.4f (exact %.4f)" % (moment_x2, MOMENT_X2_EXACT))
    print("Monte-Carlo moment z^2 = %.4f (exact %.4f)" % (moment_z2, MOMENT_Z2_EXACT))
    assert abs(moment_x2 - MOMENT_X2_EXACT) < 0.12
    assert abs(moment_z2 - MOMENT_Z2_EXACT) < 0.06


def main():
    """Run the three numerical checks."""
    order_quadratures()
    membership_cross_check()
    monte_carlo()
    print("ALL NUMERICAL CHECKS PASSED")


if __name__ == "__main__":
    main()
