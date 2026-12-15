"""Verify the volume of the solid between the two paraboloids y = x^2 + z^2 and y = 8 - x^2 - z^2."""
import numpy as np
import sympy


def exact_volume() -> sympy.Expr:
    """Return the exact volume from a double integral over the disk of radius 2."""
    radius, angle = sympy.symbols("radius angle", positive=True)
    height = 8 - 2 * radius**2
    return sympy.simplify(sympy.integrate(height * radius, (radius, 0, 2), (angle, 0, 2 * sympy.pi)))


def numeric_volume(samples: int = 400000, seed: int = 11) -> float:
    """Return a Monte Carlo estimate of the volume inside the bounding box."""
    generator = np.random.default_rng(seed)
    extent = 2.0
    x_values = generator.uniform(-extent, extent, samples)
    z_values = generator.uniform(-extent, extent, samples)
    y_values = generator.uniform(0.0, 8.0, samples)
    radial = x_values**2 + z_values**2
    inside = (y_values >= radial) & (y_values <= 8.0 - radial)
    box_volume = 2.0 * extent * 2.0 * extent * 8.0
    return float(box_volume * np.mean(inside))


def main() -> None:
    """Print the exact volume, the Monte Carlo estimate, and the intersection height."""
    print("exact volume :", exact_volume(), "=", float(exact_volume()))
    print("Monte Carlo  :", numeric_volume())
    print("16 pi        :", 16 * np.pi)
    print("intersection : x^2 + z^2 = 4 at y = 4")


if __name__ == "__main__":
    main()
