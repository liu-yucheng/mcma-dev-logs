"""Verify the value of the triple integral of x over the solid E.

E is bounded below by the paraboloid x = 4 y^2 + 4 z^2 and above by the plane x = 4.
"""
import numpy as np
import sympy


def exact_value() -> sympy.Expr:
    """Return the exact value by integrating along x first, then over the unit disk."""
    radius, angle = sympy.symbols("radius angle", positive=True)
    inner = sympy.integrate(sympy.Symbol("x"), (sympy.Symbol("x"), 4 * radius**2, 4))
    disk = sympy.integrate(inner * radius, (radius, 0, 1), (angle, 0, 2 * sympy.pi))
    return sympy.simplify(disk)


def sliced_value() -> sympy.Expr:
    """Return the value a second way, by slicing E with the plane at a fixed x."""
    x_value = sympy.Symbol("x_value", positive=True)
    area = sympy.pi * (x_value / 4)
    return sympy.simplify(sympy.integrate(x_value * area, (x_value, 0, 4)))


def numeric_value(samples: int = 400000, seed: int = 7) -> float:
    """Return a Monte Carlo estimate of the integral over the bounding box."""
    generator = np.random.default_rng(seed)
    y_values = generator.uniform(-1.0, 1.0, samples)
    z_values = generator.uniform(-1.0, 1.0, samples)
    x_values = generator.uniform(0.0, 4.0, samples)
    inside = x_values >= 4.0 * (y_values**2 + z_values**2)
    box_volume = 2.0 * 2.0 * 4.0
    return float(box_volume * np.mean(np.where(inside, x_values, 0.0)))


def main() -> None:
    """Print the two exact forms and the numeric check."""
    exact = exact_value()
    print("radial form      :", exact, "=", float(exact))
    print("sliced form      :", sliced_value())
    print("Monte Carlo      :", numeric_value())
    print("16 pi / 3        :", 16 * np.pi / 3)


if __name__ == "__main__":
    main()
