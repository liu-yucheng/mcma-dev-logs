"""Check the standard form and surface geometry with independent numerical methods."""

import numpy as np
from scipy.integrate import quad


def check_surface_sampling(rng: np.random.Generator) -> float:
    """Sample the parametrization and return the maximum implicit-equation residual."""
    y_max = 4.0
    radial = rng.uniform(0.0, np.sqrt(y_max), 200_000)
    angle = rng.uniform(0.0, 2.0 * np.pi, radial.size)
    x = radial * np.cos(angle) / 2.0
    y = radial**2
    z = radial * np.sin(angle) / np.sqrt(2.0)
    residual = np.abs(4.0 * x**2 - y + 2.0 * z**2)
    max_residual = float(residual.max())
    assert max_residual < 1e-12
    assert np.min(y) >= 0.0
    return max_residual


def check_cross_sections() -> dict[float, dict[str, float]]:
    """Verify ellipse traces at selected heights and integrate each ellipse area."""
    results: dict[float, dict[str, float]] = {}
    angle = np.linspace(0.0, 2.0 * np.pi, 20_001)
    for level in (0.25, 1.0, 2.0, 2.5, 4.0):
        semi_x = np.sqrt(level) / 2.0
        semi_z = np.sqrt(level / 2.0)
        x = semi_x * np.cos(angle)
        z = semi_z * np.sin(angle)
        trace_residual = float(np.max(np.abs(4.0 * x**2 + 2.0 * z**2 - level)))
        assert trace_residual < 1e-12

        # On z = 0, the trace is y = 4x^2. On x = 0, it is y = 2z^2.
        at_x_axis = semi_x
        at_z_axis = semi_z
        assert np.isclose(4.0 * at_x_axis**2, level, atol=1e-12)
        assert np.isclose(2.0 * at_z_axis**2, level, atol=1e-12)
        assert np.isclose(at_z_axis / at_x_axis, np.sqrt(2.0), atol=1e-12)

        # The upper and lower z-branches enclose 2*sqrt((level - 4x^2)/2).
        height = lambda value: 2.0 * np.sqrt(max((level - 4.0 * value**2) / 2.0, 0.0))
        area, error = quad(height, -semi_x, semi_x, epsabs=1e-12, epsrel=1e-12)
        exact_area = np.pi * semi_x * semi_z
        assert error < 1e-10
        assert np.isclose(area, exact_area, rtol=1e-10, atol=1e-12)
        results[level] = {
            "trace_residual": trace_residual,
            "semi_x": float(semi_x),
            "semi_z": float(semi_z),
            "area": float(area),
            "exact_area": float(exact_area),
        }
    return results


def main() -> None:
    """Run the numerical checks and print a compact evidence report."""
    rng = np.random.default_rng(20261215)
    max_residual = check_surface_sampling(rng)
    sections = check_cross_sections()
    print(f"surface sampling max residual: {max_residual:.3e}")
    for level, values in sections.items():
        print(
            f"y = {level:4.2f}: max residual {values['trace_residual']:.3e}, "
            f"semiaxes ({values['semi_x']:.6f}, {values['semi_z']:.6f}), "
            f"area {values['area']:.9f} (exact {values['exact_area']:.9f})"
        )
    print("negative-y test: 4*x^2 + 2*z^2 is nonnegative for every real x, z")
    print("status: all numerical checks passed")


if __name__ == "__main__":
    main()
