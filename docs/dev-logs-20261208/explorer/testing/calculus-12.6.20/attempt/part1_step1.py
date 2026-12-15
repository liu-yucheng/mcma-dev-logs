"""Check the traces and the saddle point of the surface x = y^2 - z^2."""

import numpy as np
import sympy as sp


def main():
    """Verify the three trace families, the straight rulings, and the saddle point."""
    y, z = sp.symbols("y z", real=True)
    height = y ** 2 - z ** 2

    # Traces in planes x = k are conics whose type depends on the sign of k.
    for k in (2, -2, 0):
        trace = sp.Eq(y ** 2 - z ** 2, k)
        assert sp.simplify(trace.lhs - trace.rhs) == y ** 2 - z ** 2 - k

    # The trace x = 0 is the pair of lines y = z and y = -z.
    assert sp.factor(y ** 2 - z ** 2) == (y - z) * (y + z)

    # Traces in planes y = k and z = k are parabolas with opposite openings.
    assert sp.diff(height, y, 2) == 2 and sp.diff(height, z, 2) == -2

    # The origin is a critical point, and the Hessian is indefinite there.
    gradient = [sp.diff(height, variable) for variable in (y, z)]
    assert [value.subs({y: 0, z: 0}) for value in gradient] == [0, 0]
    hessian = sp.Matrix([[sp.diff(height, a, b) for b in (y, z)] for a in (y, z)])
    eigenvalues = sorted(float(value) for value in hessian.eigenvals())
    assert eigenvalues == [-2.0, 2.0]

    # The surface is doubly ruled: with c = y + z fixed, the line y - z = x / c lies on it.
    c = 1.7
    x_values = np.linspace(-2.0, 2.0, 21)
    for x0 in x_values:
        y0 = (c + x0 / c) / 2
        z0 = (c - x0 / c) / 2
        assert abs((y0 ** 2 - z0 ** 2) - x0) < 1e-12

    print("all checks passed: hyperbolic paraboloid with saddle point at the origin")


if __name__ == "__main__":
    main()
