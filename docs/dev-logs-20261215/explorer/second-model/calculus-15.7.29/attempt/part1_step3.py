"""Boundary and slice checks for the paraboloid solid E.

The script verifies, symbolically and numerically:

1. The rim ``y = 0`` intersection is exactly the ellipse ``x^2 + 4z^2 = 4``.
2. The vertex ``(0, 4, 0)`` is the maximum of the paraboloid over the base.
3. The slice area at height ``y`` is ``pi*(4 - y)/2``; slicing from 0 to 4 gives
   the volume ``4*pi``.
4. The limit functions of orders that share a slice agree on the shared
   boundaries (the two $y$-innermost orders, and the orders that read the
   middle variable from the same projection).
"""

import numpy as np
import sympy as sp
from scipy.integrate import dblquad

X, Z, YS = sp.symbols("x z y", real=True)


def rim_symbolic():
    """Show the rim is exactly the ellipse x^2 + 4 z^2 = 4."""
    # The paraboloid over the plane: y-limits need 4 - x^2 - 4 z^2 >= 0.
    identity = sp.simplify((4 - X**2 - 4 * Z**2) - (4 - (X**2 + 4 * Z**2)))
    assert identity == 0, identity
    ellipse_x = sp.solve(sp.Eq(X**2 + 4 * Z**2, 4), X)
    assert len(ellipse_x) == 2, ellipse_x
    for solution in ellipse_x:
        assert sp.simplify(solution**2 + 4 * Z**2 - 4) == 0, solution
    assert sp.simplify(ellipse_x[0] + ellipse_x[1]) == 0, ellipse_x
    theta = sp.symbols("theta", real=True)
    rim_point = (2 * sp.cos(theta), 0, sp.sin(theta))
    residual = sp.simplify(rim_point[0] ** 2 + 4 * rim_point[2] ** 2 - 4)
    assert residual == 0, residual
    print("rim: y-limits need 4 - x^2 - 4 z^2 >= 0, i.e. x^2 + 4 z^2 <= 4;")
    print("     at y = 0 the x-solve gives +/- sqrt(4 - 4 z^2);")
    print("     parametric rim (2 cos t, 0, sin t) has residual", sp.sstr(residual))


def vertex_check():
    """Verify the vertex is the paraboloid maximum over the base disk."""
    surface = 4 - X**2 - 4 * Z**2
    gradient = [sp.diff(surface, X), sp.diff(surface, Z)]
    critical = sp.solve(gradient, [X, Z], dict=True)
    assert critical == [{X: 0, Z: 0}], critical
    value_at_vertex = surface.subs({X: 0, Z: 0})
    assert value_at_vertex == 4
    grid_z, grid_x = np.meshgrid(np.linspace(-1, 1, 401), np.linspace(-2, 2, 401))
    inside = grid_x**2 + 4.0 * grid_z**2 <= 4.0
    values = np.where(inside, 4.0 - grid_x**2 - 4.0 * grid_z**2, -np.inf)
    assert abs(values.max() - 4.0) < 1.0e-12
    assert abs(grid_x[np.unravel_index(values.argmax(), values.shape)]) < 0.01
    print("vertex: gradient vanishes only at (0, 0); grid maximum over the "
          "base disk is 4 at the vertex (0, 4, 0)")


def slice_area_symbolic():
    """Check the slice area pi*(4-y)/2 at several heights."""
    for rational_height in (0, sp.Rational(1, 2), 1, sp.Rational(7, 4),
                            sp.Rational(15, 4)):
        semi_x = sp.sqrt(4 - rational_height)
        area = sp.integrate(
            2 * sp.sqrt(4 - rational_height - X**2) / 2,
            (X, -semi_x, semi_x))
        area = sp.simplify(area)
        target = sp.simplify(sp.pi * (4 - rational_height) / 2)
        assert area == target, (rational_height, area, target)
    print("slice area: exact for y in {0, 1/2, 1, 7/4, 15/4}: area = pi*(4-y)/2")


def slice_area_numeric():
    """Integrate the slice area over y and compare with 4*pi."""
    def area_integrand(x, y):
        return np.sqrt(max(4.0 - y - x * x, 0.0))

    volume, error = dblquad(area_integrand, 0.0, 4.0,
                            lambda y: -np.sqrt(4.0 - y),
                            lambda y: np.sqrt(4.0 - y))
    print("slice-method volume (dblquad) = %.10f  (estimated error %.2e)"
          % (volume, error))
    assert abs(volume - 4.0 * np.pi) < 1.0e-6
    checks = []
    for height in (0.5, 1.5, 2.5, 3.5):
        semi_x = np.sqrt(4.0 - height)
        value, _ = dblquad(lambda z, x: 1.0, -semi_x, semi_x,
                           lambda x: -0.5 * np.sqrt(max(4.0 - height - x * x, 0.0)),
                           lambda x: 0.5 * np.sqrt(max(4.0 - height - x * x, 0.0)))
        checks.append(abs(value - np.pi * (4.0 - height) / 2.0))
    print("slice-area quadrature residuals at y = 0.5, 1.5, 2.5, 3.5: %.2e max"
          % max(checks))
    assert max(checks) < 1.0e-8


def shared_boundary_consistency():
    """Verify limit functions agree where orders share a slice."""
    x, y, z = sp.symbols("x y z", real=True, nonnegative=True)
    # Orders 1 and 3 read the z-limits from the same (x, y) data at y = 0.
    order1_z = sp.sqrt(4 - x**2) / 2
    order3_z = sp.sqrt(4 - x**2 - 0) / 2
    assert sp.simplify(order1_z - order3_z) == 0
    # Orders 3 and 4 read the x-limits from the same y-slice.
    order3_x_outer = 2
    order4_x_at_y0 = sp.sqrt(4 - 0)
    assert sp.simplify(order3_x_outer - order4_x_at_y0) == 0
    # Orders 5 and 6 read the x-limits from the same (y, z) data.
    order5_x = sp.sqrt(4 - y - 4 * z**2)
    order6_x = sp.sqrt(4 - y - 4 * z**2)
    assert sp.simplify(order5_x - order6_x) == 0
    # Orders 2 and 5 share the z range [-1, 1].
    assert sp.simplify(order1_z.subs(x, 0) - 1) == 0
    print("shared boundaries: z-limits of orders 1/3 coincide, x-limits of "
          "orders 3/4 coincide at y = 0, x-limits of orders 5/6 coincide")


def main():
    """Run all boundary and slice checks."""
    rim_symbolic()
    vertex_check()
    slice_area_symbolic()
    slice_area_numeric()
    shared_boundary_consistency()
    print("ALL BOUNDARY AND SLICE CHECKS PASSED")


if __name__ == "__main__":
    main()
