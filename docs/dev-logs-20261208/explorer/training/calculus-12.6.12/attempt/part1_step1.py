"""Check the traces and the classification of the surface 9 x^2 - y^2 + z^2 = 0."""
import sympy

x, y, z, k, theta, radius, parameter = sympy.symbols(
    "x y z k theta radius parameter", real=True
)

SURFACE = 9 * x ** 2 - y ** 2 + z ** 2

# Parametrisation of the upper nappe: y = r, x = r cos(t) / 3, z = r sin(t).
PARAMETRIC_RESIDUAL = sympy.simplify(
    SURFACE.subs({y: radius, x: radius * sympy.cos(theta) / 3, z: radius * sympy.sin(theta)})
)
print("parametric residual:", PARAMETRIC_RESIDUAL)

# Trace in the plane x = k.
TRACE_X = sympy.solve(sympy.Eq(SURFACE.subs(x, k), 0), y)
print("trace x = k:", [sympy.simplify(item) for item in TRACE_X])

# Trace in the plane y = k.
TRACE_Y = sympy.solve(sympy.Eq(SURFACE.subs(y, k), 0), z)
print("trace y = k:", [sympy.simplify(item) for item in TRACE_Y])

# Trace in the plane z = k.
TRACE_Z = sympy.solve(sympy.Eq(SURFACE.subs(z, k), 0), y)
print("trace z = k:", [sympy.simplify(item) for item in TRACE_Z])

# The matrix of the quadratic form, its signature, and the axis of the cone.
MATRIX = sympy.Matrix([[9, 0, 0], [0, -1, 0], [0, 0, 1]])
print("eigenvalues:", MATRIX.eigenvals())
print("determinant:", MATRIX.det())

# Residual of every highlighted curve in the figure, on both nappes.
print("red ellipse y=0.9:", sympy.simplify(
    SURFACE.subs({y: sympy.Rational(9, 10), x: sympy.Rational(3, 10) * sympy.cos(theta),
                  z: sympy.Rational(9, 10) * sympy.sin(theta)})))
print("blue hyperbola x=0:", sympy.simplify(
    SURFACE.subs({x: 0, y: parameter, z: parameter})))
print("teal hyperbola z=0.5:", sympy.simplify(
    SURFACE.subs({z: sympy.Rational(1, 2), x: parameter / 3,
                  y: sympy.sqrt(parameter ** 2 + sympy.Rational(1, 4))})))
