"""Evaluate the triple integral of z over the quarter cylinder wedge."""

import numpy as np
import sympy as sp


def main():
    """Integrate in the order dz dy dx and confirm the value by Monte Carlo sampling."""
    x, y, z = sp.symbols("x y z", positive=True)
    upper = sp.sqrt(9 - y ** 2)

    inner = sp.integrate(z, (z, 0, upper))
    middle = sp.integrate(inner, (y, 3 * x, 3))
    value = sp.simplify(sp.integrate(middle, (x, 0, 1)))
    assert value == sp.Rational(27, 8), value

    # Monte Carlo check over the enclosing box 0 <= x <= 1, 0 <= y <= 3, 0 <= z <= 3.
    rng = np.random.default_rng(20261208)
    count = 400000
    xs = rng.uniform(0.0, 1.0, count)
    ys = rng.uniform(0.0, 3.0, count)
    zs = rng.uniform(0.0, 3.0, count)
    inside = (ys >= 3 * xs) & (zs <= np.sqrt(np.maximum(9.0 - ys ** 2, 0.0)))
    volume = 9.0
    estimate = volume * zs[inside].mean() * inside.mean()
    assert abs(estimate - 27 / 8) < 0.05 * (27 / 8), estimate

    print(f"symbolic value = {value}, Monte Carlo estimate = {estimate:.4f}")


if __name__ == "__main__":
    main()
