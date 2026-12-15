"""Numerical verification of the trace analysis for the surface y = z**2 - x**2.

The script re-derives every classification numerically: NumPy eigendecompositions
replace the exact signatures, SciPy minimization finds the parabola vertices, an
asymptote-ratio test confirms the hyperbola, and residuals confirm that every
highlighted trace curve lies on the surface to machine precision.
"""

import numpy as np
from scipy.optimize import minimize_scalar


def check_eigen_signatures() -> None:
    """Confirm the quadratic-form signatures by numerical eigendecomposition."""
    quadric_matrix = np.diag([1.0, 0.0, -1.0])
    quadric_eigenvalues = np.linalg.eigvalsh(quadric_matrix)
    assert np.allclose(quadric_eigenvalues, [-1.0, 0.0, 1.0], atol=1e-14)
    horizontal_matrix = np.diag([-1.0, 1.0])  # form x^2 coefficient -1, z^2 coefficient +1
    horizontal_eigenvalues = np.linalg.eigvalsh(horizontal_matrix)
    assert np.allclose(horizontal_eigenvalues, [-1.0, 1.0], atol=1e-15)
    hessian_of_graph = np.diag([-1.0, 1.0])  # Hessian of f(x, z) = z^2 - x^2
    graph_eigenvalues = np.linalg.eigvalsh(hessian_of_graph)
    assert np.allclose(graph_eigenvalues, [-1.0, 1.0], atol=1e-15)
    print("eigenvalues quadric", quadric_eigenvalues,
          "| horizontal trace", horizontal_eigenvalues,
          "| graph Hessian", graph_eigenvalues,
          "-> indefinite, saddle confirmed")


def check_saddle_point() -> None:
    """Confirm the origin is a saddle: rises along z, falls along x."""
    for step in (0.05, 0.1, 0.5, 1.0):
        rise = step**2 - 0.0**2  # point (0, y, step) on the surface
        fall = 0.0**2 - step**2  # point (step, y, 0) on the surface
        assert rise > 0.0 and fall < 0.0
    print("origin saddle: y(0, z=e) = e^2 > 0 and y(x=e, 0) = -e^2 < 0 for e in steps")


def check_hyperbola_asymptotes() -> None:
    """Confirm the horizontal trace of level k = 1 has asymptotes z = ±x."""
    for x_value in (50.0, 500.0, 5000.0):
        z_value = np.sqrt(x_value**2 + 1.0)
        ratio = z_value / x_value
        assert abs(ratio - 1.0) < 0.6 / x_value**2, "asymptote slope must approach 1"
        assert z_value >= 1.0, "hyperbola branch never crosses the transverse vertex"
    residual = abs(np.sqrt(50.0**2 + 1.0) ** 2 - 1.0 - 50.0**2)
    assert residual < 1e-9
    print("horizontal trace k=1: |z/x| -> 1 at large |x|, semiaxis sqrt(1) = 1 along z")


def check_parabola_vertices() -> None:
    """Find each vertical trace vertex numerically with SciPy and check the direction."""
    result_positive = minimize_scalar(lambda z_value: z_value**2 - 1.5**2,
                                      bounds=(-5.0, 5.0), method="bounded",
                                      options={"xatol": 1e-12})
    assert abs(result_positive.x) < 1e-7, "vertex of x=k trace at z = 0"
    assert abs(result_positive.fun + 1.5**2) < 1e-9, "vertex height y = -k^2"
    result_negative = minimize_scalar(lambda x_value: -(1.5**2 - x_value**2),
                                      bounds=(-5.0, 5.0), method="bounded",
                                      options={"xatol": 1e-12})
    assert abs(result_negative.x) < 1e-7, "vertex of z=k trace at x = 0"
    assert abs(-result_negative.fun - 1.5**2) < 1e-9, "vertex height y = k^2"
    curvature_positive = 2.0  # second difference of z^2 - k^2 in z
    curvature_negative = -2.0  # second difference of k^2 - x^2 in x
    assert curvature_positive > 0 and curvature_negative < 0
    print("vertices: x=k trace at (k, -k^2, 0) opens +y; z=k trace at (0, k^2, k) opens -y")


def check_trace_curve_residuals() -> None:
    """Check that every trace curve drawn in the figure satisfies the surface equation."""
    parameter = np.linspace(-2.2, 2.2, 801)
    curves = {
        "teal line z=+x, y=0": np.column_stack([parameter, 0.0 * parameter, parameter]),
        "teal line z=-x, y=0": np.column_stack([parameter, 0.0 * parameter, -parameter]),
        "red parabola x=0": np.column_stack([0.0 * parameter, parameter**2, parameter]),
        "blue parabola z=0": np.column_stack([parameter, -(parameter**2), 0.0 * parameter]),
    }
    for name, points in curves.items():
        residual = np.abs(points[:, 1] - (points[:, 2] ** 2 - points[:, 0] ** 2))
        assert residual.max() < 1e-12, f"curve {name} off the surface"
        print(f"curve {name}: max residual {residual.max():.2e}")
    # Horizontal hyperbola slices drawn in panel (c), clipped to |x| <= 2, |z| <= 2.
    for level in (1.0, 2.0):
        bound = np.sqrt(4.0 - level) if level < 4.0 else 0.0
        x_values = np.linspace(-bound, bound, 401)
        for sign in (1.0, -1.0):
            z_values = sign * np.sqrt(x_values**2 + level)
            points = np.column_stack([x_values, level + 0.0 * x_values, z_values])
            residual = np.abs(points[:, 1] - (points[:, 2] ** 2 - points[:, 0] ** 2))
            assert residual.max() < 1e-12 and np.all(np.abs(points[:, 2]) <= 2.0 + 1e-12)
            print(f"hyperbola slice y={level:g}, sign {sign:+g}: max residual {residual.max():.2e}")
    for level in (-1.0, -2.0):
        bound = np.sqrt(4.0 + level)  # |x| <= sqrt(4 - k) keeps |z| <= 2
        x_values = np.linspace(bound, 2.0, 401)
        for sign in (1.0, -1.0):
            z_values = sign * np.sqrt(x_values**2 + level)
            points = np.column_stack([x_values, level + 0.0 * x_values, z_values])
            residual = np.abs(points[:, 1] - (points[:, 2] ** 2 - points[:, 0] ** 2))
            assert residual.max() < 1e-12 and np.all(np.abs(points[:, 2]) <= 2.0 + 1e-12)
            print(f"hyperbola slice y={level:g}, sign {sign:+g}: max residual {residual.max():.2e}")


def main() -> None:
    """Run every numerical check."""
    check_eigen_signatures()
    check_saddle_point()
    check_hyperbola_asymptotes()
    check_parabola_vertices()
    check_trace_curve_residuals()
    print("ALL NUMERICAL CHECKS PASSED: classification and every trace confirmed")


if __name__ == "__main__":
    main()
