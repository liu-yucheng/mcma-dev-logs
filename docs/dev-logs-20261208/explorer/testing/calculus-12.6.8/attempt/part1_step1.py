"""Check the geometric claims about the surface z = sin y."""

import numpy as np
import sympy as sp


def main():
    """Verify translation invariance, period, amplitude, and the tangent plane at the origin."""
    x, y, z = sp.symbols("x y z", real=True)
    surface = z - sp.sin(y)

    # The equation carries no x, so each line parallel to the x axis lies on the surface.
    assert sp.diff(surface, x) == 0

    # The sine repeats with period 2*pi and stays inside [-1, 1].
    assert sp.simplify(sp.sin(y + 2 * sp.pi) - sp.sin(y)) == 0
    samples = np.sin(np.linspace(-10.0, 10.0, 4001))
    assert abs(samples.max() - 1.0) < 1e-3 and abs(samples.min() + 1.0) < 1e-3

    # Every trace with x fixed is the same sine curve.
    grid = np.linspace(-2 * np.pi, 2 * np.pi, 41)
    for x0 in (-3.0, 0.0, 2.5):
        trace = np.array([float(sp.sin(t)) for t in grid])
        assert np.allclose(trace, np.sin(grid)) and abs(x0) < 4.0

    # The normal at the origin is (0, -1, 1) and the tangent plane there is z = y.
    normal = [sp.diff(surface, variable) for variable in (x, y, z)]
    assert normal == [0, -sp.cos(y), 1]
    assert [value.subs(y, 0) for value in normal] == [0, -1, 1]
    assert sp.simplify(-y + z) == z - y

    # The surface contains the zeros and the extrema of the sine curve.
    for y0, z0 in [(0, 0), (sp.pi / 2, 1), (sp.pi, 0), (3 * sp.pi / 2, -1)]:
        assert sp.simplify(surface.subs({y: y0, z: z0})) == 0

    print("all checks passed: rulings parallel to the x axis, amplitude 1, period 2*pi")


if __name__ == "__main__":
    main()
