"""Verify the classification and traces of the surface x^2 + z^2 = 1.

The script checks the quadratic form, the parametrization, the trace families,
and independent numerical samples. It prints each verified result.
"""

import numpy as np
import sympy as sp


def verify_quadratic_form() -> None:
    """Compute the eigenvalues and the axis of the quadratic form."""
    quadratic_form = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 1]])
    eigenvalues = quadratic_form.eigenvals()
    nullspace = quadratic_form.nullspace()
    assert len(nullspace) == 1
    assert nullspace[0] == sp.Matrix([0, 1, 0])
    assert eigenvalues == {0: 1, 1: 2}
    numeric = np.linalg.eigvalsh(np.array(quadratic_form, dtype=float))
    assert np.allclose(np.sort(numeric), [0.0, 1.0, 1.0])
    print("Quadratic form eigenvalues:", eigenvalues)
    print("Axis from the nullspace:", list(nullspace[0]))
    print("Numerical eigenvalues:", np.round(np.sort(numeric), 12))


def verify_parametrization() -> None:
    """Verify that r(theta, y) lies on the surface with a regular tangent frame."""
    theta, y = sp.symbols("theta y", real=True)
    x, z = sp.cos(theta), sp.sin(theta)
    residual = sp.simplify(x**2 + z**2 - 1)
    assert residual == 0
    r_theta = sp.Matrix([sp.diff(x, theta), 0, sp.diff(z, theta)])
    r_y = sp.Matrix([0, 1, 0])
    normal = r_theta.cross(r_y)
    assert sp.simplify(normal - sp.Matrix([-sp.cos(theta), 0, -sp.sin(theta)])) == sp.Matrix([0, 0, 0])
    gradient = sp.Matrix([2 * x, 0, 2 * z])
    tangent_theta = sp.simplify(gradient.dot(r_theta))
    tangent_y = sp.simplify(gradient.dot(r_y))
    assert tangent_theta == 0
    assert tangent_y == 0
    print("Parametrization residual:", residual)
    print("r_theta x r_y =", list(normal))
    print("Gradient dot r_theta =", tangent_theta)
    print("Gradient dot r_y =", tangent_y)
    assert normal[1] == 0
    print("The normal has no y component, so the surface is ruled by lines parallel to the y-axis.")


def verify_traces() -> None:
    """Check the three families of traces with SymPy and numerically."""
    x, y, z, k = sp.symbols("x y z k", real=True)
    surface = x**2 + z**2 - 1
    assert sp.simplify(surface.subs(y, k) - (x**2 + z**2 - 1)) == 0
    trace_x = sp.solve(surface.subs(x, k), z)
    trace_z = sp.solve(surface.subs(z, k), x)
    assert set(trace_x) == {-sp.sqrt(1 - k**2), sp.sqrt(1 - k**2)}
    assert set(trace_z) == {-sp.sqrt(1 - k**2), sp.sqrt(1 - k**2)}
    print("Trace y = k:", sp.Eq(x**2 + z**2, 1))
    print("Trace x = k: z =", trace_x)
    print("Trace z = k: x =", trace_z)

    assert abs(complex(trace_x[0].subs(k, 0.3).evalf())) < 1.0
    assert abs(complex(trace_x[0].subs(k, 0.6).evalf())) < 1.0
    values = np.linspace(-1.0, 1.0, 2001)
    z_values = np.sqrt(np.clip(1.0 - values**2, 0.0, None))
    assert np.max(np.abs(values**2 + z_values**2 - 1.0)) < 1e-12
    print("Maximum residual on sampled x = k trace:", float(np.max(np.abs(values**2 + z_values**2 - 1.0))))


def verify_numerically() -> None:
    """Sample the parametrization and measure the distance to the y-axis."""
    generator = np.random.default_rng(20261215)
    theta = generator.uniform(0.0, 2.0 * np.pi, 20000)
    y = generator.uniform(-5.0, 5.0, 20000)
    x = np.cos(theta)
    z = np.sin(theta)
    residual = x**2 + z**2 - 1.0
    distance = np.sqrt(x**2 + z**2)
    assert np.max(np.abs(residual)) < 1e-12
    assert np.max(np.abs(distance - 1.0)) < 1e-12
    assert np.max(np.abs(x)) <= 1.0 + 1e-12
    assert np.max(np.abs(z)) <= 1.0 + 1e-12
    print("Random samples:", theta.size)
    print("Maximum equation residual:", float(np.max(np.abs(residual))))
    print("Maximum radial error:", float(np.max(np.abs(distance - 1.0))))
    print("All samples satisfy |x| <= 1 and |z| <= 1.")


def main() -> None:
    """Run all checks."""
    verify_quadratic_form()
    verify_parametrization()
    verify_traces()
    verify_numerically()
    print("All symbolic and numerical checks passed.")


if __name__ == "__main__":
    main()
