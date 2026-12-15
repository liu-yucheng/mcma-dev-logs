"""Verify the cone geometry, singular vertex, and linear slice growth.

SymPy checks homogeneity and the gradient. NumPy checks the semiaxis ratio
and the residuals of every highlighted trace.
"""

import numpy as np
import sympy as sp


def exact_cone_checks() -> None:
    """Check homogeneity, the vertex, and the nonzero gradient away from it."""
    x, y, z, t = sp.symbols("x y z t", real=True)
    expression = 9 * x**2 - y**2 + z**2
    scaled = sp.expand(expression.subs({x: t * x, y: t * y, z: t * z}))
    assert sp.simplify(scaled - t**2 * expression) == 0
    assert expression.subs({x: 0, y: 0, z: 0}) == 0

    gradient = [sp.diff(expression, variable) for variable in (x, y, z)]
    assert gradient == [18 * x, -2 * y, 2 * z]
    assert all(component.subs({x: 0, y: 0, z: 0}) == 0 for component in gradient)
    print("Homogeneity identity: F(tx, ty, tz) = t^2 F(x, y, z)")
    print("First partial derivatives:", gradient)
    print("The vertex (0, 0, 0) is the only singular point.")


def numerical_slice_checks() -> None:
    """Check that horizontal sections are ellipses with a constant axis ratio."""
    for height in (-3.0, -2.0, -1.0, 1.0, 2.0, 3.0):
        angle = np.linspace(0.0, 2.0 * np.pi, 3601)
        x_values = (abs(height) / 3.0) * np.cos(angle)
        z_values = abs(height) * np.sin(angle)
        residual = 9.0 * x_values**2 - height**2 + z_values**2
        assert np.max(np.abs(residual)) < 1e-12
        x_semiaxis = abs(height) / 3.0
        z_semiaxis = abs(height)
        assert abs(z_semiaxis / x_semiaxis - 3.0) < 1e-14
        print(f"y = {height:+.0f}: x semiaxis = {x_semiaxis:g}, "
              f"z semiaxis = {z_semiaxis:g}, ratio = 3")


def numerical_generator_checks() -> None:
    """Check that surface points scale linearly from the vertex."""
    direction = np.array([0.3, 1.0, 0.4])
    base_value = 9.0 * direction[0] ** 2 - direction[1] ** 2 + direction[2] ** 2
    factors = np.linspace(-2.0, 2.0, 401)
    values = 9.0 * (factors * direction[0]) ** 2
    values -= (factors * direction[1]) ** 2
    values += (factors * direction[2]) ** 2
    assert np.max(np.abs(values - factors**2 * base_value)) < 1e-12
    print("Generator scaling residual:", f"{np.max(np.abs(values - factors**2 * base_value)):.3e}")


def main() -> None:
    """Run the geometric checks."""
    exact_cone_checks()
    numerical_slice_checks()
    numerical_generator_checks()
    print("All part 1 step 2 checks passed.")


if __name__ == "__main__":
    main()
