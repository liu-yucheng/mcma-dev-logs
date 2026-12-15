"""Check the traces and the classification of the surface -x^2 + 4 y^2 - z^2 = 4."""
import sympy

x, y, z, k, theta = sympy.symbols("x y z k theta", real=True)

SURFACE = -x ** 2 + 4 * y ** 2 - z ** 2 - 4

# Standard form: y^2 - x^2/4 - z^2/4 = 1.
print("standard form:", sympy.simplify(SURFACE / 4))

# Traces in the planes x = k and z = k, solved for y.
for plane, value in (("x", x), ("z", z)):
    print("trace %s = k:" % plane,
          [sympy.simplify(item) for item in sympy.solve(sympy.Eq(SURFACE.subs(value, k), 0), y)])

# Trace in the plane y = k, a circle because the x^2 and z^2 coefficients agree.
print("trace y = k:", [sympy.simplify(item) for item in sympy.solve(sympy.Eq(SURFACE.subs(y, k), 0), z)])

# The waist: the surface exists only where 4 y^2 - 4 >= 0.
print("no trace where |y| <", 1)

# Coefficient signs of the quadratic part: one sign differs, so the surface is a two-sheet hyperboloid.
print("coefficient signs:", [sympy.sign(term) for term in (-1, 4, -1)])
print("value at the origin:", SURFACE.subs({x: 0, y: 0, z: 0}))

# Residual of the curves drawn in the figure.
print("red circle y=sqrt(2):", sympy.simplify(
    SURFACE.subs({y: sympy.sqrt(2), x: 2 * sympy.cos(theta), z: 2 * sympy.sin(theta)})))
print("blue hyperbola x=0:", sympy.simplify(
    SURFACE.subs({x: 0, y: sympy.sqrt(1 + theta ** 2 / 4), z: theta})))
print("teal hyperbola z=0:", sympy.simplify(
    SURFACE.subs({z: 0, y: sympy.sqrt(1 + theta ** 2 / 4), x: theta})))
