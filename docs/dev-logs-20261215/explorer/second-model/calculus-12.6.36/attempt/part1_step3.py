"""Verify the traces of the hyperboloid of one sheet.

Checked here:
- the circle trace in every plane ``y = k`` with radius ``sqrt(2 + (k-1)^2)``;
- the axial hyperbola in the plane ``z = -2`` and the congruent one in ``x = 1``;
- the four vertex points and the center substituted into the original equation;
- the vanishing distance from the hyperbola to its asymptotes;
- the degenerate line sections in the planes ``x = 1 +- sqrt(2)`` and
  ``z = -2 +- sqrt(2)``, each a pair of rulings.
"""

import numpy as np
import sympy as sp


def circle_residual(k_value: float, sample_count: int = 500) -> float:
    """Return the max equation residual on the circle trace in y = k_value."""
    angles = np.linspace(0.0, 2.0 * np.pi, sample_count)
    radius = np.sqrt(2.0 + (k_value - 1.0) ** 2)
    x = 1.0 + radius * np.cos(angles)
    y = np.full(sample_count, k_value)
    z = -2.0 + radius * np.sin(angles)
    residual = np.abs((x - 1.0) ** 2 - (y - 1.0) ** 2 + (z + 2.0) ** 2 - 2.0)
    return float(residual.max())


def hyperbola_residual(plane: str, sample_count: int = 500) -> float:
    """Return the max residual on the axial hyperbola in plane z = -2 or x = 1."""
    parameter = np.linspace(-8.0, 8.0, sample_count)
    radical = np.sqrt(2.0 + (parameter - 1.0) ** 2)
    if plane == "z = -2":
        x = 1.0 + radical
        y = parameter
        z = np.full(sample_count, -2.0)
    else:
        x = np.full(sample_count, 1.0)
        y = parameter
        z = -2.0 + radical
    residual = np.abs((x - 1.0) ** 2 - (y - 1.0) ** 2 + (z + 2.0) ** 2 - 2.0)
    return float(residual.max())


def vertex_values() -> dict[str, sp.Expr]:
    """Substitute the four vertices and the center into the original equation."""
    x, y, z = sp.symbols("x y z", real=True)
    expression = x**2 - y**2 + z**2 - 2 * x + 2 * y + 4 * z + 2
    root = sp.sqrt(2)
    points = {
        "vertex (1+sqrt(2), 1, -2)": (1 + root, 1, -2),
        "vertex (1-sqrt(2), 1, -2)": (1 - root, 1, -2),
        "vertex (1, 1, -2+sqrt(2))": (1, 1, -2 + root),
        "vertex (1, 1, -2-sqrt(2))": (1, 1, -2 - root),
        "center (1, 1, -2)": (1, 1, -2),
    }
    return {
        name: sp.simplify(expression.subs({x: px, y: py, z: pz}))
        for name, (px, py, pz) in points.items()
    }


def asymptote_distance(y_value: float) -> sp.Expr:
    """Return the exact distance from the right hyperbola branch to x - 1 = y - 1."""
    root = sp.sqrt(2 + (sp.Integer(y_value) - 1) ** 2)
    return sp.simplify(((1 + root) - y_value) / sp.sqrt(2))


def line_section_residual(shift_axis: str, side: int) -> sp.Expr:
    """Return the exact residual on one ruling pair in a tangent plane.

    The plane ``x = 1 +- sqrt(2)`` (or ``z = -2 +- sqrt(2)``) cuts the surface
    in the pair of lines ``z + 2 = +- (y - 1)`` (or ``x - 1 = +- (y - 1)``).
    """
    s = sp.symbols("s", real=True)
    root = sp.sqrt(2)
    if shift_axis == "x":
        point = (1 + side * root, 1 + s, -2 + s)
        point_anti = (1 + side * root, 1 + s, -2 - s)
    else:
        point = (1 + s, 1 + s, -2 + side * root)
        point_anti = (1 - s, 1 + s, -2 + side * root)
    x, y, z = sp.symbols("x y z", real=True)
    expression = x**2 - y**2 + z**2 - 2 * x + 2 * y + 4 * z + 2
    residual = sp.simplify(expression.subs({x: point[0], y: point[1], z: point[2]}))
    residual_anti = sp.simplify(
        expression.subs({x: point_anti[0], y: point_anti[1], z: point_anti[2]}))
    return sp.simplify(residual + residual_anti)


def main() -> None:
    """Run every trace check and print the verdicts."""
    k_values = (-3.0, -1.0, 0.0, 1.0, 2.5, 5.0)
    circle_checks = {k: circle_residual(k) for k in k_values}
    hyper_z = hyperbola_residual("z = -2")
    hyper_x = hyperbola_residual("x = 1")
    values = vertex_values()
    distances = [float(asymptote_distance(y)) for y in (1.0, 2.0, 5.0, 20.0)]
    s = sp.symbols("s", positive=True)
    distance_expression = (sp.sqrt(2 + (s - 1) ** 2) - (s - 1)) / sp.sqrt(2)
    limit_value = sp.simplify(sp.limit(distance_expression, s, sp.oo))
    line_sections = [line_section_residual("x", side) for side in (1, -1)]
    line_sections += [line_section_residual("z", side) for side in (1, -1)]
    print("circle residuals        : "
          + ", ".join(f"y={k}: {value:.2e}" for k, value in circle_checks.items()))
    print(f"hyperbola z=-2 residual : {hyper_z:.3e}")
    print(f"hyperbola x=1  residual : {hyper_x:.3e}")
    for name, value in values.items():
        print(f"{name:28s}: {value}")
    print(f"asymptote distances     : {distances}")
    print(f"asymptote distance limit: {limit_value}")
    print(f"line-section residuals  : {[str(value) for value in line_sections]}")
    assert all(value < 1e-9 for value in circle_checks.values())
    assert hyper_z < 1e-9 and hyper_x < 1e-9
    for name, value in values.items():
        if "center" in name:
            assert value == -2, name
        else:
            assert value == 0, name
    assert all(b < a for a, b in zip(distances, distances[1:]))
    assert limit_value == 0
    assert all(value == 0 for value in line_sections)
    print("PASS: circles, axial hyperbolas, vertices, asymptotes, line sections verified.")


if __name__ == "__main__":
    main()
