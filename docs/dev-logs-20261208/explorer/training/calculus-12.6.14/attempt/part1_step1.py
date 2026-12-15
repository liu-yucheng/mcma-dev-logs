"""Check the traces and the classification of the surface 25 x^2 + 4 y^2 + z^2 = 100."""
import sympy

x, y, z, k, theta = sympy.symbols("x y z k theta", real=True)

SURFACE = 25 * x ** 2 + 4 * y ** 2 + z ** 2 - 100

# Standard form: the semi-axes are 2, 5, and 10.
print("standard form:", sympy.simplify(SURFACE / 100))

# The three traces, written as explicit branches.
for name, solve_for, plane in (("x", z, x), ("y", z, y), ("z", y, z)):
    branches = sympy.solve(sympy.Eq(SURFACE.subs(plane, k), 0), solve_for)
    print("trace %s = k:" % name, [sympy.simplify(item) for item in branches])

# Every trace is an ellipse because the two squared terms have the same sign.
print("coefficient signs:", [sympy.sign(term) for term in (25, 4, 1)])

# Residual of each highlighted ellipse in the figure.
print("red z=0:", sympy.simplify(
    SURFACE.subs({x: 2 * sympy.cos(theta), y: 5 * sympy.sin(theta), z: 0})))
print("blue y=0:", sympy.simplify(
    SURFACE.subs({x: 2 * sympy.cos(theta), y: 0, z: 10 * sympy.sin(theta)})))
print("teal x=0:", sympy.simplify(
    SURFACE.subs({x: 0, y: 5 * sympy.cos(theta), z: 10 * sympy.sin(theta)})))
