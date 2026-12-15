"""Check the six orders of integration for exercise 15.7.29.

The solid E is bounded by the elliptic paraboloid y = 4 - x^2 - 4 z^2 and the plane y = 0.
Every order must return the same number for the same test function.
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


def half_width_outer(values):
    """Return sqrt((4 - x^2 - y) / 4), the half width of the paraboloid at (x, y)."""
    return 0.5 * np.sqrt(max(0.0, 4.0 - values["x"] ** 2 - values["y"]))


def main() -> None:
    """Integrate one test function in all six orders."""
    root = np.sqrt
    orders = {
        "dz dy dx": [("z", lambda v: -half_width_outer(v), lambda v: half_width_outer(v)),
                     ("y", lambda v: 0.0, lambda v: 4.0 - v["x"] ** 2),
                     ("x", lambda v: -2.0, lambda v: 2.0)],
        "dz dx dy": [("z", lambda v: -half_width_outer(v), lambda v: half_width_outer(v)),
                     ("x", lambda v: -root(4.0 - v["y"]), lambda v: root(4.0 - v["y"])),
                     ("y", lambda v: 0.0, lambda v: 4.0)],
        "dy dz dx": [("y", lambda v: 0.0, lambda v: 4.0 - v["x"] ** 2 - 4.0 * v["z"] ** 2),
                     ("z", lambda v: -0.5 * root(4.0 - v["x"] ** 2),
                      lambda v: 0.5 * root(4.0 - v["x"] ** 2)),
                     ("x", lambda v: -2.0, lambda v: 2.0)],
        "dy dx dz": [("y", lambda v: 0.0, lambda v: 4.0 - v["x"] ** 2 - 4.0 * v["z"] ** 2),
                     ("x", lambda v: -root(4.0 - 4.0 * v["z"] ** 2),
                      lambda v: root(4.0 - 4.0 * v["z"] ** 2)),
                     ("z", lambda v: -1.0, lambda v: 1.0)],
        "dx dy dz": [("x", lambda v: -root(4.0 - v["y"] - 4.0 * v["z"] ** 2),
                      lambda v: root(4.0 - v["y"] - 4.0 * v["z"] ** 2)),
                     ("y", lambda v: 0.0, lambda v: 4.0 - 4.0 * v["z"] ** 2),
                     ("z", lambda v: -1.0, lambda v: 1.0)],
        "dx dz dy": [("x", lambda v: -root(4.0 - v["y"] - 4.0 * v["z"] ** 2),
                      lambda v: root(4.0 - v["y"] - 4.0 * v["z"] ** 2)),
                     ("z", lambda v: -0.5 * root(4.0 - v["y"]),
                      lambda v: 0.5 * root(4.0 - v["y"])),
                     ("y", lambda v: 0.0, lambda v: 4.0)],
    }
    for name, bounds in orders.items():
        print("%s: %.9f" % (name, integrate_order(bounds)))
    volume = integrate_order([("y", lambda v: 0.0, lambda v: 4.0 - v["x"] ** 2 - 4.0 * v["z"] ** 2),
                              ("z", lambda v: -0.5 * root(4.0 - v["x"] ** 2),
                               lambda v: 0.5 * root(4.0 - v["x"] ** 2)),
                              ("x", lambda v: -2.0, lambda v: 2.0)],
                             function=lambda values: 1.0)
    print("volume of E: %.9f" % volume)
    print("exact volume, 4 pi:", 4.0 * np.pi)


if __name__ == "__main__":
    main()
