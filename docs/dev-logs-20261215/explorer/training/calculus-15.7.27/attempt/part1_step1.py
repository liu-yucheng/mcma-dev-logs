"""Verify the bounding surfaces, vertices, and volume of the solid exactly.

The iterated integral is
    integral from x=0 to 1 of integral from z=0 to 1-x
    of integral from y=0 to 2-2z of 1 dy dz dx.
This script uses SymPy to evaluate the integral in the given order and to check
the plane equations that define the five faces of the solid.
"""

import sympy as sym

X = sym.Symbol("x", real=True)
Y = sym.Symbol("y", real=True)
Z = sym.Symbol("z", real=True)

VERTICES = [
    sym.Matrix([0, 0, 0]),
    sym.Matrix([1, 0, 0]),
    sym.Matrix([0, 2, 0]),
    sym.Matrix([1, 2, 0]),
    sym.Matrix([0, 0, 1]),
]

FACES = {
    "base z=0": (Z, 0),
    "back x=0": (X, 0),
    "back y=0": (Y, 0),
    "side x+z=1": (X + Z, 1),
    "top y+2z=2": (Y + 2 * Z, 2),
}


def evaluate_iterated_integral():
    """Evaluate the iterated integral in the order y, z, x."""
    inner = sym.integrate(sym.Integer(1), (Y, 0, 2 - 2 * Z))
    middle = sym.integrate(inner, (Z, 0, 1 - X))
    outer = sym.integrate(middle, (X, 0, 1))
    return sym.simplify(inner), sym.simplify(middle), sym.simplify(outer)


def check_solid():
    """Check every vertex against every inequality of the solid."""
    for index, vertex in enumerate(VERTICES):
        xv, yv, zv = vertex
        assert xv >= 0 and yv >= 0 and zv >= 0
        assert xv + zv <= 1
        assert yv + 2 * zv <= 2
        print("vertex", index, tuple(vertex), "satisfies all inequalities")
    for name, (expression, value) in FACES.items():
        on_face = [
            tuple(vertex)
            for vertex in VERTICES
            if sym.simplify(expression.subs({X: vertex[0], Y: vertex[1], Z: vertex[2]}) - value) == 0
        ]
        print(name, "contains", len(on_face), "vertices:", on_face)


def main():
    """Run the exact checks and print the verified quantities."""
    inner, middle, outer = evaluate_iterated_integral()
    print("inner integral =", inner)
    print("middle integral =", middle, "=", sym.factor(middle))
    print("outer integral =", outer)
    assert sym.simplify(inner - (2 - 2 * Z)) == 0
    assert sym.simplify(middle - (1 - X**2)) == 0
    assert sym.simplify(outer - sym.Rational(2, 3)) == 0
    check_solid()
    base_area = sym.Integer(1) * sym.Integer(2)
    height = sym.Integer(1)
    pyramid_volume = base_area * height / 3
    print("rectangular pyramid volume =", pyramid_volume)
    assert pyramid_volume == outer
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
