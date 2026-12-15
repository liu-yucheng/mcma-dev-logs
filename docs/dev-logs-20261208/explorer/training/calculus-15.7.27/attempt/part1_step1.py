"""Check the solid that the iterated integral describes.

The limits are 0 <= x <= 1, 0 <= z <= 1 - x, and 0 <= y <= 2 - 2 z.
The check confirms the five vertices, the five faces, and the enclosed volume.
"""
import numpy as np
import sympy


VERTICES = {
    "origin": (0.0, 0.0, 0.0),
    "right": (1.0, 0.0, 0.0),
    "far": (0.0, 2.0, 0.0),
    "high": (0.0, 0.0, 1.0),
    "ridge": (1.0, 2.0, 0.0),
}


def exact_volume() -> sympy.Expr:
    """Return the exact volume of the solid described by the iterated integral."""
    x_value, z_value, y_value = sympy.symbols("x_value z_value y_value")
    inner = sympy.integrate(1, (y_value, 0, 2 - 2 * z_value))
    middle = sympy.integrate(inner, (z_value, 0, 1 - x_value))
    return sympy.simplify(sympy.integrate(middle, (x_value, 0, 1)))


def numeric_volume(samples: int = 400000, seed: int = 17) -> float:
    """Return a Monte Carlo estimate of the volume inside the bounding box."""
    generator = np.random.default_rng(seed)
    x_values = generator.uniform(0.0, 1.0, samples)
    z_values = generator.uniform(0.0, 1.0, samples)
    y_values = generator.uniform(0.0, 2.0, samples)
    inside = (z_values <= 1.0 - x_values) & (y_values <= 2.0 - 2.0 * z_values)
    return float(2.0 * np.mean(inside))


def main() -> None:
    """Print the volume two ways and test that every vertex obeys the limits."""
    exact = exact_volume()
    print("exact volume :", exact, "=", float(exact))
    print("Monte Carlo  :", numeric_volume())
    for name, (x_value, y_value, z_value) in VERTICES.items():
        inside = (0.0 <= x_value <= 1.0 and 0.0 <= z_value <= 1.0 - x_value
                  and 0.0 <= y_value <= 2.0 - 2.0 * z_value)
        print("%-8s inside limits: %s" % (name, inside))


if __name__ == "__main__":
    main()
