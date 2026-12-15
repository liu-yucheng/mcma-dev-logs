"""Compute the volume of the wedge 0 <= y <= x <= 1, y^2 + z^2 <= 1."""

import numpy as np
import sympy as sp


def main():
    """Integrate in the order dz dy dx and confirm the value numerically."""
    x, y, z = sp.symbols("x y z", positive=True)
    inner = sp.integrate(1, (z, 0, sp.sqrt(1 - y ** 2)))
    middle = sp.integrate(inner, (y, 0, x))
    value = sp.simplify(sp.integrate(middle, (x, 0, 1)))
    expected = sp.pi / 4 - sp.Rational(1, 3)
    assert sp.simplify(value - expected) == 0, value

    # Numerical quadrature over the same three nested integrals.
    xs = np.linspace(0.0, 1.0, 4001)
    outer = np.array([sp.integrate(sp.sqrt(1 - y ** 2), (y, 0, float(x0))) for x0 in xs[::200]])
    trapezoid = float(np.trapezoid([float(sp.N(term)) for term in outer], xs[::200]))
    assert abs(trapezoid - float(expected)) < 1e-3, trapezoid

    # Monte Carlo check inside the unit cube.
    rng = np.random.default_rng(23)
    count = 500000
    px, py, pz = rng.random(count), rng.random(count), rng.random(count)
    inside = (py <= px) & (py ** 2 + pz ** 2 <= 1.0)
    estimate = inside.mean()
    assert abs(estimate - float(expected)) < 0.01, estimate

    print(f"exact = {sp.simplify(value)}, numerical = {trapezoid:.5f}, Monte Carlo = {estimate:.5f}")


if __name__ == "__main__":
    main()
