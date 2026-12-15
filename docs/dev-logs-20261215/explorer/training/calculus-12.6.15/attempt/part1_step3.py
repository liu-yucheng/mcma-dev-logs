"""Verify the identification and final properties of -x**2 + 4*y**2 - z**2 = 4.

The script checks the vertex positions, the impossible coordinate-axis points,
the two-sheet structure, and the asymptotic cone with symbolic and numerical tests.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)


def main():
    """Run the classification checks and sample both sheets."""
    left = -X**2 + 4 * Y**2 - Z**2

    # Intersections with the coordinate axes.
    y_axis = sp.solve(sp.Eq(left.subs({X: 0, Z: 0}), 4), Y)
    x_axis = sp.solve(sp.Eq(left.subs({Y: 0, Z: 0}), 4), X)
    z_axis = sp.solve(sp.Eq(left.subs({X: 0, Y: 0}), 4), Z)
    print("y-axis intersections:", y_axis)
    print("x-axis intersections:", x_axis)
    print("z-axis intersections:", z_axis)
    assert y_axis == [-1, 1]
    assert x_axis == [] and z_axis == []

    # The equation gives 4y**2 = 4 + x**2 + z**2 >= 4, so |y| >= 1.
    solved = sp.solve(sp.Eq(left, 4), Y**2)[0]
    difference = sp.simplify(solved - (1 + (X**2 + Z**2) / 4))
    print("4y**2 = 4 + x**2 + z**2  ->  y**2 =", solved)
    assert difference == 0

    # Eigenvalues of the quadratic form diag(-1, 4, -1).
    eigenvalues = np.sort(np.linalg.eigvalsh(np.diag([-1.0, 4.0, -1.0])))
    print("quadratic form eigenvalues:", eigenvalues)
    assert np.allclose(eigenvalues, [-1.0, -1.0, 4.0])

    # Numerical sampling of both sheets.
    rng = np.random.default_rng(12615)
    radius = rng.uniform(0.0, 4.0, 20000)
    angle = rng.uniform(0.0, 2.0 * np.pi, 20000)
    x = radius * np.cos(angle)
    z = radius * np.sin(angle)
    base_y = np.sqrt(1.0 + radius**2 / 4.0)
    print("sampled y range on the upper sheet:", float(base_y.min()), float(base_y.max()))

    for sign in (1.0, -1.0):
        y = sign * base_y
        residual = -x**2 + 4.0 * y**2 - z**2 - 4.0
        print(f"  sheet sign {sign:+.0f}: max |residual| = {np.max(np.abs(residual)):.2e}, "
              f"y sign is fixed = {bool(np.all(np.sign(y) == sign))}")
        assert np.max(np.abs(residual)) < 1e-9
        assert np.all(np.sign(y) == sign)

    # Asymptotic cone y**2 = (x**2 + z**2)/4.
    y_large = 1.0e4
    radius_large = 2.0 * np.sqrt(y_large**2 - 1.0)
    ratio = radius_large / (2.0 * y_large)
    print("circle radius divided by 2|y| at y = 1e4:", ratio)
    assert abs(ratio - 1.0) < 1e-6

    print("standard form: y**2/1**2 - x**2/2**2 - z**2/2**2 = 1")
    print("identification: hyperboloid of two sheets, axis the y-axis, "
          "vertices (0, -1, 0) and (0, 1, 0)")
    print("part1_step3: identification verified")


if __name__ == "__main__":
    main()
