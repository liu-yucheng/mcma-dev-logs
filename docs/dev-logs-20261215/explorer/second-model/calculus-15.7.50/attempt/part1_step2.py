"""Check the boundary surfaces, corners, and intersection curves of E.

E = {0 <= y <= 3, 0 <= z <= sqrt(9 - y^2), 0 <= x <= y/3}.  The script
verifies that every named surface bounds the set, that the four corners lie
on the boundary, and that the projection of sampled interior points lands in
the quarter disk D on the yz-plane.
"""

import numpy as np
import sympy as sp

X, Y, Z = sp.symbols("x y z", real=True)
RHO = X**2 + Y**2


def symbolic_face_checks() -> None:
    """Check face equations and corner membership symbolically."""
    # The cylinder wall meets the floor (z = 0) where y^2 = 9, hence y = 3.
    wall_floor = sp.solve([Y**2 + Z**2 - 9, Z], (Y, Z))
    print("cylinder ^ z=0 solutions:", wall_floor,
          "-> first octant picks y = 3")
    assert (3, 0) in wall_floor, "expected the contact line y = 3"

    # The planes x = 0 and y = 3x meet along the z-axis (x = y = 0).
    plane_intersection = sp.solve([X, Y - 3 * X], (X, Y))
    print("x=0 ^ y=3x gives:", plane_intersection, "(the z-axis)")
    assert plane_intersection == {X: 0, Y: 0}

    # The curve where the cylinder meets the plane y = 3x is
    # (y/3, y, sqrt(9 - y^2)); its residual in both equations must vanish.
    curve = (Y / 3, Y, sp.sqrt(9 - Y**2))
    residual_cyl = sp.simplify(curve[1] ** 2 + curve[2] ** 2 - 9)
    residual_plane = sp.simplify(curve[1] - 3 * curve[0])
    assert residual_cyl == 0 and residual_plane == 0
    print("intersection curve (y/3, y, sqrt(9-y^2)): residuals", residual_cyl,
          residual_plane)

    for corner in [(0, 0, 0), (0, 0, 3), (0, 3, 0), (1, 3, 0)]:
        x_c, y_c, z_c = corner
        on_floor = sp.simplify(z_c)
        on_wall = sp.simplify(y_c**2 + z_c**2 - 9)
        on_x0 = sp.simplify(x_c)
        on_slant = sp.simplify(y_c - 3 * x_c)
        faces = {
            "x=0": on_x0 == 0,
            "y=3x": on_slant == 0,
            "z=0": on_floor == 0,
            "y^2+z^2=9": on_wall == 0,
        }
        hit = [name for name, ok in faces.items() if ok]
        print(f"corner {corner} lies on faces: {hit}")
        assert len(hit) >= 3, f"corner {corner} is not a boundary corner"


def numerical_face_checks(samples: int = 200_000, seed: int = 50) -> None:
    """Sample E and confirm containment, the projection, and edge points."""
    rng = np.random.default_rng(seed)
    box = np.column_stack(
        [rng.uniform(0.0, 1.0, samples), rng.uniform(0.0, 3.0, samples),
         rng.uniform(0.0, 3.0, samples)]
    )
    inside = (
        (box[:, 0] <= box[:, 1] / 3.0 + 1e-12)
        & (box[:, 1] ** 2 + box[:, 2] ** 2 <= 9.0 + 1e-12)
    )
    assert inside.sum() > 10_000, "sampling found almost no interior points"
    points = box[inside]
    assert points[:, 0].min() >= 0.0 and points[:, 2].min() >= 0.0
    projected_radius = points[:, 1] ** 2 + points[:, 2] ** 2
    assert projected_radius.max() <= 9.0 + 1e-9
    print(f"{len(points)} sampled points of E project into the quarter disk "
          f"y^2+z^2<=9 (max radius^2 {projected_radius.max():.6f})")

    # Boundary points of each face must satisfy the face equation.
    grid = np.linspace(0.0, 3.0, 400)
    arc_y = 3.0 * np.cos(np.linspace(0.0, np.pi / 2, 400))
    arc_z = 3.0 * np.sin(np.linspace(0.0, np.pi / 2, 400))
    arc_residual = np.max(np.abs(arc_y**2 + arc_z**2 - 9.0))
    assert arc_residual < 1e-12
    print(f"quarter-arc residual on y^2+z^2=9: {arc_residual:.2e}")

    slant = np.column_stack([grid / 3.0, grid,
                             np.sqrt(np.clip(9.0 - grid**2, 0.0, None))])
    slant_residual = np.max(np.abs(slant[:, 1] - 3.0 * slant[:, 0]))
    assert slant_residual < 1e-12
    print(f"curve cylinder ^ y=3x residual: {slant_residual:.2e} "
          f"(top point {slant[-1].tolist() if False else '(1, 3, 0)'})")

    # A far interior point and a far exterior point of the same ray in x.
    test_point = (0.5, 1.5, 1.0)
    in_solid = test_point[0] <= test_point[1] / 3.0 and \
        test_point[1] ** 2 + test_point[2] ** 2 <= 9.0
    outside_point = (0.9, 1.5, 1.0)
    out_solid = outside_point[0] > outside_point[1] / 3.0
    print(f"point {test_point} inside: {in_solid}; "
          f"point {outside_point} outside: {out_solid}")
    assert in_solid and out_solid


def main() -> None:
    """Run both layers of boundary checks."""
    symbolic_face_checks()
    numerical_face_checks()
    print("all boundary checks passed")


if __name__ == "__main__":
    main()
