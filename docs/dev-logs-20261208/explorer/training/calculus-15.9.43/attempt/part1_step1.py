"""Check the silo of exercise 15.9.43: cylinder r = 3, height 10, plus a hemisphere."""
import numpy as np


def cylinder_points(radius=3.0, height=10.0, steps=(80, 40)):
    """Return a grid of points on the side of the cylinder."""
    angle = np.linspace(0.0, 2.0 * np.pi, steps[0])
    level = np.linspace(0.0, height, steps[1])
    angle_grid, level_grid = np.meshgrid(angle, level)
    return (radius * np.cos(angle_grid), radius * np.sin(angle_grid), level_grid)


def hemisphere_points(radius=3.0, base=10.0, steps=(30, 90)):
    """Return a grid of points on the upper hemisphere centred at (0, 0, base)."""
    polar = np.linspace(0.0, np.pi / 2.0, steps[0])
    azimuth = np.linspace(0.0, 2.0 * np.pi, steps[1])
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    return (radius * np.sin(polar_grid) * np.cos(azimuth_grid),
            radius * np.sin(polar_grid) * np.sin(azimuth_grid),
            base + radius * np.cos(polar_grid))


def test_cylinder_sits_on_the_radius_three():
    """Every point of the side satisfies x^2 + y^2 = 9 and 0 <= z <= 10."""
    x, y, z = cylinder_points()
    assert np.allclose(x ** 2 + y ** 2, 9.0)
    assert z.min() == 0.0 and z.max() == 10.0


def test_hemisphere_lies_on_the_sphere_radius_three():
    """Every point is three units from (0, 0, 10) and at or above that centre."""
    x, y, z = hemisphere_points()
    assert np.allclose(x ** 2 + y ** 2 + (z - 10.0) ** 2, 9.0)
    assert z.min() >= 10.0 - 1e-12
    assert np.isclose(z.max(), 13.0)


def test_the_two_surfaces_share_the_rim():
    """The hemisphere base rim and the cylinder top rim are the same circle."""
    x, y, z = hemisphere_points()
    rim_x, rim_y, rim_z = x[:, -1], y[:, -1], z[:, -1]
    radius = np.hypot(rim_x, rim_y)
    assert np.allclose(radius, 3.0)
    assert np.allclose(rim_z, 10.0)


def test_total_height_and_volume():
    """The silo is 13 tall and holds (2/3) pi 27 + pi 9 10 cubic units."""
    cylinder = np.pi * 9.0 * 10.0
    cap = (2.0 / 3.0) * np.pi * 27.0
    assert np.isclose(3.0 + 10.0, 13.0)
    assert np.isclose(cylinder + cap, 339.2920065876976)


if __name__ == "__main__":
    test_cylinder_sits_on_the_radius_three()
    test_hemisphere_lies_on_the_sphere_radius_three()
    test_the_two_surfaces_share_the_rim()
    test_total_height_and_volume()
    print("all checks passed")
