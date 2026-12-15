"""Verify the reduction of x^2 + 2y - 2z^2 = 0 to a standard form.

The exercise asks for the standard form and the classification of the surface.
This module solves the equation for the variable that appears linearly, checks the
standard form symbolically, and checks the residual of the parametrization.
"""
import numpy as np
import sympy


def main() -> None:
    """Print the standard form and the residual of the parametrization."""
    x_symbol, y_symbol, z_symbol = sympy.symbols("x y z")
    equation = x_symbol ** 2 + 2 * y_symbol - 2 * z_symbol ** 2
    solutions = sympy.solve(sympy.Eq(equation, 0), y_symbol)
    print("solved for y:", solutions)
    standard = sympy.expand(solutions[0])
    print("expanded:", standard)
    print("standard form:", sympy.Eq(y_symbol, standard))
    residual = sympy.simplify(equation.subs(y_symbol, standard))
    print("substitution residual:", residual)

    generator = np.random.default_rng(20261208)
    x_values = generator.uniform(-1.5, 1.5, 7)
    z_values = generator.uniform(-1.5, 1.5, 7)
    y_values = z_values ** 2 - 0.5 * x_values ** 2
    numeric_residual = x_values ** 2 + 2 * y_values - 2 * z_values ** 2
    print("numeric residual maximum:", float(np.abs(numeric_residual).max()))

    quadratic = sympy.Poly(x_symbol ** 2 - 2 * z_symbol ** 2, x_symbol, z_symbol)
    print("quadratic part:", quadratic.as_expr())
    print("signature of the quadratic part:", sympy.Matrix([[-2, 0], [0, 1]]).eigenvals())


if __name__ == "__main__":
    main()
