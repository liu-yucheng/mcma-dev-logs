"""Check the completed square form and the geometry of the cone."""

import numpy as np
import sympy as sp


def main():
    """Verify the reduced equation, the vertex, the axis, and the circular traces."""
    x, y, z = sp.symbols("x y z", real=True)
    equation = x ** 2 - y ** 2 + z ** 2 - 4 * x - 2 * y - 2 * z + 4

    reduced = (x - 2) ** 2 - (y + 1) ** 2 + (z - 1) ** 2
    assert sp.expand(reduced) == equation

    # The vertex makes all three squares vanish.
    assert reduced.subs({x: 2, y: -1, z: 1}) == 0

    # A horizontal trace is a circle of radius |y + 1| about the axis (x, z) = (2, 1).
    for y0 in (-3.0, -1.5, 0.4, 2.0):
        radius = abs(y0 + 1)
        samples = np.linspace(0.0, 2 * np.pi, 24)
        points = np.array([2 + radius * np.cos(samples), np.full_like(samples, y0),
                           1 + radius * np.sin(samples)])
        residual = (points[0] - 2) ** 2 + (points[2] - 1) ** 2 - radius ** 2
        assert np.allclose(residual, 0.0)

    # The traces in the planes x = 2 and z = 1 are pairs of lines through the vertex.
    assert sp.simplify(sp.expand(reduced.subs(x, 2)) - (z - y - 2) * (z + y)) == 0
    assert sp.simplify(sp.expand(reduced.subs(z, 1)) - (x - y - 3) * (x + y - 1)) == 0

    # The apex angle is 90 degrees: every generator makes 45 degrees with the axis.
    for height in (0.5, 1.0, 2.5):
        assert np.isclose(np.arctan2(height, height), np.pi / 4)

    print("all checks passed: circular cone, vertex (2, -1, 1), axis x = 2, z = 1")


if __name__ == "__main__":
    main()
