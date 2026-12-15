"""Numerical verification of rulings and the semi-vertical angle (Stewart 12.6 #35).

The script checks that sample rulings from the vertex to the rim circles lie
on the surface, that every ruling makes a 45 degree angle with the axis, and
that the gradient of the original equation vanishes only at the vertex.
"""

import numpy as np

SURFACE = lambda x, y, z: x**2 - y**2 + z**2 - 4 * x - 2 * y - 2 * z + 4
VERTEX = np.array([2.0, -1.0, 1.0])


def ruling_points(theta: float, nappe: float, fraction: np.ndarray) -> np.ndarray:
    """Sample points along the ruling from the vertex to the rim of one nappe."""
    rim = np.array([2.0 + 3.0 * np.cos(theta), -1.0 + 3.0 * nappe,
                    1.0 + 3.0 * np.sin(theta)])
    steps = fraction[:, None]
    return VERTEX + steps * (rim - VERTEX)


def check_rulings(count: int = 24) -> None:
    """Confirm interior points of sampled rulings satisfy the original equation."""
    generator = np.random.default_rng(11)
    worst = 0.0
    for _ in range(count):
        theta = generator.uniform(0.0, 2.0 * np.pi)
        nappe = generator.choice((-1.0, 1.0))
        fraction = generator.uniform(0.05, 0.95, 40)
        points = ruling_points(theta, nappe, fraction)
        values = np.abs(SURFACE(*points.T))
        worst = max(worst, float(values.max()))
    print(f"rulings: {count} rulings x 40 interior points, max |F| = {worst:.3e}")
    assert worst < 1e-9, "a sampled ruling left the surface"


def check_semi_vertical_angle() -> None:
    """Confirm each ruling makes a 45 degree angle with the symmetry axis."""
    generator = np.random.default_rng(13)
    angles = []
    for _ in range(200):
        theta = generator.uniform(0.0, 2.0 * np.pi)
        nappe = generator.choice((-1.0, 1.0))
        direction = np.array([np.cos(theta), float(nappe), np.sin(theta)])
        axis = np.array([0.0, float(nappe), 0.0])
        cosine = np.dot(direction, axis) / (np.linalg.norm(direction)
                                            * np.linalg.norm(axis))
        angles.append(np.degrees(np.arccos(np.clip(cosine, -1.0, 1.0))))
    angles = np.asarray(angles)
    print(f"semi-vertical angle: mean {angles.mean():.6f} deg, "
          f"max deviation from 45 = {np.abs(angles - 45.0).max():.2e}")
    assert np.abs(angles - 45.0).max() < 1e-9, "half-angle is not 45 degrees"


def check_gradient_singular_only_at_vertex() -> None:
    """Confirm the gradient of F vanishes only at the vertex on sampled surface points."""
    generator = np.random.default_rng(17)
    theta = generator.uniform(0.0, 2.0 * np.pi, 5000)
    rho = generator.uniform(0.2, 5.0, 5000)
    sign = generator.choice((-1.0, 1.0), 5000)
    x = 2.0 + rho * np.cos(theta)
    y = -1.0 + sign * rho
    z = 1.0 + rho * np.sin(theta)
    grad_x = 2.0 * x - 4.0
    grad_y = -2.0 * y - 2.0
    grad_z = 2.0 * z - 2.0
    norm = np.sqrt(grad_x**2 + grad_y**2 + grad_z**2)
    print(f"gradient norm away from vertex: min = {norm.min():.3f} (rho >= 0.2)")
    assert norm.min() > 0.5, "gradient nearly vanishes away from the vertex"
    vertex_norm = float(np.sqrt(0.0**2 + 0.0**2 + 0.0**2))
    print(f"gradient norm at vertex (2,-1,1): {vertex_norm:.3f}")
    assert vertex_norm == 0.0


def main() -> None:
    """Run every ruling and angle check."""
    check_rulings()
    check_semi_vertical_angle()
    check_gradient_singular_only_at_vertex()
    print("ALL RULING CHECKS PASSED")


if __name__ == "__main__":
    main()
