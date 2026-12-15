"""Verify the volume of the cylinder x^2 + z^2 = 4 cut by the planes y = -1 and y + z = 4."""
import numpy as np
import sympy


def exact_volume() -> sympy.Expr:
    """Return the exact volume from a double integral over the disk of radius 2."""
    radius, angle = sympy.symbols("radius angle", positive=True)
    height = 5 - radius * sympy.sin(angle)
    return sympy.simplify(sympy.integrate(height * radius, (radius, 0, 2), (angle, 0, 2 * sympy.pi)))


def numeric_volume(samples: int = 600000, seed: int = 3) -> float:
    """Return a Monte Carlo estimate of the volume inside the bounding box."""
    generator = np.random.default_rng(seed)
    x_values = generator.uniform(-2.0, 2.0, samples)
    z_values = generator.uniform(-2.0, 2.0, samples)
    y_values = generator.uniform(-1.0, 6.0, samples)
    inside = (x_values**2 + z_values**2 <= 4.0) & (y_values <= 4.0 - z_values)
    return float(4.0 * 4.0 * 7.0 * np.mean(inside))


def main() -> None:
    """Print the exact volume, the Monte Carlo estimate, and the symmetry remark."""
    exact = exact_volume()
    print("exact volume :", exact, "=", float(exact))
    print("Monte Carlo  :", numeric_volume())
    print("20 pi        :", 20 * np.pi)


if __name__ == "__main__":
    main()
