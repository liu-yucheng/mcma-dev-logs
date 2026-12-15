"""Verify the reduction of y^2 = x^2 + 4z^2 + 4 to a standard form.

The exercise asks for the standard form and the classification of the surface.
This module divides the equation by the constant term, checks the standard form
symbolically, and measures how far the surface stays from the plane y = 0.
"""
import numpy as np
import sympy


def main() -> None:
    """Print the standard form, the vertices, and the gap around y = 0."""
    x_symbol, y_symbol, z_symbol = sympy.symbols("x y z")
    equation = y_symbol ** 2 - x_symbol ** 2 - 4 * z_symbol ** 2 - 4
    divided = sympy.expand(equation / 4)
    print("divided by 4:", divided)
    print("standard form:", sympy.Eq(divided, 0))
    for point in ((0, 2, 0), (0, -2, 0), (0, 0, 0), (1, 0, 0)):
        value = equation.subs({x_symbol: point[0], y_symbol: point[1], z_symbol: point[2]})
        print("value at", point, "=", value)

    grid_x, grid_z = np.meshgrid(np.linspace(-3, 3, 61), np.linspace(-3, 3, 61))
    squared_y = grid_x ** 2 + 4 * grid_z ** 2 + 4
    print("smallest value of y^2 on the surface:", float(squared_y.min()))
    print("smallest value of |y| on the surface:", float(np.sqrt(squared_y.min())))
    print("coefficients of the standard form: a^2 = 4, b^2 = 4, c^2 = 1")


if __name__ == "__main__":
    main()
