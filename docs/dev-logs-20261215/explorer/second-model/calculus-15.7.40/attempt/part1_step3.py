"""Check the geometry of the solid: region equivalence, volume, vertices.

The script confirms four facts. First, both set descriptions of E agree on
random points inside and outside the bounding box. Second, a midpoint voxel
grid reproduces the volume 4/5. Third, all five vertices lie on three
boundary surfaces each, and the seam curve lies on two surfaces. Fourth,
the computed center of mass point lies inside E.
"""

import numpy as np
import sympy as sp


def region_first_vec(px, py, pz):
    """Vectorized membership test for the iterated-integral description."""
    return (
        (np.abs(py) <= 1.0) & (pz >= 0.0) & (pz <= 1.0 - py ** 2)
        & (px >= 0.0) & (px <= 1.0 - pz)
    )


def region_second_vec(px, py, pz):
    """Vectorized membership test for the four-inequality description."""
    return (px >= 0.0) & (pz >= 0.0) & (px + pz <= 1.0) & (pz <= 1.0 - py ** 2)


def check_region_equivalence(count=400_000):
    """Compare both membership tests on random points and return the verdict."""
    rng = np.random.default_rng(15)
    px = rng.uniform(-0.3, 1.3, count)
    py = rng.uniform(-1.4, 1.4, count)
    pz = rng.uniform(-0.3, 1.3, count)
    first = region_first_vec(px, py, pz)
    second = region_second_vec(px, py, pz)
    agree = int(np.count_nonzero(first == second))
    inside = int(np.count_nonzero(first))
    print(f"region equivalence: {agree}/{count} points agree, {inside} inside")
    assert agree == count
    return inside


def voxel_volume(n=260):
    """Estimate the volume of E with a midpoint voxel grid."""
    xs = (np.arange(n) + 0.5) / n
    ys = -1.0 + (2.0 * np.arange(n) + 1.0) / (2.0 * n)
    zs = (np.arange(n) + 0.5) / n
    cell = (1.0 / n) * (2.0 / n) * (1.0 / n)
    grid_x, grid_z = np.meshgrid(xs, zs)
    inside_slice = (grid_z <= 1.0) & (grid_x <= 1.0 - grid_z)
    count = 0
    for yi in range(n):
        z_top = 1.0 - ys[yi] ** 2
        count += int(np.count_nonzero(inside_slice & (grid_z <= z_top)))
    volume = count * cell
    print(f"midpoint voxel volume ({n}^3 grid): {volume:.6f}")
    assert abs(volume - 0.8) < 0.01, volume
    return volume


def exact_volume():
    """Confirm the exact volume 4/5 with SymPy."""
    x, y, z = sp.symbols("x y z", real=True)
    volume = sp.integrate(sp.Integer(1), (x, 0, 1 - z), (z, 0, 1 - y ** 2), (y, -1, 1))
    assert volume == sp.Rational(4, 5), volume
    print("exact volume (SymPy):", volume)


def check_vertices():
    """Check each vertex against its boundary surfaces with exact SymPy logic."""
    x, y, z = sp.symbols("x y z", real=True)
    surfaces = {
        "cylinder z = 1 - y^2": sp.Eq(z, 1 - y ** 2),
        "plane x + z = 1": sp.Eq(x + z, 1),
        "plane x = 0": sp.Eq(x, 0),
        "plane z = 0": sp.Eq(z, 0),
    }
    vertices = {
        (0, 0, 1): ["cylinder z = 1 - y^2", "plane x + z = 1", "plane x = 0"],
        (1, 1, 0): ["cylinder z = 1 - y^2", "plane x + z = 1", "plane z = 0"],
        (1, -1, 0): ["cylinder z = 1 - y^2", "plane x + z = 1", "plane z = 0"],
        (0, 1, 0): ["cylinder z = 1 - y^2", "plane x = 0", "plane z = 0"],
        (0, -1, 0): ["cylinder z = 1 - y^2", "plane x = 0", "plane z = 0"],
    }
    for vertex, expected in vertices.items():
        subs = {x: vertex[0], y: vertex[1], z: vertex[2]}
        for name, equation in surfaces.items():
            holds = bool(equation.subs(subs))
            if name in expected:
                assert holds, (vertex, name)
            else:
                assert not holds or name == "plane z = 0" and holds, (vertex, name)
        print(f"vertex {vertex}: lies on {expected}")


def check_seam_curve(t_count=201):
    """Check the seam curve (t, t^2, 1 - t^2) against both of its surfaces."""
    t = np.linspace(-1.0, 1.0, t_count)
    cx, cy, cz = t ** 2, t, 1.0 - t ** 2
    residual_cylinder = cz - (1.0 - cy ** 2)
    residual_plane = cx + cz - 1.0
    print(f"seam curve residual on cylinder: {np.max(np.abs(residual_cylinder)):.3e}")
    print(f"seam curve residual on plane:    {np.max(np.abs(residual_plane)):.3e}")
    assert np.max(np.abs(residual_cylinder)) < 1e-12
    assert np.max(np.abs(residual_plane)) < 1e-12


def check_center_inside():
    """Check that the computed center of mass lies inside E."""
    cx, cy, cz = 5.0 / 14.0, 0.0, 2.0 / 7.0
    inside = bool(region_second_vec(np.array([cx]), np.array([cy]), np.array([cz]))[0])
    print(f"center of mass ({cx:.6f}, {cy:.1f}, {cz:.6f}) inside E: {inside}")
    assert inside


def main():
    """Run every geometry check."""
    check_region_equivalence()
    voxel_volume()
    exact_volume()
    check_vertices()
    check_seam_curve()
    check_center_inside()
    print("PASS: all geometry checks agree")


if __name__ == "__main__":
    main()
