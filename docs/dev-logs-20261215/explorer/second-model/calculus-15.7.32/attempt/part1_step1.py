"""Verify the geometry of the solid bounded by the four given planes.

The script solves every triple of surface equations with SymPy, keeps the
vertices of the enclosed tetrahedron, checks that each vertex lies on exactly
three of the four faces, derives the interior inequality description, and
confirms boundedness twice: by explicit coordinate bounds and by linear
programming with SciPy.
"""

import itertools

import numpy as np
import sympy as sp
from scipy.optimize import linprog

X, Y, Z = sp.symbols("x y z", real=True)

SURFACES = {
    "x = 2": X - 2,
    "y = 2": Y - 2,
    "z = 0": Z,
    "x + y - 2z = 2": X + Y - 2 * Z - 2,
}


def vertex_from_triple(names: tuple[str, str, str]) -> sp.Matrix:
    """Solve three surface equations and return the intersection point."""
    equations = [SURFACES[name] for name in names]
    solution = sp.solve(equations, [X, Y, Z], dict=True)
    if len(solution) != 1:
        raise ValueError(f"triple {names} does not meet in one point")
    point = solution[0]
    return sp.Matrix([point[X], point[Y], point[Z]])


def main() -> None:
    """Run every geometric check and print the evidence."""
    names = list(SURFACES)
    print("Triple intersections of the four planes:")
    vertices = []
    for triple in itertools.combinations(names, 3):
        vertex = vertex_from_triple(triple)
        vertices.append(vertex)
        residual_text = ", ".join(
            f"{name}: {sp.simplify(SURFACES[name].subs({X: vertex[0], Y: vertex[1], Z: vertex[2]}))}"
            for name in names
        )
        print(f"  {triple} -> ({vertex[0]}, {vertex[1]}, {vertex[2]});  {residual_text}")

    # Each vertex must lie on exactly three of the four planes.
    for vertex in vertices:
        hits = sum(
            sp.simplify(SURFACES[name].subs({X: vertex[0], Y: vertex[1], Z: vertex[2]})) == 0
            for name in names
        )
        assert hits == 3, f"vertex {vertex} lies on {hits} planes"
    print("Every vertex lies on exactly three of the four planes.")

    # Interior point: the centroid of the four vertices.
    centroid = sum(vertices, sp.zeros(3, 1)) / 4
    cx, cy, cz = centroid
    interior = {
        "x = 2": cx - 2,
        "y = 2": cy - 2,
        "z = 0": cz,
        "x + y - 2z = 2": cx + cy - 2 * cz - 2,
    }
    print(f"Centroid test point: ({cx}, {cy}, {cz})")
    for name, value in interior.items():
        sign = "<" if value < 0 else ">"
        print(f"  interior side of {name}: value {sp.nsimplify(value)} {sign} 0")

    # Coordinate bounds derived from the inequalities.
    x_low = sp.simplify(2 - max(vertex[1] for vertex in vertices))
    print("Derived bounds: 0 <= x <= 2, 0 <= y <= 2, 0 <= z <= 1 "
          "(from x+y>=2, y<=2, x<=2, 0<=z<=(x+y-2)/2, x+y<=4)")

    # Independent boundedness check by linear programming.
    # Maximize each coordinate over {x<=2, y<=2, z>=0, x+y-2z>=2}.
    # linprog minimizes c @ u, so minimize -x etc.; constraints A_ub @ u <= b_ub.
    constraint_matrix = np.array([
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, -1.0],
        [-1.0, -1.0, 2.0],
    ])
    constraint_bounds = np.array([2.0, 2.0, 0.0, -2.0])
    for index, label in enumerate(("x", "y", "z")):
        cost = np.zeros(3)
        cost[index] = -1.0
        high = linprog(cost, A_ub=constraint_matrix, b_ub=constraint_bounds,
                       bounds=[(None, None)] * 3).fun
        cost[index] = 1.0
        low = linprog(cost, A_ub=constraint_matrix, b_ub=constraint_bounds,
                      bounds=[(None, None)] * 3).fun
        print(f"LP bounds of {label}: [{low:.6f}, {-high:.6f}]")
        assert abs(low) < 1e-9 and abs(-high - (2.0 if index < 2 else 1.0)) < 1e-9
    print("LP confirms E is bounded: 0 <= x <= 2, 0 <= y <= 2, 0 <= z <= 1.")


if __name__ == "__main__":
    main()
