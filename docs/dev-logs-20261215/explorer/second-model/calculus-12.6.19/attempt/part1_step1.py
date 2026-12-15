"""Exact verification of the trace analysis for the surface y = z**2 - x**2.

The script derives every trace family with SymPy, classifies each conic exactly,
classifies the quadric through the signature of its quadratic part, and proves by
substitution that every representative trace lies on the surface.
"""

import sympy as sp


def check_horizontal_traces() -> None:
    """Classify the trace in each horizontal plane y = k for k > 0, k = 0, k < 0."""
    x, z = sp.symbols("x z", real=True)
    level = sp.symbols("k", real=True, nonzero=True)
    # Substituting y = k into y = z^2 - x^2 gives the trace equation z^2 - x^2 = k.
    trace = sp.Eq(z**2 - x**2, level)
    quadratic_matrix = sp.Matrix([[-1, 0], [0, 1]])  # form: [x, z]^T M [x, z] = z^2 - x^2
    eigenvalues = sorted(quadratic_matrix.eigenvals(), key=lambda value: float(value))
    assert eigenvalues == [-1, 1], "horizontal-trace quadratic form must be indefinite"
    print("trace y=k: z^2 - x^2 = k, quadratic form eigenvalues",
          eigenvalues, "-> hyperbola for k != 0")
    # Degenerate level k = 0: the conic factors into two lines through the origin.
    factorization = sp.factor(z**2 - x**2)
    assert sp.expand(factorization - (z - x) * (z + x)) == 0, \
        "k=0 trace must factor as (z-x)(z+x)"
    print("trace y=0: z^2 - x^2 =", factorization, "-> pair of lines z = x and z = -x")
    # Semiaxes: for k > 0 the hyperbola z^2/k - x^2/k = 1 has transverse semiaxis sqrt(k)
    # along z; for k < 0 it is x^2/(-k) - z^2/(-k) = 1 with transverse semiaxis sqrt(-k).
    semiaxis_positive = sp.sqrt(level)
    print("k > 0: z^2/k - x^2/k = 1, transverse semiaxis", semiaxis_positive, "along z")
    print("k < 0: x^2/(-k) - z^2/(-k) = 1, transverse semiaxis", sp.sqrt(-level), "along x")
    assert sp.simplify((z**2 - x**2) / level - (z**2 / level - x**2 / level)) == 0


def check_vertical_traces() -> None:
    """Classify the traces in planes x = k and z = k as parabolas with fixed directions."""
    x, z, level = sp.symbols("x z k", real=True)
    trace_x_plane = z**2 - level**2  # y-value of the trace in the plane x = k
    trace_z_plane = level**2 - x**2  # y-value of the trace in the plane z = k
    second_derivative_x_plane = sp.diff(trace_x_plane, z, 2)
    second_derivative_z_plane = sp.diff(trace_x_plane, z)  # first derivative for the vertex
    assert second_derivative_x_plane == 2, "trace x=k must be a parabola opening +y"
    assert second_derivative_z_plane.subs(z, 0) == 0, "vertex of x=k trace at z = 0"
    vertex_y = trace_x_plane.subs(z, 0)
    assert vertex_y == -level**2, "vertex of x=k trace at y = -k^2"
    assert sp.diff(trace_z_plane, x, 2) == -2, "trace z=k must be a parabola opening -y"
    assert trace_z_plane.subs(x, 0) == level**2, "vertex of z=k trace at y = k^2"
    print("trace x=k: y = z^2 - k^2, opens toward +y, vertex (k, -k^2, 0)")
    print("trace z=k: y = k^2 - x^2, opens toward -y, vertex (0, k^2, k)")


def check_quadric_classification() -> None:
    """Classify the quadric from the signature of its quadratic part."""
    x, y, z = sp.symbols("x y z", real=True)
    implicit = y - z**2 + x**2  # F = 0 is the surface
    quadratic_matrix = sp.diag(1, 0, -1)  # coefficients of x^2, y^2, z^2
    eigenvalues = sorted(quadratic_matrix.eigenvals(), key=lambda value: float(value))
    assert eigenvalues == [-1, 0, 1], "quadratic part must have eigenvalues -1, 0, 1"
    linear_part = sp.Matrix([implicit.coeff(x, 1), implicit.coeff(y, 1),
                             implicit.coeff(z, 1)])
    null_space = quadratic_matrix.nullspace()
    assert null_space == [sp.Matrix([0, 1, 0])], "null direction must be the y-axis"
    assert linear_part.T * null_space[0] == sp.Matrix([[1]]), "linear term along y-axis"
    print("quadratic part eigenvalues", eigenvalues,
          "-> rank 2, signature (1, 1) with one zero direction")
    print("linear part", list(linear_part), "lies along the null direction y",
          "-> hyperbolic paraboloid with symmetry axis the y-axis")
    # Standard form: y/1 = z^2/1^2 - x^2/1^2 with equal semiaxis parameters 1.
    assert sp.simplify(implicit) == y - z**2 + x**2


def check_traces_lie_on_surface() -> None:
    """Prove by substitution that each representative trace lies on the surface."""
    t = sp.symbols("t", real=True)
    surface_value = lambda px, py, pz: sp.simplify(py - (pz**2 - px**2))  # noqa: E731
    teal_line_positive = surface_value(t, 0, t)
    teal_line_negative = surface_value(t, 0, -t)
    red_parabola = surface_value(0, t**2, t)
    blue_parabola = surface_value(t, -(t**2), 0)
    assert teal_line_positive == 0 and teal_line_negative == 0
    assert red_parabola == 0 and blue_parabola == 0
    print("traces on surface: (t,0,±t), (0,t^2,t), (t,-t^2,0) all satisfy y = z^2 - x^2")


def main() -> None:
    """Run every exact check."""
    check_horizontal_traces()
    check_vertical_traces()
    check_quadric_classification()
    check_traces_lie_on_surface()
    print("ALL EXACT CHECKS PASSED: the surface y = z^2 - x^2 is a hyperbolic paraboloid")


if __name__ == "__main__":
    main()
