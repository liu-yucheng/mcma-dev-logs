"""Verification for part (a): region description and iterated bounds.

The script checks three claims.
First, the two set descriptions of the wedge agree on every point of a dense
random rational sample.
Second, the decisive vertices lie on the faces that the bounds name.
Third, two independent integration orders give the same exact volume.
"""

import random
from fractions import Fraction

import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)


def in_wedge_description_a(px: Fraction, py: Fraction, pz: Fraction) -> bool:
    """Return True for a point of E = {0<=y<=1, 0<=z<=sqrt(1-y^2), y<=x<=1}."""
    return bool(
        py >= 0
        and py <= 1
        and pz >= 0
        and pz * pz <= 1 - py * py
        and px >= py
        and px <= 1
    )


def in_wedge_description_b(px: Fraction, py: Fraction, pz: Fraction) -> bool:
    """Return True for a point of E = {0<=x<=1, 0<=y<=x, 0<=z<=sqrt(1-y^2)}."""
    return bool(
        px >= 0
        and px <= 1
        and py >= 0
        and py <= px
        and pz >= 0
        and pz * pz <= 1 - py * py
    )


def check_descriptions_agree(trials: int = 20000) -> None:
    """Sample a rational box and assert both descriptions classify it alike."""
    rng = random.Random(20261215)
    for _ in range(trials):
        point = tuple(Fraction(rng.randint(-12, 48), 40) for _ in range(3))
        side_a = in_wedge_description_a(*point)
        side_b = in_wedge_description_b(*point)
        assert side_a == side_b, f"descriptions disagree at {point}"
    print(f"description agreement on {trials} rational sample points: OK")


def check_vertices() -> None:
    """Assert each decisive vertex lies on the faces named by the bounds."""
    vertices = {
        (1, 1, 0): ["y = x", "x = 1", "z = 0", "y^2 + z^2 = 1"],
        (0, 0, 1): ["y = x", "y = 0", "y^2 + z^2 = 1"],
        (1, 0, 1): ["x = 1", "y = 0", "y^2 + z^2 = 1"],
        (0, 0, 0): ["y = x", "y = 0", "z = 0"],
        (1, 0, 0): ["x = 1", "y = 0", "z = 0"],
    }
    for vertex, faces in vertices.items():
        vx, vy, vz = vertex
        membership = {
            "y = x": sp.simplify(vy - vx) == 0,
            "x = 1": sp.simplify(vx - 1) == 0,
            "z = 0": sp.simplify(vz) == 0,
            "y = 0": sp.simplify(vy) == 0,
            "y^2 + z^2 = 1": sp.simplify(vy**2 + vz**2 - 1) == 0,
        }
        for face in faces:
            assert membership[face], f"vertex {vertex} misses face {face}"
    print("vertex membership on the named faces: OK")


def check_two_integration_orders() -> None:
    """Evaluate the volume in two orders and compare with pi/4 - 1/3."""
    expected = sp.pi / 4 - sp.Rational(1, 3)
    order_a = sp.integrate(
        sp.Integer(1), (X, Y, 1), (Z, 0, sp.sqrt(1 - Y**2)), (Y, 0, 1)
    )
    order_b = sp.integrate(
        sp.Integer(1), (Z, 0, sp.sqrt(1 - Y**2)), (Y, 0, X), (X, 0, 1)
    )
    for name, value in (("dx dz dy", order_a), ("dz dy dx", order_b)):
        assert sp.simplify(value - expected) == 0, f"{name} order gives {value}"
        print(f"integral in {name} order = {sp.nsimplify(value)} = pi/4 - 1/3: OK")


def main() -> None:
    """Run every part (a) region check and print a short report."""
    check_descriptions_agree()
    check_vertices()
    check_two_integration_orders()
    print("all part (a) region checks passed")


if __name__ == "__main__":
    main()
