"""Check the limits of integration and the three projections for exercise 15.7.28.

The displayed differentials are dx dz dy, so the inner integral belongs to x:
x runs from 0 to 4 - y^2, z from 0 to 2 - y, and y from 0 to 2.
"""
import numpy as np
import sympy


def check_volume() -> None:
    """Integrate 1 over the stated limits and over each projection."""
    y_value, x_value, z_value = sympy.symbols("y x z")
    volume = sympy.integrate(
        sympy.integrate(
            sympy.integrate(1, (x_value, 0, 4 - y_value ** 2)),
            (z_value, 0, 2 - y_value)),
        (y_value, 0, 2))
    print("volume from the stated limits:", sympy.nsimplify(volume), float(volume))
    for value in (0.0, 1.0, 2.0):
        print("slice at y=%g has width %g and height %g" % (value, 4.0 - value ** 2, 2.0 - value))


def check_projections() -> None:
    """Sample the solid and report the box of each projection."""
    generator = np.random.default_rng(11)
    count = 400000
    y_value = generator.uniform(0.0, 2.0, count)
    z_value = generator.uniform(0.0, 2.0, count)
    x_value = generator.uniform(0.0, 4.0, count)
    inside = (z_value <= 2.0 - y_value) & (x_value <= 4.0 - y_value ** 2)
    print("xy projection: x max", x_value[inside].max().round(3), "at y",
          y_value[inside][x_value[inside].argmax()].round(3))
    print("yz projection: z max", z_value[inside].max().round(3), "and max of 2-y",
          (2.0 - y_value[inside]).max().round(3))
    print("xz projection: x range", (x_value[inside].min().round(3), x_value[inside].max().round(3)),
          "z range", (z_value[inside].min().round(3), z_value[inside].max().round(3)))
    print("fraction of the box that is inside:", round(float(inside.mean()), 4))


if __name__ == "__main__":
    check_volume()
    check_projections()
