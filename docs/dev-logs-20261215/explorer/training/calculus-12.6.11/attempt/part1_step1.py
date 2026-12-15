"""Verify the coordinate traces and the standard form of the surface with SymPy."""

import sympy as sp


def main() -> None:
    """Compute the traces and the quadratic-form classification exactly."""
    x, y, z, k, b, c = sp.symbols("x y z k b c", real=True)
    surface = sp.Eq(x, y**2 + 4 * z**2)
    relation = sp.expand(y**2 + 4 * z**2 - x)

    trace_z_zero = sp.solve(surface.subs(z, 0), x)[0]
    trace_y_zero = sp.solve(surface.subs(y, 0), x)[0]
    trace_x_level = sp.simplify((y**2 + 4 * z**2 - k).subs(k, 2))
    parallel_y_trace = sp.simplify(surface.subs(y, b).rhs)
    parallel_z_trace = sp.simplify(surface.subs(z, c).rhs)

    standard_form = sp.Eq(x, y**2 / 1**2 + z**2 / sp.Rational(1, 2) ** 2)
    cross_matrix = sp.Matrix([[1, 0], [0, 4]])
    eigenvalues = list(cross_matrix.eigenvals().keys())

    assert trace_z_zero == y**2
    assert trace_y_zero == 4 * z**2
    assert sp.simplify(trace_x_level - y**2 - 4 * z**2 + 2) == 0
    assert parallel_y_trace == b**2 + 4 * z**2
    assert parallel_z_trace == y**2 + 4 * c**2
    assert sp.simplify(standard_form.rhs - (y**2 + 4 * z**2)) == 0
    assert set(eigenvalues) == {1, 4}
    assert all(value > 0 for value in eigenvalues)

    no_negative_level = sp.ask(
        sp.Q.nonnegative(y**2 + 4 * z**2), sp.Q.real(y) & sp.Q.real(z)
    )
    assert no_negative_level is True

    print("surface:", surface)
    print("z = 0 trace:", sp.Eq(x, trace_z_zero))
    print("y = 0 trace:", sp.Eq(x, trace_y_zero))
    print("x = k > 0 trace: y^2 + 4z^2 = k, semiaxes sqrt(k) and sqrt(k)/2")
    print("y = b trace:", sp.Eq(x, parallel_y_trace))
    print("z = c trace:", sp.Eq(x, parallel_z_trace))
    print("standard form:", standard_form)
    print("transverse quadratic-form eigenvalues:", eigenvalues)
    print("no real trace exists for x < 0: y^2 + 4z^2 is nonnegative")


if __name__ == "__main__":
    main()
