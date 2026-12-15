"""Check the six orders of integration for exercise 15.7.31.

The solid E is bounded by the parabolic cylinder y = x^2, the plane z = 0, and the plane
y + 2z = 4, so x^2 <= y <= 4 and 0 <= z <= 2 - y/2.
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
        "dz dy dx": [("z", lambda v: 0.0, lambda v: 2.0 - 0.5 * v["y"]),
                     ("y", lambda v: v["x"] ** 2, lambda v: 4.0),
                     ("x", lambda v: -2.0, lambda v: 2.0)],
        "dy dz dx": [("y", lambda v: v["x"] ** 2, lambda v: 4.0 - 2.0 * v["z"]),
                     ("z", lambda v: 0.0, lambda v: 2.0 - 0.5 * v["x"] ** 2),
                     ("x", lambda v: -2.0, lambda v: 2.0)],
        "dz dx dy": [("z", lambda v: 0.0, lambda v: 2.0 - 0.5 * v["y"]),
                     ("x", lambda v: -root(v["y"]), lambda v: root(v["y"])),
                     ("y", lambda v: 0.0, lambda v: 4.0)],
        "dx dz dy": [("x", lambda v: -root(v["y"]), lambda v: root(v["y"])),
                     ("z", lambda v: 0.0, lambda v: 2.0 - 0.5 * v["y"]),
                     ("y", lambda v: 0.0, lambda v: 4.0)],
        "dy dx dz": [("y", lambda v: v["x"] ** 2, lambda v: 4.0 - 2.0 * v["z"]),
                     ("x", lambda v: -root(4.0 - 2.0 * v["z"]),
                      lambda v: root(4.0 - 2.0 * v["z"])),
                     ("z", lambda v: 0.0, lambda v: 2.0)],
        "dx dy dz": [("x", lambda v: -root(v["y"]), lambda v: root(v["y"])),
                     ("y", lambda v: 0.0, lambda v: 4.0 - 2.0 * v["z"]),
                     ("z", lambda v: 0.0, lambda v: 2.0)],
    }
    for name, bounds in orders.items():
        print("%s: %.9f" % (name, integrate_order(bounds)))
    volume = integrate_order(orders["dz dy dx"], function=lambda values: 1.0)
    print("volume: %.9f, exact 128/15: %.9f" % (volume, 128.0 / 15.0))


if __name__ == "__main__":
    main()
