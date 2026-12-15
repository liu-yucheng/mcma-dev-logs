"""Exact SymPy verification for the reduced cone equation (Stewart 12.6 #35).

The script completes the square symbolically, compares the standard form with
the original polynomial, solves for the two nappes, and confirms that the
vertex is the unique singular point of the surface.
"""

import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)

ORIGINAL = X**2 - Y**2 + Z**2 - 4 * X - 2 * Y - 2 * Z + 4
STANDARD = (X - 2)**2 - (Y + 1)**2 + (Z - 1)**2


def check_expand_matches() -> None:
    """Confirm the standard form expands exactly to the original polynomial."""
    difference = sp.expand(STANDARD - ORIGINAL)
    print("expanded difference:", difference)
    assert sp.simplify(difference) == 0, "standard form does not match original"
    print("PASS: (x-2)^2-(y+1)^2+(z-1)^2 expands to the original polynomial")


def check_shifted_variables() -> None:
    """Complete the square by substitution and read off the shifted equation."""
    U, V, W = sp.symbols("u v w", real=True)
    shifted = sp.expand(ORIGINAL.subs({X: U + 2, Y: V - 1, Z: W + 1}))
    print("shifted equation:", shifted)
    assert shifted == U**2 - V**2 + W**2, "shifted form is not u^2-v^2+w^2"
    print("PASS: with u=x-2, v=y+1, w=z-1 the equation is u^2 - v^2 + w^2 = 0")


def check_two_nappes() -> None:
    """Solve the original equation for y and match both nappe branches."""
    solutions = sp.solve(sp.Eq(ORIGINAL, 0), Y)
    print("solutions for y:", solutions)
    nappe_plus = -1 + sp.sqrt((X - 2)**2 + (Z - 1)**2)
    nappe_minus = -1 - sp.sqrt((X - 2)**2 + (Z - 1)**2)
    for solution, nappe in zip(solutions, (nappe_minus, nappe_plus)):
        residual = sp.simplify(sp.expand(solution - nappe))
        assert residual == 0, "nappe branch mismatch"
    print("PASS: y = -1 +/- sqrt((x-2)^2 + (z-1)^2)")


def check_vertex_singular() -> None:
    """Confirm the vertex (2,-1,1) lies on the surface and is its only singular point."""
    vertex = {X: 2, Y: -1, Z: 1}
    value = ORIGINAL.subs(vertex)
    gradient = [sp.diff(ORIGINAL, var).subs(vertex) for var in (X, Y, Z)]
    print("F(vertex):", value, " gradient at vertex:", gradient)
    assert value == 0 and all(component == 0 for component in gradient)
    gradient_equations = [sp.Eq(sp.diff(ORIGINAL, var), 0) for var in (X, Y, Z)]
    singular_points = sp.solve(gradient_equations, (X, Y, Z), dict=True)
    print("singular points:", singular_points)
    assert singular_points == [{X: 2, Y: -1, Z: 1}], "vertex is not the unique singular point"
    print("PASS: vertex (2,-1,1) is the unique singular point")


def main() -> None:
    """Run every exact check."""
    print("symptompy version:", sp.__version__)
    check_expand_matches()
    check_shifted_variables()
    check_two_nappes()
    check_vertex_singular()
    print("ALL SYMBOLIC CHECKS PASSED")


if __name__ == "__main__":
    main()
