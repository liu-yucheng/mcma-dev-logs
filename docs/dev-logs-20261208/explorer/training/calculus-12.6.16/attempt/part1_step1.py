"""Check the traces and the classification of the surface 4 x^2 + 9 y^2 + z = 0."""
import sympy

x, y, z, k, theta = sympy.symbols("x y z k theta", real=True)

SURFACE = 4 * x ** 2 + 9 * y ** 2 + z

# Solved for z, the surface is a single-valued graph: z is never positive.
print("z =", sympy.solve(sympy.Eq(SURFACE, 0), z))
print("no trace where z >", 0)

# Traces in the planes x = k and y = k are parabolas that open downward.
print("trace x = k:", sympy.solve(sympy.Eq(SURFACE.subs(x, k), 0), z))
print("trace y = k:", sympy.solve(sympy.Eq(SURFACE.subs(y, k), 0), z))

# Trace in the plane z = k is an ellipse for k < 0 and a single point for k = 0.
print("trace z = k:", [sympy.simplify(item) for item in sympy.solve(sympy.Eq(SURFACE.subs(z, k), 0), y)])

# Residual of the curves drawn in the figure.
print("red ellipse z=-1:", sympy.simplify(
    SURFACE.subs({z: -1, x: sympy.Rational(1, 2) * sympy.cos(theta),
                  y: sympy.Rational(1, 3) * sympy.sin(theta)})))
print("blue parabola y=0:", sympy.simplify(SURFACE.subs({y: 0, x: theta / 2, z: -theta ** 2})))
print("teal parabola x=0:", sympy.simplify(SURFACE.subs({x: 0, y: theta / 3, z: -theta ** 2})))
