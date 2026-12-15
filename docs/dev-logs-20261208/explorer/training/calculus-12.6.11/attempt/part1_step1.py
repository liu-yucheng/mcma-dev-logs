"""Check the traces and the classification of the surface x = y^2 + 4 z^2."""
import sympy

x, y, z, k, theta, radius = sympy.symbols("x y z k theta radius", real=True)

SURFACE = x - (y ** 2 + 4 * z ** 2)

# Parametrisation of the surface: y = r cos(t), z = r sin(t) / 2, x = r^2.
PARAMETRIC_RESIDUAL = sympy.simplify(
    SURFACE.subs({x: radius ** 2, y: radius * sympy.cos(theta),
                  z: radius * sympy.sin(theta) / 2})
)
print("parametric residual:", PARAMETRIC_RESIDUAL)

# Trace in the plane x = k.
TRACE_X = sympy.solve(sympy.Eq(SURFACE.subs(x, k), 0), y)
print("trace x = k:", [sympy.simplify(item) for item in TRACE_X])

# Trace in the plane y = k.
TRACE_Y = sympy.solve(sympy.Eq(SURFACE.subs(y, k), 0), x)
print("trace y = k:", [sympy.simplify(item) for item in TRACE_Y])

# Trace in the plane z = k.
TRACE_Z = sympy.solve(sympy.Eq(SURFACE.subs(z, k), 0), x)
print("trace z = k:", [sympy.simplify(item) for item in TRACE_Z])

# Apex test: the surface meets the origin and opens toward positive x only.
print("at origin:", SURFACE.subs({x: 0, y: 0, z: 0}) == 0)
print("x along +y axis (y=1, z=0):", SURFACE.subs({y: 1, z: 0, x: sympy.Rational(1)}))
print("x along -y axis (y=-1, z=0):", SURFACE.subs({y: -1, z: 0, x: sympy.Rational(1)}))

# Residual of each highlighted curve that the figure draws.
print("red ellipse x=1:", sympy.simplify(
    SURFACE.subs({x: 1, y: sympy.cos(theta), z: sympy.sin(theta) / 2})))
print("blue parabola y=0:", sympy.simplify(
    SURFACE.subs({y: 0, z: sympy.Symbol("t"), x: 4 * sympy.Symbol("t") ** 2})))
print("teal parabola z=0:", sympy.simplify(
    SURFACE.subs({z: 0, y: sympy.Symbol("t"), x: sympy.Symbol("t") ** 2})))
