"""Check the completed square form and the one-sheet geometry."""

import numpy as np
import sympy as sp


def main():
    """Verify the reduced equation, the centre, the waist circle, and the traces."""
    x, y, z = sp.symbols("x y z", real=True)
    equation = x ** 2 - y ** 2 + z ** 2 - 2 * x + 2 * y + 4 * z + 2
    reduced = (x - 1) ** 2 + (z + 2) ** 2 - (y - 1) ** 2

    assert sp.expand(reduced - equation) == 2
    assert reduced.subs({x: 1, y: 1, z: -2}) == 0

    # Every horizontal trace is a circle of radius sqrt(2 + (y - 1)^2), never empty.
    for y0 in (-3.0, 1.0, 4.0):
        radius = np.sqrt(2.0 + (y0 - 1.0) ** 2)
        assert radius >= np.sqrt(2.0)
        samples = np.linspace(0.0, 2 * np.pi, 36)
        points = np.array([1 + radius * np.cos(samples), np.full_like(samples, y0),
                           -2 + radius * np.sin(samples)])
        residual = (points[0] - 1) ** 2 + (points[2] + 2) ** 2 - (y0 - 1) ** 2 - 2
        assert np.allclose(residual, 0.0)

    # The smallest circle is the waist at y = 1, so the surface is one connected sheet.
    radii = [np.sqrt(2.0 + (value - 1.0) ** 2) for value in np.linspace(-5, 5, 101)]
    assert np.isclose(min(radii), np.sqrt(2.0)) and max(radii) > 5.0

    # The traces x = 1 and z = -2 are hyperbolas.
    assert sp.simplify(sp.expand(reduced.subs(x, 1)) - ((z + 2) ** 2 - (y - 1) ** 2)) == 0
    assert sp.simplify(sp.expand(reduced.subs(z, -2)) - ((x - 1) ** 2 - (y - 1) ** 2)) == 0

    print("all checks passed: hyperboloid of one sheet, centre (1, 1, -2), axis parallel to y")


if __name__ == "__main__":
    main()
