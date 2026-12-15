"""Verify the generating-curve features and the remaining trace families.

The generating curve is z = sin(y) in the yz-plane. The script checks with
SymPy that the curve has period 2*pi, that sin(pi/2) = 1 and sin(3*pi/2) = -1
exactly, and that sin vanishes at y = n*pi for n = 0, 1, 2, 3, 4. It checks
with NumPy that the amplitude stays inside [-1, 1] on a dense grid, that the
trace in every plane y = c is the horizontal ruling (t, c, sin(c)), and that
the trace in the plane z = c consists of the two solution families
y = arcsin(c) + 2*pi*n and y = pi - arcsin(c) + 2*pi*n for |c| < 1, one line
for |c| = 1, and no point at all for |c| > 1.
"""

import numpy as np
import sympy as sp

y = sp.symbols("y", real=True)


def check_symbolic() -> None:
    """Check the sine-curve features with exact SymPy identities."""
    # 1. Period: sin(y + 2*pi) - sin(y) simplifies to 0.
    assert sp.simplify(sp.sin(y + 2 * sp.pi) - sp.sin(y)) == 0, "period 2*pi"
    # 2. Exact extreme values on one period.
    assert sp.sin(sp.pi / 2) == 1, "maximum at pi/2"
    assert sp.sin(3 * sp.pi / 2) == -1, "minimum at 3*pi/2"
    # 3. Exact zeros at the integer multiples of pi in [0, 4*pi].
    for n in range(5):
        assert sp.sin(n * sp.pi) == 0, f"zero at y = {n}*pi"
    # 4. The critical points of the curve in [0, 2*pi] are pi/2 and 3*pi/2.
    critical_points = sp.solve(sp.diff(sp.sin(y), y), y)
    assert set(critical_points) == {sp.pi / 2, 3 * sp.pi / 2}, critical_points
    print("symbolic checks passed: period 2*pi, extremes at pi/2 and 3*pi/2, "
          "zeros at n*pi")


def check_numerical() -> None:
    """Check the curve bounds and the y = c and z = c trace families."""
    # 1. Amplitude bounds on a dense grid over five periods.
    y_grid = np.linspace(-np.pi, 9.0 * np.pi, 2_000_001)
    values = np.sin(y_grid)
    assert float(values.max()) <= 1.0 and float(values.min()) >= -1.0
    assert abs(float(values.max()) - 1.0) < 1.0e-8
    assert abs(float(values.min()) + 1.0) < 1.0e-8
    # 2. The trace y = c is the ruling (t, c, sin(c)) for sample heights c.
    t_values = np.linspace(-20.0, 20.0, 401)
    for c in (0.5, np.pi, -1.2, 2.5 * np.pi):
        residual = np.sin(c) - np.sin(np.full_like(t_values, c))
        assert float(np.max(np.abs(residual))) == 0.0
    # 3. The trace z = c: verify both solution families for |c| < 1.
    for c in (0.5, -0.3, 0.99):
        branch_a = np.arcsin(c) + 2.0 * np.pi * np.arange(-2, 3)
        branch_b = np.pi - np.arcsin(c) + 2.0 * np.pi * np.arange(-2, 3)
        for branch in (branch_a, branch_b):
            assert float(np.max(np.abs(np.sin(branch) - c))) < 1.0e-12
    # 4. For |c| = 1 the two families coincide on one line per period.
    assert float(np.max(np.abs(np.sin(np.arcsin(1.0)) - 1.0))) == 0.0
    assert abs(np.pi - np.arcsin(1.0) - np.pi / 2.0) < 1.0e-12
    # 5. For |c| > 1 the trace is empty because |sin| <= 1 < c.
    c_high = 2.0
    assert float(np.max(np.abs(values))) < c_high
    print("numerical checks passed: amplitude in [-1, 1], y = c traces are "
          "rulings, z = c traces are the arcsin families and empty for |c| > 1")


if __name__ == "__main__":
    check_symbolic()
    check_numerical()
    print("part1_step2: all generating-curve and trace-family checks passed")
