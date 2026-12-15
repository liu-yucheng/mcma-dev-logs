"""Verify the completing of the square for 4y^2 + z^2 - x - 16y - 4z + 20 = 0.

The exercise asks for the standard form and the classification of the surface.
This module completes the square symbolically, checks the vertex, and measures the
residual of the parametrization of the resulting surface.
"""
import numpy as np
import sympy


def main() -> None:
    """Print the completed square, the vertex, and the residual."""
    x_symbol, y_symbol, z_symbol = sympy.symbols("x y z")
    equation = 4 * y_symbol ** 2 + z_symbol ** 2 - x_symbol - 16 * y_symbol - 4 * z_symbol + 20
    completed = sympy.expand(4 * (y_symbol - 2) ** 2 + (z_symbol - 2) ** 2)
    print("completed squares:", completed)
    print("constant offset:", sympy.simplify(equation - (completed - x_symbol)))
    print("equation becomes:", sympy.Eq(sympy.expand(completed - x_symbol), 0))
    print("vertex is at (0, 2, 2):",
          sympy.simplify(equation.subs({x_symbol: 0, y_symbol: 2, z_symbol: 2})))

    level = np.linspace(0.0, 2.8, 9)
    angle = np.linspace(0.0, 2.0 * np.pi, 9)
    level_grid, angle_grid = np.meshgrid(level, angle)
    y_values = 2.0 + 0.5 * np.sqrt(level_grid) * np.cos(angle_grid)
    z_values = 2.0 + np.sqrt(level_grid) * np.sin(angle_grid)
    residual = 4 * y_values ** 2 + z_values ** 2 - level_grid - 16 * y_values - 4 * z_values + 20
    print("numeric residual maximum:", float(np.abs(residual).max()))
    print("extent in z:", float(z_values.min()), float(z_values.max()))
    print("extent in y:", float(y_values.min()), float(y_values.max()))


if __name__ == "__main__":
    main()
