"""Classify the reduced quadric and verify center, inertia, and waist radius.

The shifted equation ``(x - 1)^2 - (y - 1)^2 + (z + 2)^2 = 2`` carries its
single negative sign on ``y``.  The script verifies the center as the unique
zero of the gradient, counts the eigenvalues of the shifted quadratic form,
measures the waist radius two independent ways, and checks random surface
points against the standard form.
"""

import numpy as np
import sympy as sp
from scipy.optimize import minimize

SQRT2 = float(np.sqrt(2.0))


def find_center() -> tuple[float, float, float]:
    """Solve the gradient system of the quadric and return its unique zero."""
    x, y, z = sp.symbols("x y z", real=True)
    expression = x**2 - y**2 + z**2 - 2 * x + 2 * y + 4 * z + 2
    gradient = [sp.diff(expression, variable) for variable in (x, y, z)]
    solutions = sp.solve(gradient, (x, y, z), dict=True)
    assert len(solutions) == 1, solutions
    found = solutions[0]
    return (float(found[x]), float(found[y]), float(found[z]))


def shifted_inertia() -> tuple[int, int]:
    """Return the counts of positive and negative eigenvalues of the form."""
    matrix = sp.diag(1, -1, 1)
    spectrum = matrix.eigenvals()
    positives = sum(multiplicity for value, multiplicity in spectrum.items() if value > 0)
    negatives = sum(multiplicity for value, multiplicity in spectrum.items() if value < 0)
    return positives, negatives


def waist_radius_grid(count: int = 20001) -> float:
    """Return the smallest axis distance on a dense slice-radius sample."""
    offsets = np.linspace(-6.0, 6.0, count)
    radii = np.sqrt(2.0 + offsets**2)
    return float(radii.min())


def waist_radius_optimization() -> float:
    """Return the SLSQP minimum of the axis distance over the surface."""

    def objective(point: np.ndarray) -> float:
        """Return the squared distance from the point to the axis line."""
        return float((point[0] - 1.0) ** 2 + (point[2] + 2.0) ** 2)

    def residual(point: np.ndarray) -> float:
        """Return the shifted quadric residual that must remain zero."""
        return float((point[0] - 1.0) ** 2 - (point[1] - 1.0) ** 2
                     + (point[2] + 2.0) ** 2 - 2.0)

    start = np.array([3.0, 1.0, -2.0])
    result = minimize(objective, start, method="SLSQP",
                      constraints=[{"type": "eq", "fun": residual}],
                      options={"ftol": 1e-12, "maxiter": 300})
    assert abs(residual(result.x)) < 1e-8, result.message
    return float(np.sqrt(objective(result.x)))


def standard_form_residual(sample_count: int = 20000, seed: int = 20261215) -> float:
    """Return the max |standard form LHS - 1| over random surface points."""
    rng = np.random.default_rng(seed)
    offsets = rng.uniform(-4.0, 4.0, sample_count)
    angles = rng.uniform(0.0, 2.0 * np.pi, sample_count)
    radii = np.sqrt(2.0 + offsets**2)
    shifted_x = radii * np.cos(angles)
    shifted_z = radii * np.sin(angles)
    left_side = (shifted_x**2 - offsets**2 + shifted_z**2) / 2.0
    return float(np.max(np.abs(left_side - 1.0)))


def main() -> None:
    """Run every classification check and print the verdicts."""
    center = find_center()
    positives, negatives = shifted_inertia()
    radius_grid = waist_radius_grid()
    radius_opt = waist_radius_optimization()
    residual = standard_form_residual()
    print(f"center                  : {center}")
    print(f"inertia (+, -), rhs     : ({positives}, {negatives}), rhs = 2 > 0")
    print(f"waist radius, grid      : {radius_grid:.12f} (sqrt2 = {SQRT2:.12f})")
    print(f"waist radius, SLSQP     : {radius_opt:.12f}")
    print(f"standard-form residual  : {residual:.3e}")
    assert center == (1.0, 1.0, -2.0)
    assert (positives, negatives) == (2, 1)
    assert abs(radius_grid - SQRT2) < 1e-9
    assert abs(radius_opt - SQRT2) < 1e-5
    assert residual < 1e-12
    print("PASS: hyperboloid of one sheet, center (1, 1, -2), waist radius sqrt(2).")


if __name__ == "__main__":
    main()
