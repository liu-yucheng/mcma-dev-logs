"""Check the six orders of integration for exercise 15.7.30.

The solid E is the cylinder y^2 + z^2 <= 9 cut off by the planes x = -2 and x = 2.
"""
import numpy as np
from scipy import integrate


def test_function(values):
    """Return a polynomial test function of the three coordinates."""
    return 1.0 + values["x"] + 2.0 * values["y"] + 3.0 * values["z"]


def integrate_order(bounds, function=test_function):
    """Integrate one function over one order, with the innermost bound first."""
    def recurse(index, values):
        """Integrate from bound `index` down to the innermost bound."""
        name, lower, upper = bounds[index]
        def slice_value(value):
            """Return the inner integral for one fixed value of this coordinate."""
            extended = dict(values)
            extended[name] = value
            if index == 0:
                return function(extended)
            return recurse(index - 1, extended)
        return integrate.quad(slice_value, lower(values), upper(values), limit=200)[0]
    return recurse(len(bounds) - 1, {})


def main() -> None:
    """Integrate one test function in all six orders."""
    root = np.sqrt
    orders = {
        "dz dy dx": [("z", lambda v: -root(9.0 - v["y"] ** 2), lambda v: root(9.0 - v["y"] ** 2)),
                     ("y", lambda v: -3.0, lambda v: 3.0),
                     ("x", lambda v: -2.0, lambda v: 2.0)],
        "dy dz dx": [("y", lambda v: -root(9.0 - v["z"] ** 2), lambda v: root(9.0 - v["z"] ** 2)),
                     ("z", lambda v: -3.0, lambda v: 3.0),
                     ("x", lambda v: -2.0, lambda v: 2.0)],
        "dz dx dy": [("z", lambda v: -root(9.0 - v["y"] ** 2), lambda v: root(9.0 - v["y"] ** 2)),
                     ("x", lambda v: -2.0, lambda v: 2.0),
                     ("y", lambda v: -3.0, lambda v: 3.0)],
        "dx dz dy": [("x", lambda v: -2.0, lambda v: 2.0),
                     ("z", lambda v: -root(9.0 - v["y"] ** 2), lambda v: root(9.0 - v["y"] ** 2)),
                     ("y", lambda v: -3.0, lambda v: 3.0)],
        "dy dx dz": [("y", lambda v: -root(9.0 - v["z"] ** 2), lambda v: root(9.0 - v["z"] ** 2)),
                     ("x", lambda v: -2.0, lambda v: 2.0),
                     ("z", lambda v: -3.0, lambda v: 3.0)],
        "dx dy dz": [("x", lambda v: -2.0, lambda v: 2.0),
                     ("y", lambda v: -root(9.0 - v["z"] ** 2), lambda v: root(9.0 - v["z"] ** 2)),
                     ("z", lambda v: -3.0, lambda v: 3.0)],
    }
    for name, bounds in orders.items():
        print("%s: %.9f" % (name, integrate_order(bounds)))
    volume = integrate_order(orders["dz dy dx"], function=lambda values: 1.0)
    print("volume: %.9f, exact 36 pi: %.9f" % (volume, 36.0 * np.pi))


if __name__ == "__main__":
    main()
