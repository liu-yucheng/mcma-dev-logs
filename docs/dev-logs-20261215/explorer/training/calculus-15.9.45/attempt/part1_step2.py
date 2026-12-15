"""Verify the volume by two independent numerical methods.

Method 1 integrates the radial variable analytically and uses adaptive quadrature in phi and theta.
Method 2 applies Monte Carlo rejection sampling to the three-dimensional region in Cartesian space.
"""

import numpy as np
from scipy import integrate

EXACT_VOLUME = 136.0 * np.pi / 99.0


def integrand(phi: float, theta: float) -> float:
    """Return the phi-theta density after the radial integral."""
    radius = 1.0 + 0.2 * np.sin(6.0 * theta) * np.sin(5.0 * phi)
    return (1.0 / 3.0) * radius**3 * np.sin(phi)


def quadrature_volume() -> tuple[float, float]:
    """Evaluate the reduced double integral with adaptive quadrature."""
    value, error = integrate.dblquad(
        integrand,
        0.0,
        2.0 * np.pi,
        lambda theta: 0.0,
        lambda theta: np.pi,
        epsabs=1e-11,
        epsrel=1e-11,
    )
    return float(value), float(error)


def monte_carlo_volume(sample_count: int = 4_000_000, seed: int = 20261215) -> tuple[float, float]:
    """Estimate the volume by rejection sampling inside the bounding cube [-1.2, 1.2]^3."""
    generator = np.random.default_rng(seed)
    inside_count = 0
    batch_size = 1_000_000
    for start in range(0, sample_count, batch_size):
        size = min(batch_size, sample_count - start)
        points = generator.uniform(-1.2, 1.2, size=(size, 3))
        radius = np.linalg.norm(points, axis=1)
        theta = np.mod(np.arctan2(points[:, 1], points[:, 0]), 2.0 * np.pi)
        polar = np.arccos(np.clip(points[:, 2] / radius, -1.0, 1.0))
        boundary = 1.0 + 0.2 * np.sin(6.0 * theta) * np.sin(5.0 * polar)
        inside_count += int(np.count_nonzero(radius <= boundary))
    volume_cube = 2.4**3
    fraction = inside_count / sample_count
    estimate = volume_cube * fraction
    standard_error = volume_cube * np.sqrt(fraction * (1.0 - fraction) / sample_count)
    return estimate, standard_error


def boundary_residual_check() -> float:
    """Return the largest residual of sampled points on the parametric surface."""
    theta = np.linspace(0.0, 2.0 * np.pi, 73, endpoint=False)
    phi = np.linspace(0.0, np.pi, 71)
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    radius = 1.0 + 0.2 * np.sin(6.0 * theta_grid) * np.sin(5.0 * phi_grid)
    x = radius * np.sin(phi_grid) * np.cos(theta_grid)
    y = radius * np.sin(phi_grid) * np.sin(theta_grid)
    z = radius * np.cos(phi_grid)
    recovered_radius = np.sqrt(x**2 + y**2 + z**2)
    recovered_theta = np.mod(np.arctan2(y, x), 2.0 * np.pi)
    recovered_phi = np.arccos(np.clip(z / recovered_radius, -1.0, 1.0))
    recovered_surface = 1.0 + 0.2 * np.sin(6.0 * recovered_theta) * np.sin(5.0 * recovered_phi)
    return float(np.max(np.abs(recovered_radius - recovered_surface)))


def main() -> None:
    """Run the numeric checks and compare them with the exact value."""
    quadrature_value, quadrature_error = quadrature_volume()
    monte_carlo_value, monte_carlo_error = monte_carlo_volume()
    residual = boundary_residual_check()

    print(f"Exact volume (136 pi / 99): {EXACT_VOLUME:.15f}")
    print(f"Adaptive quadrature:         {quadrature_value:.15f} (reported error {quadrature_error:.2e})")
    print(f"Monte Carlo:                 {monte_carlo_value:.6f} (standard error {monte_carlo_error:.6f})")
    print(f"Maximum boundary residual:   {residual:.3e}")

    assert abs(quadrature_value - EXACT_VOLUME) < 1e-9, "Quadrature disagrees with the exact volume."
    assert abs(monte_carlo_value - EXACT_VOLUME) < 4.0 * monte_carlo_error, (
        "Monte Carlo estimate lies more than four standard errors from the exact volume."
    )
    assert residual < 1e-12, "A sampled surface point fails the surface equation."
    print("All numerical checks passed.")


if __name__ == "__main__":
    main()
