"""Symbolic verification that xy = 1 is a hyperbolic cylinder.

The script checks five facts with SymPy:

1. The defining relation contains no z, so translations along z preserve the surface.
2. A 45 degree rotation about the z-axis puts the trace into the standard form
   u^2 - v^2 = 2 of a hyperbola, so the surface is a hyperbolic cylinder.
3. The points of the generating hyperbola closest to the origin are (+-1, +-1),
   at distance sqrt(2).
4. The section by a plane x = c (c != 0) is the generator line y = 1/c parallel
   to the z-axis, and the planes x = 0 and y = 0 contain no point of the surface.
5. The coordinate axes act as asymptotes of the generating hyperbola.
"""

import sys

import sympy as sp

x, y, z, u, v, c, k = sp.symbols("x y z u v c k", real=True)

failures = []


def check(name, condition):
    """Print one PASS or FAIL line and record a failure."""
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {name}")
    if not condition:
        failures.append(name)


# 1. The variable z is absent, so the surface is invariant under z-translations.
relation = x * y - 1
check("relation xy - 1 contains no z", not relation.has(z))
check("relation is unchanged under z -> z + k",
      sp.simplify(relation.subs(z, z + k) - relation) == 0)
check("relation is unchanged under z -> z - k",
      sp.simplify(relation.subs(z, z - k) - relation) == 0)

# 2. Rotate by 45 degrees: u = (x + y)/sqrt(2), v = (x - y)/sqrt(2).
forward = {x: (u + v) / sp.sqrt(2), y: (u - v) / sp.sqrt(2)}
rotated = sp.expand(relation.subs(forward))
print(f"     rotated relation: {rotated}")
check("rotation is orthogonal: u^2 + v^2 = x^2 + y^2",
      sp.simplify(((u + v) / sp.sqrt(2)) ** 2 + ((u - v) / sp.sqrt(2)) ** 2
                  - (u ** 2 + v ** 2)) == 0)
check("rotated relation equals (u^2 - v^2)/2 - 1",
      sp.simplify(rotated - (u ** 2 - v ** 2) / 2 + 1) == 0)
check("standard form u^2 - v^2 = 2 with a = b = sqrt(2)",
      sp.simplify(2 * rotated - (u ** 2 - v ** 2 - 2)) == 0)

# 3. Vertices: minimize x^2 + y^2 on xy = 1, that is x^2 + 1/x^2 on x != 0.
distance_squared = x ** 2 + 1 / x ** 2
critical_x = sorted(
    [s for s in sp.solve(sp.Eq(sp.diff(distance_squared, x), 0), x) if s.is_real])
check("critical points of x^2 + 1/x^2 are exactly x = -1 and x = 1",
      critical_x == [-1, 1])
check("both critical points are minima (f'' > 0)",
      all(sp.diff(distance_squared, x, 2).subs(x, s) > 0 for s in critical_x))
vertices = [(s, sp.simplify(1 / s)) for s in critical_x]
check("vertices are (+-1, +-1) at squared distance 2",
      all(sp.simplify(vx ** 2 + vy ** 2 - 2) == 0 for vx, vy in vertices))

# 4. Sections: solving for y, the generator lines, and the empty asymptote planes.
check("solving xy = 1 for y gives the single branch y = 1/x",
      sp.solve(relation, y) == [1 / x])
check("section x = c (c != 0) is the line y = 1/c",
      sp.solve(relation.subs(x, c), y) == [1 / c])
check("section y = c (c != 0) is the line x = 1/c",
      sp.solve(relation.subs(y, c), x) == [1 / c])
check("the plane x = 0 contains no surface point",
      sp.solve(relation.subs(x, 0), y) == [])
check("the plane y = 0 contains no surface point",
      sp.solve(relation.subs(y, 0), x) == [])
check("surface is centrally symmetric: (x, y, z) -> (-x, -y, -z)",
      sp.simplify(relation.subs({x: -x, y: -y, z: -z}) - relation) == 0)

# 5. Asymptotic behavior of the generating hyperbola y = 1/x.
check("y = 1/x grows without bound as x -> 0+", sp.limit(1 / x, x, 0, "+") == sp.oo)
check("y = 1/x grows without bound as x -> 0-", sp.limit(1 / x, x, 0, "-") == -sp.oo)
check("y = 1/x tends to 0 as x -> +oo", sp.limit(1 / x, x, sp.oo) == 0)
check("y = 1/x tends to 0 as x -> -oo", sp.limit(1 / x, x, -sp.oo) == 0)

# Exact sample points of the surface, with z free.
samples = [(1, 1, 0), (-1, -1, 5), (2, sp.Rational(1, 2), -3),
           (3, sp.Rational(1, 3), 100), (sp.Rational(-5, 2), sp.Rational(-2, 5), 0)]
check("exact sample points satisfy xy = 1",
      all(sp.simplify(a * b - 1) == 0 for a, b, _ in samples))

print()
if failures:
    print(f"FAILED checks: {len(failures)}")
    for name in failures:
        print(f"  - {name}")
    sys.exit(1)
print("ALL SYMBOLIC CHECKS PASSED: xy = 1 is a hyperbolic cylinder with")
print("generators parallel to the z-axis and generating hyperbola xy = 1.")
