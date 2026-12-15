"""Verify the trace equations and the classification of the quadric surface.

The exact checks use SymPy. The independent numerical checks sample the
parameterized surface and the highlighted traces with NumPy.
"""

import numpy as np
import sympy as sp


def exact_trace_checks() -> None:
    """Check each coordinate-plane trace with exact symbolic algebra."""
    x, y, z, k = sp.symbols("x y z k", real=True)
    expression = 9 * x**2 - y**2 + z**2

    horizontal_trace = sp.expand(expression.subs(y, k))
    expected_horizontal = sp.expand(9 * x**2 + z**2 - k**2)
    assert sp.simplify(horizontal_trace - expected_horizontal) == 0

    ellipse_form = sp.simplify(horizontal_trace.subs(x, k * sp.cos(sp.Symbol("t")) / 3)
                               .subs(z, k * sp.sin(sp.Symbol("t"))))
    assert ellipse_form == 0

    z_trace = sp.expand(expression.subs(z, k))
    assert sp.simplify(z_trace - (9 * x**2 - y**2 + k**2)) == 0
    z_central = sp.factor(z_trace.subs(k, 0))
    assert sp.simplify(z_central + (y - 3 * x) * (y + 3 * x)) == 0

    x_trace = sp.expand(expression.subs(x, k))
    assert sp.simplify(x_trace - (9 * k**2 - y**2 + z**2)) == 0
    x_central = sp.factor(x_trace.subs(k, 0))
    assert sp.simplify(x_central + (y - z) * (y + z)) == 0

    standard_form = sp.Eq(y**2, 9 * x**2 + z**2)
    assert sp.simplify((y**2 - 9 * x**2 - z**2).subs(y, 0).subs(x, 0).subs(z, 0)) == 0
    print("Exact horizontal trace:", ellipse_form, "after ellipse substitution")
    print("Exact z = 0 trace:", z_central)
    print("Exact x = 0 trace:", x_central)
    print("Standard form:", standard_form)


def exact_classification() -> None:
    """Classify the quadratic form by its eigenvalues and rank."""
    matrix = sp.diag(9, -1, 1)
    eigenvalues = list(matrix.eigenvals().keys())
    assert sorted(eigenvalues) == [-1, 1, 9]
    assert matrix.rank() == 3
    print("Quadratic-form eigenvalues:", eigenvalues)
    print("Quadratic-form rank:", matrix.rank())
    print("Two positive and one negative eigenvalue give an elliptic cone.")


def numerical_surface_check() -> None:
    """Sample both nappes and measure the residual in the surface equation."""
    angles = np.linspace(0.0, 2.0 * np.pi, 721)
    for sign in (-1.0, 1.0):
        height = np.linspace(0.0, 3.0, 121)
        height_grid, angle_grid = np.meshgrid(height, angles, indexing="ij")
        y_values = sign * height_grid
        x_values = (height_grid / 3.0) * np.cos(angle_grid)
        z_values = height_grid * np.sin(angle_grid)
        residual = 9.0 * x_values**2 - y_values**2 + z_values**2
        maximum = float(np.max(np.abs(residual)))
        assert maximum < 1e-12
        print(f"Numerical surface residual, sign {sign:+.0f}: {maximum:.3e}")


def numerical_trace_checks() -> None:
    """Evaluate the three highlighted traces with independent NumPy arrays."""
    parameter = np.linspace(0.0, 2.0 * np.pi, 2001)
    x_ellipse = (2.0 / 3.0) * np.cos(parameter)
    y_ellipse = np.full_like(parameter, 2.0)
    z_ellipse = 2.0 * np.sin(parameter)
    ellipse_residual = 9.0 * x_ellipse**2 - y_ellipse**2 + z_ellipse**2
    assert np.max(np.abs(ellipse_residual)) < 1e-12

    t = np.linspace(-2.5, 2.5, 1001)
    line_one_residual = 9.0 * t**2 - (3.0 * t) ** 2
    line_two_residual = -t**2 + t**2
    assert np.max(np.abs(line_one_residual)) < 1e-12
    assert np.max(np.abs(line_two_residual)) < 1e-12
    print("Ellipse y = 2 residual:", f"{np.max(np.abs(ellipse_residual)):.3e}")
    print("Line pair y = +/-3x residual:", f"{np.max(np.abs(line_one_residual)):.3e}")
    print("Line pair y = +/-z residual:", f"{np.max(np.abs(line_two_residual)):.3e}")


def main() -> None:
    """Run all exact and numerical checks."""
    exact_trace_checks()
    exact_classification()
    numerical_surface_check()
    numerical_trace_checks()
    print("All part 1 step 1 checks passed.")


if __name__ == "__main__":
    main()
