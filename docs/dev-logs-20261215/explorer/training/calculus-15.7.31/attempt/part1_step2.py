"""Verify the six iterated integrals for E exactly and numerically.

The six orders are
  1. dz dy dx,  2. dz dx dy,  3. dy dz dx,
  4. dy dx dz,  5. dx dy dz,  6. dx dz dy.
SymPy checks several polynomial integrands exactly.  SciPy integrates one
non-polynomial integrand independently over each order.
"""

import numpy as np
import sympy as sp
from scipy import integrate

x, y, z = sp.symbols("x y z", real=True)


def symbolic_orders(expression):
    """Return the six iterated integrals of one expression."""
    return {
        "dz dy dx": sp.integrate(
            sp.integrate(sp.integrate(expression, (z, 0, (4 - y) / 2)), (y, x**2, 4)),
            (x, -2, 2)),
        "dz dx dy": sp.integrate(
            sp.integrate(sp.integrate(expression, (z, 0, (4 - y) / 2)),
                         (x, -sp.sqrt(y), sp.sqrt(y))),
            (y, 0, 4)),
        "dy dz dx": sp.integrate(
            sp.integrate(sp.integrate(expression, (y, x**2, 4 - 2 * z)),
                         (z, 0, (4 - x**2) / 2)),
            (x, -2, 2)),
        "dy dx dz": sp.integrate(
            sp.integrate(sp.integrate(expression, (y, x**2, 4 - 2 * z)),
                         (x, -sp.sqrt(4 - 2 * z), sp.sqrt(4 - 2 * z))),
            (z, 0, 2)),
        "dx dy dz": sp.integrate(
            sp.integrate(sp.integrate(expression, (x, -sp.sqrt(y), sp.sqrt(y))),
                         (y, 0, 4 - 2 * z)),
            (z, 0, 2)),
        "dx dz dy": sp.integrate(
            sp.integrate(sp.integrate(expression, (x, -sp.sqrt(y), sp.sqrt(y))),
                         (z, 0, (4 - y) / 2)),
            (y, 0, 4)),
    }


def numeric_orders():
    """Return the six orders as nested one-dimensional quadrature callables."""
    options = {"epsabs": 1e-11, "epsrel": 1e-11}

    def quad1(function, lower, upper):
        return integrate.quad(function, lower, upper, **options)[0]

    def order_1(f):
        # x outer, y middle, z inner.
        return quad1(lambda x: quad1(lambda y: quad1(lambda z: f(x, y, z),
                                                     0.0, (4.0 - y) / 2.0),
                                     x * x, 4.0), -2.0, 2.0)

    def order_2(f):
        # y outer, x middle, z inner.
        return quad1(lambda y: quad1(lambda x: quad1(lambda z: f(x, y, z),
                                                     0.0, (4.0 - y) / 2.0),
                                     -np.sqrt(y), np.sqrt(y)), 0.0, 4.0)

    def order_3(f):
        # x outer, z middle, y inner.
        return quad1(lambda x: quad1(lambda z: quad1(lambda y: f(x, y, z),
                                                     x * x, 4.0 - 2.0 * z),
                                     0.0, (4.0 - x * x) / 2.0), -2.0, 2.0)

    def order_4(f):
        # z outer, x middle, y inner.
        return quad1(lambda z: quad1(lambda x: quad1(lambda y: f(x, y, z),
                                                     x * x, 4.0 - 2.0 * z),
                                     -np.sqrt(4.0 - 2.0 * z), np.sqrt(4.0 - 2.0 * z)),
                     0.0, 2.0)

    def order_5(f):
        # z outer, y middle, x inner.
        return quad1(lambda z: quad1(lambda y: quad1(lambda x: f(x, y, z),
                                                     -np.sqrt(y), np.sqrt(y)),
                                     0.0, 4.0 - 2.0 * z), 0.0, 2.0)

    def order_6(f):
        # y outer, z middle, x inner.
        return quad1(lambda y: quad1(lambda z: quad1(lambda x: f(x, y, z),
                                                     -np.sqrt(y), np.sqrt(y)),
                                     0.0, (4.0 - y) / 2.0), 0.0, 4.0)

    return {"dz dy dx": order_1, "dz dx dy": order_2, "dy dz dx": order_3,
            "dy dx dz": order_4, "dx dy dz": order_5, "dx dz dy": order_6}


def main():
    """Compare all six orders for several test integrands."""
    test_functions = {
        "1": sp.Integer(1),
        "x": x,
        "y*z": y * z,
        "x^2 - y + z^2 + 1": x**2 - y + z**2 + 1,
        "x*y*z": x * y * z,
    }

    for name, expression in test_functions.items():
        values = {}
        for order_name, integral in symbolic_orders(expression).items():
            values[order_name] = sp.simplify(integral)
        unique = set(values.values())
        assert len(unique) == 1, (name, values)
        value = unique.pop()
        print("f = %-20s common value = %s ~ %.10f" % (name, value, float(value)))

    # The volume f = 1 must equal 128/15.
    volume = symbolic_orders(sp.Integer(1))["dz dy dx"]
    assert sp.simplify(volume - sp.Rational(128, 15)) == 0

    # Independent numerical check with a non-polynomial integrand.
    def integrand(w, v, u):
        return np.exp(u) * np.cos(w) + v * w / (1.0 + u**2) + np.sqrt(v + 1.0)

    numeric = numeric_orders()
    values = {name: fn(integrand) for name, fn in numeric.items()}
    reference = values["dz dy dx"]
    for name, value in values.items():
        print("numeric %-10s %.12f  (difference %.2e)" % (name, value, abs(value - reference)))
        assert abs(value - reference) < 1e-8
    print("All six orders agree symbolically and numerically.")


if __name__ == "__main__":
    main()
