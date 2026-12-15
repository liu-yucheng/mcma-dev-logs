"""Verify the completing of the square for 4x^2 + y^2 + 4z^2 - 4y - 24z + 36 = 0.

The exercise asks for the standard form and the classification of the surface.
This module completes the square symbolically and measures the semi-axes of the
resulting quadric, then checks that random points of the parametrization satisfy
the original equation.
"""
import numpy as np
import sympy


def main() -> None:
    """Print the completed square, the centre, and the semi-axes."""
    x_symbol, y_symbol, z_symbol = sympy.symbols("x y z")
    equation = 4 * x_symbol ** 2 + y_symbol ** 2 + 4 * z_symbol ** 2 - 4 * y_symbol - 24 * z_symbol + 36
    completed = sympy.expand(4 * x_symbol ** 2 + (y_symbol - 2) ** 2 + 4 * (z_symbol - 3) ** 2)
    print("completed form:", completed)
    print("constant offset:", sympy.simplify(equation - completed))
    print("equation becomes:", sympy.Eq(sympy.expand(completed - 4), 0))
    print("divided by 4:", sympy.expand((completed - 4) / 4))

    centre = (0.0, 2.0, 3.0)
    semi_axes = (1.0, 2.0, 1.0)
    generator = np.random.default_rng(20261208)
    polar = generator.uniform(0.0, np.pi, 9)
    azimuth = generator.uniform(0.0, 2.0 * np.pi, 9)
    x_values = semi_axes[0] * np.sin(polar) * np.cos(azimuth) + centre[0]
    y_values = semi_axes[1] * np.sin(polar) * np.sin(azimuth) + centre[1]
    z_values = semi_axes[2] * np.cos(polar) + centre[2]
    residual = (4 * x_values ** 2 + y_values ** 2 + 4 * z_values ** 2
                - 4 * y_values - 24 * z_values + 36)
    print("numeric residual maximum:", float(np.abs(residual).max()))
    print("extent in y:", float(y_values.min()), float(y_values.max()))
    print("extent in z:", float(z_values.min()), float(z_values.max()))


if __name__ == "__main__":
    main()
