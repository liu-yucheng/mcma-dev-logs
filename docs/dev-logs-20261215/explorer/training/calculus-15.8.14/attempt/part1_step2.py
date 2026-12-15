"""Numerical verification of boundary residuals, membership, and volume."""

import numpy as np
from scipy import integrate


def lower_surface(radius: np.ndarray) -> np.ndarray:
    """Return the lower paraboloid height at a cylindrical radius."""
    return radius**2


def upper_surface(radius: np.ndarray) -> np.ndarray:
    """Return the upper paraboloid height at a cylindrical radius."""
    return 5.0 - radius**2


def main() -> None:
    """Check the intersection circle, sampled boundary residuals, and volume."""
    radius = np.sqrt(2.5)
    height = 2.5

    assert np.isclose(lower_surface(radius), height, rtol=0.0, atol=1e-14)
    assert np.isclose(upper_surface(radius), height, rtol=0.0, atol=1e-14)
    assert np.isclose(height - radius**2, 0.0, atol=1e-14)

    theta = np.linspace(0.0, 2.0 * np.pi, 360, endpoint=False)
    rim_x = radius * np.cos(theta)
    rim_y = radius * np.sin(theta)
    assert np.max(np.abs(rim_x**2 + rim_y**2 - 2.5)) < 1e-14
    assert np.max(np.abs(rim_x**2 + rim_y**2 - height)) < 1e-14

    radii = np.linspace(0.0, radius, 401)
    lower_residual = lower_surface(radii) - radii**2
    upper_residual = upper_surface(radii) - (5.0 - radii**2)
    assert np.max(np.abs(lower_residual)) == 0.0
    assert np.max(np.abs(upper_residual)) == 0.0
    assert np.min(upper_surface(radii) - lower_surface(radii)) >= -1e-15

    # At each height z in [0, 5], the horizontal section has radius
    # sqrt(min(z, 5-z)). Integrate the disk areas to get the volume.
    def section_area(z: float) -> float:
        """Return the area of the horizontal section at height z."""
        return np.pi * min(z, 5.0 - z)

    volume, error = integrate.quad(section_area, 0.0, 5.0, epsabs=1e-12)
    exact_volume = 25.0 * np.pi / 4.0
    assert error < 1e-11
    assert np.isclose(volume, exact_volume, rtol=0.0, atol=1e-10)

    # Independent Monte Carlo check over the bounding cylinder.
    rng = np.random.default_rng(20261215)
    count = 2_000_000
    sample_r = radius * np.sqrt(rng.random(count))
    sample_z = 5.0 * rng.random(count)
    inside = (sample_z >= sample_r**2) & (sample_z <= 5.0 - sample_r**2)
    cylinder_volume = np.pi * radius**2 * 5.0
    estimate = cylinder_volume * inside.mean()
    standard_error = cylinder_volume * np.sqrt(inside.mean() * (1.0 - inside.mean()) / count)
    assert abs(estimate - exact_volume) < 4.0 * standard_error

    # The center of the solid is on the axis of symmetry, and both caps vanish at z = 0 and 5.
    assert np.isclose(lower_surface(np.array([0.0]))[0], 0.0)
    assert np.isclose(upper_surface(np.array([0.0]))[0], 5.0)
    assert np.isclose(upper_surface(np.array([radius]))[0], height)

    print("radius =", f"{radius:.15f}")
    print("rim height =", height)
    print("max rim residual =", float(np.max(np.abs(rim_x**2 + rim_y**2 - height))))
    print("quadrature volume =", f"{volume:.15f}")
    print("exact volume =", f"{exact_volume:.15f}")
    print("Monte Carlo estimate =", f"{estimate:.6f}", "+/-", f"{standard_error:.6f}")
    print("inside fraction =", f"{inside.mean():.6f}")


if __name__ == "__main__":
    main()
