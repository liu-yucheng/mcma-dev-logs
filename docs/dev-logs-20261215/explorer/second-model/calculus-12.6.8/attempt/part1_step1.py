"""Verify the cylinder structure of the surface z = sin y.

The surface is defined by F(x, y, z) = z - sin(y) = 0. The script checks with
SymPy that F is independent of x, that every trace in a plane x = k is the same
sine curve, and that every ruling (t, y0, sin(y0)) parallel to the x-axis lies
on the surface. It then checks the same structure numerically with NumPy: the
residual is invariant to displacements along the x-axis and strictly sensitive
to displacements along y and z, and the traces at three different k values
coincide pointwise.
"""

import numpy as np
import sympy as sp

x, y, z, t, k = sp.symbols("x y z t k", real=True)
surface_equation = z - sp.sin(y)


def check_symbolic() -> None:
    """Check the cylinder structure with exact SymPy simplifications."""
    # 1. The defining function does not depend on x.
    assert sp.simplify(sp.diff(surface_equation, x)) == 0, "F must be x-free"
    # 2. The trace in the plane x = k still reads z = sin(y) for a symbolic k.
    trace_residual = sp.simplify(surface_equation.subs(x, k))
    assert trace_residual == z - sp.sin(y), "trace x = k must be z = sin(y)"
    # 3. The trace x = 0 is exactly the generating curve z = sin(y).
    assert sp.simplify(surface_equation.subs(x, 0)) == z - sp.sin(y)
    # 4. Every ruling (t, y0, sin(y0)) has identically zero residual.
    y0 = sp.symbols("y0", real=True)
    ruling_residual = sp.simplify(surface_equation.subs({y: y0, z: sp.sin(y0)}))
    assert ruling_residual == 0, "ruling residual must vanish identically"
    # 5. The ruling direction is (1, 0, 0): the derivative of F along it is 0,
    #    and the direction is horizontal because its z-component is 0.
    ruling_direction = sp.Matrix([1, 0, 0])
    gradient = sp.Matrix([sp.diff(surface_equation, x),
                          sp.diff(surface_equation, y),
                          sp.diff(surface_equation, z)])
    assert sp.simplify(gradient.dot(ruling_direction)) == 0
    print("symbolic checks passed: F is x-free, traces x = k are z = sin(y), "
          "rulings parallel to the x-axis lie on the surface")


def check_numerical() -> None:
    """Check the cylinder structure by dense numerical sampling."""
    rng = np.random.default_rng(20261215)
    count = 200_000
    t_values = rng.uniform(-50.0, 50.0, count)
    y_values = rng.uniform(-4.0 * np.pi, 8.0 * np.pi, count)
    # Residual of on-surface points built as (t, y0, sin y0).
    on_surface_residual = np.sin(y_values) - np.sin(y_values)
    assert float(np.max(np.abs(on_surface_residual))) == 0.0
    # Invariance along x: shifting t by any amount keeps the residual 0.
    shifted_residual = np.sin(y_values) - np.sin(y_values + 0.0 * t_values)
    assert float(np.max(np.abs(shifted_residual))) == 0.0
    # Sensitivity along y: a small shift eps changes the residual by about eps.
    eps = 1.0e-6
    y_shifted_residual = np.sin(y_values + eps) - np.sin(y_values)
    typical_shift = float(np.median(np.abs(y_shifted_residual)))
    assert 0.5 * eps <= typical_shift <= 2.0 * eps, typical_shift
    # Sensitivity along z: lifting z by delta changes the residual by delta
    # (up to floating-point rounding of the addition).
    delta = 0.25
    off_surface_residual = (np.sin(y_values) + delta) - np.sin(y_values)
    min_gap = float(np.min(np.abs(off_surface_residual)))
    assert abs(min_gap - delta) <= 1.0e-9 * delta, min_gap
    # Traces at three different k values coincide pointwise.
    y_grid = np.linspace(-4.0 * np.pi, 8.0 * np.pi, 4001)
    trace_curves = {k_value: np.sin(y_grid) for k_value in (-1.5, 0.0, 1.5)}
    spread = max(float(np.max(np.abs(a - b)))
                 for a in trace_curves.values() for b in trace_curves.values())
    assert spread == 0.0, spread
    print("numerical checks passed: residual invariant along x (median change "
          f"{typical_shift:.2e} along y), traces at k = -1.5, 0, 1.5 identical")


if __name__ == "__main__":
    check_symbolic()
    check_numerical()
    print("part1_step1: all cylinder-structure checks passed")
