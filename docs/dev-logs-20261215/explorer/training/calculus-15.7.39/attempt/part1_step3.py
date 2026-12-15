"""Check boundary points and run a fixed-seed Monte Carlo check."""

import numpy as np
import sympy

X_SYMBOL, Y_SYMBOL, Z_SYMBOL = sympy.symbols("x y z", real=True)
X_BAR = sympy.Rational(358, 553)
Y_BAR = sympy.Rational(33, 79)
Z_BAR = sympy.Rational(571, 553)
EXACT_MASS = 79.0 / 30.0


def check_boundaries():
    """Check decisive points against the plane, the walls, and the base."""
    checks = {
        "origin_bottom": (0, 0, 0),
        "front_bottom": (1, 0, 0),
        "back_bottom": (1, 1, 0),
        "top_origin": (0, 0, 1),
        "top_front": (1, 0, 2),
        "top_back": (1, 1, 3),
        "curved_wall_bottom": (sympy.Rational(1, 4), sympy.Rational(1, 2), 0),
        "curved_wall_top": (sympy.Rational(1, 4), sympy.Rational(1, 2), sympy.Rational(7, 4)),
    }
    for name, (x_value, y_value, z_value) in checks.items():
        residual = sympy.simplify(z_value - (1 + x_value + y_value))
        wall_residual = sympy.simplify(x_value - y_value**2)
        if name in {"top_origin", "top_front", "top_back", "curved_wall_top"}:
            assert residual == 0
        else:
            assert residual <= 0
        if name in {"curved_wall_bottom", "curved_wall_top"}:
            assert wall_residual == 0
        else:
            assert x_value >= 0 and y_value >= 0
        print(name, "plane residual", residual, "wall residual", wall_residual)


def check_center():
    """Confirm that the exact center lies inside the solid."""
    lower_base_margin = sympy.simplify(X_BAR - Y_BAR**2)
    top_margin = sympy.simplify(1 + X_BAR + Y_BAR - Z_BAR)
    assert lower_base_margin > 0
    assert top_margin > 0
    print("Center base margin x - y^2:", lower_base_margin, "=", float(lower_base_margin))
    print("Center top margin 1 + x + y - z:", top_margin, "=", float(top_margin))


def monte_carlo_check():
    """Estimate the mass and centroid from uniform samples in a box."""
    generator = np.random.default_rng(20261215)
    sample_count = 2_000_000
    points = generator.random((sample_count, 3), dtype=np.float64)
    points[:, 2] *= 3.0
    x_values, y_values, z_values = points.T
    inside = (y_values**2 <= x_values) & (z_values <= 1.0 + x_values + y_values)
    inside_count = int(inside.sum())
    box_volume = 3.0
    mass_estimate = 2.0 * box_volume * inside_count / sample_count
    centroid_estimate = np.array(
        [x_values[inside].mean(), y_values[inside].mean(), z_values[inside].mean()]
    )
    exact_center = np.array([float(X_BAR), float(Y_BAR), float(Z_BAR)])
    print("Monte Carlo accepted points:", inside_count)
    print("Monte Carlo mass:", mass_estimate, "exact:", EXACT_MASS)
    print("Monte Carlo center:", centroid_estimate, "exact:", exact_center)
    assert abs(mass_estimate - EXACT_MASS) / EXACT_MASS < 0.005
    assert np.max(np.abs(centroid_estimate - exact_center)) < 0.01


def main():
    """Run the geometry checks and the numerical sanity check."""
    check_boundaries()
    check_center()
    monte_carlo_check()
    print("All boundary and Monte Carlo checks passed.")


if __name__ == "__main__":
    main()
