"""Verify the standard form and classification of x^2 = y^2 + 4 z^2.

The check combines exact SymPy algebra and independent SciPy and NumPy sampling.
"""

from __future__ import annotations

import numpy as np
import scipy.linalg
import sympy as sym


def main() -> None:
    """Classify the quadric and check its parametrization numerically."""
    x, y, z, s, theta = sym.symbols("x y z s theta", real=True)
    residual = x**2 - y**2 - 4 * z**2

    standard_form = x**2 / sym.Integer(1) ** 2 - y**2 / sym.Integer(1) ** 2 - z**2 / sym.Rational(1, 2) ** 2
    difference = sym.simplify(residual - standard_form)
    print("Residual minus standard form:", difference)
    assert difference == 0
    print("Standard form: x^2/1^2 = y^2/1^2 + z^2/(1/2)^2")

    quadratic_matrix = sym.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, -4]])
    print("Quadratic-form matrix determinant:", quadratic_matrix.det())
    print("Quadratic-form eigenvalues:", quadratic_matrix.eigenvals())
    assert quadratic_matrix.det() != 0

    gradient = sym.Matrix([sym.diff(residual, variable) for variable in (x, y, z)])
    print("Gradient:", list(gradient))
    critical_point = sym.solve(list(gradient), (x, y, z), dict=True)
    print("Critical points:", critical_point)
    assert critical_point == [{x: 0, y: 0, z: 0}]

    hessian = sym.hessian(residual, (x, y, z))
    print("Hessian eigenvalues:", hessian.eigenvals())
    assert hessian.eigenvals() == {2: 1, -2: 1, -8: 1}

    # The parametric surface (s, s cos(theta), (s/2) sin(theta)) includes both nappes.
    parametric_residual = sym.simplify(
        residual.subs({x: s, y: s * sym.cos(theta), z: s * sym.sin(theta) / 2})
    )
    print("Exact residual on the two-nappe parametrization:", parametric_residual)
    assert parametric_residual == 0
    print("Level section x = s has semiaxes |s| in y and |s|/2 in z.")

    # Independent numerical checks with NumPy and SciPy.
    matrix_numeric = np.diag([1.0, -1.0, -4.0])
    eigenvalues_numeric = scipy.linalg.eigvalsh(matrix_numeric)
    print("SciPy eigenvalues:", eigenvalues_numeric)
    assert np.allclose(eigenvalues_numeric, [-4.0, -1.0, 1.0])

    rng = np.random.default_rng(20261218)
    s_samples = rng.uniform(-3.2, 3.2, size=20000)
    theta_samples = rng.uniform(0.0, 2.0 * np.pi, size=20000)
    x_samples = s_samples
    y_samples = s_samples * np.cos(theta_samples)
    z_samples = 0.5 * s_samples * np.sin(theta_samples)
    residual_samples = x_samples**2 - y_samples**2 - 4.0 * z_samples**2
    largest_error = float(np.max(np.abs(residual_samples)))
    print("Largest numerical residual on the parametrized cone:", largest_error)
    assert largest_error < 1e-12

    # Check representative traces used in the figure.
    y_parameter = 1.35 * np.tanh(theta_samples)
    z_parameter = 2.3 * np.tanh(theta_samples)
    trace_checks = (
        ("x=3/2 ellipse", (1.5, 1.5 * np.cos(theta_samples), 0.75 * np.sin(theta_samples))),
        ("x=2 ellipse", (2.0, 2.0 * np.cos(theta_samples), np.sin(theta_samples))),
        ("y=2 hyperbola", (2.0 * np.sqrt(1.0 + y_parameter**2), 2.0, y_parameter)),
        ("z=1 hyperbola", (np.sqrt(4.0 + z_parameter**2), z_parameter, 1.0)),
    )
    for label, values in trace_checks:
        x_part, y_part, z_part = values
        trace_error = float(np.max(np.abs(x_part**2 - y_part**2 - 4.0 * z_part**2)))
        print(f"Largest numerical residual for {label}:", trace_error)
        assert trace_error < 1e-12

    print("PASS: the surface is a double elliptic cone with vertex (0,0,0) and axis x.")


if __name__ == "__main__":
    main()
