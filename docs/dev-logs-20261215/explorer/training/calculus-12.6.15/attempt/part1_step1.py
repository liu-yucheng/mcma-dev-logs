"""Verify the transcription and the standard form of the given quadric surface.

The problem in problem.png is: Use traces to sketch and identify the surface.
The given equation is -x**2 + 4*y**2 - z**2 = 4.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)


def original_left_side():
    """Return the left side of the equation in the problem statement."""
    return -X**2 + 4 * Y**2 - Z**2


def standard_left_side():
    """Return the left side of the standard form y**2 - x**2/4 - z**2/4."""
    return Y**2 - X**2 / 4 - Z**2 / 4


def main():
    """Check the standard form with symbolic algebra and numerical samples."""
    original = original_left_side()
    standard = standard_left_side()

    difference = sp.expand(original - 4 * standard)
    print("original - 4 * standard =", difference)
    assert difference == 0

    y_squared = sp.solve(sp.Eq(original, 4), Y**2)[0]
    print("y**2 =", y_squared)
    assert sp.simplify(y_squared - (1 + X**2 / 4 + Z**2 / 4)) == 0

    quadratic_form = sp.diag(-1, 4, -1)
    print("quadratic form eigenvalues:", list(quadratic_form.diagonal()))
    print("standard form: y**2/1**2 - x**2/2**2 - z**2/2**2 = 1")

    rng = np.random.default_rng(20261215)
    x_samples = rng.uniform(-3.0, 3.0, 2000)
    z_samples = rng.uniform(-3.0, 3.0, 2000)
    y_squared_samples = 1.0 + x_samples**2 / 4.0 + z_samples**2 / 4.0
    y_samples = np.sqrt(y_squared_samples)
    print("minimum sampled y**2:", float(y_squared_samples.min()))

    residuals = []
    for sign in (1.0, -1.0):
        y = sign * y_samples
        residual = -x_samples**2 + 4.0 * y**2 - z_samples**2 - 4.0
        residuals.append(float(np.max(np.abs(residual))))
    print("max |residual| on sampled surface points:", residuals)
    assert max(residuals) < 1e-9

    short_y = (np.abs(y_samples) < 1.0 - 1e-12)
    print("sampled points with |y| < 1:", int(short_y.sum()))
    assert not short_y.any()
    print("part1_step1: standard form and sign pattern verified")


if __name__ == "__main__":
    main()
