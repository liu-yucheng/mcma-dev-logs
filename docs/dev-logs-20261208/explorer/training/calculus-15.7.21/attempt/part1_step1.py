"""Verify the volume of the solid under the plane y + z = 1 above the cylinder y = x^2."""
import numpy as np
import sympy


def exact_volume() -> sympy.Expr:
    """Return the exact volume from the iterated integral in the order z, y, x."""
    x_value, y_value, z_value = sympy.symbols("x_value y_value z_value")
    inner = sympy.integrate(1, (z_value, 0, 1 - y_value))
    middle = sympy.integrate(inner, (y_value, x_value**2, 1))
    return sympy.simplify(sympy.integrate(middle, (x_value, -1, 1)))


def numeric_volume(samples: int = 400000, seed: int = 5) -> float:
    """Return a Monte Carlo estimate of the volume inside the bounding box."""
    generator = np.random.default_rng(seed)
    x_values = generator.uniform(-1.0, 1.0, samples)
    y_values = generator.uniform(0.0, 1.0, samples)
    z_values = generator.uniform(0.0, 1.0, samples)
    inside = (y_values >= x_values**2) & (z_values <= 1.0 - y_values)
    return float(2.0 * np.mean(inside))


def main() -> None:
    """Print the exact volume, the Monte Carlo estimate, and the decimal value."""
    exact = exact_volume()
    print("exact volume :", exact, "=", float(exact))
    print("Monte Carlo  :", numeric_volume())
    print("8 / 15       :", 8 / 15)


if __name__ == "__main__":
    main()
