"""Verify the cylinder and hemisphere parametrizations for the silo.

The cylinder has radius 3 and height 10. The hemisphere sits on the cylinder
top at z = 10 and has radius 3. The script checks the two surface equations
symbolically and at sampled parameter values.
"""

import numpy as np
import sympy as sp

RADIUS = 3
CYLINDER_HEIGHT = 10
TOP_HEIGHT = 13
SAMPLE_COUNT = 10000


def build_symbolic_residuals() -> tuple[sp.Expr, sp.Expr]:
    """Return the symbolic residuals of the cylinder and hemisphere equations."""
    u, v, phi = sp.symbols("u v phi", real=True)
    x_cylinder = RADIUS * sp.cos(u)
    y_cylinder = RADIUS * sp.sin(u)
    z_cylinder = v
    cylinder_residual = sp.simplify(
        x_cylinder**2 + y_cylinder**2 - RADIUS**2
    )

    x_hemisphere = RADIUS * sp.sin(phi) * sp.cos(u)
    y_hemisphere = RADIUS * sp.sin(phi) * sp.sin(u)
    z_hemisphere = CYLINDER_HEIGHT + RADIUS * sp.cos(phi)
    hemisphere_residual = sp.simplify(
        x_hemisphere**2 + y_hemisphere**2 + (z_hemisphere - CYLINDER_HEIGHT) ** 2
        - RADIUS**2
    )
    return cylinder_residual, hemisphere_residual


def check_symbolic_geometry() -> None:
    """Check both surface equations and the height range exactly."""
    u, v, phi = sp.symbols("u v phi", real=True)
    cylinder_residual, hemisphere_residual = build_symbolic_residuals()
    assert cylinder_residual == 0
    assert hemisphere_residual == 0

    z_cylinder = v
    z_hemisphere = CYLINDER_HEIGHT + RADIUS * sp.cos(phi)
    minimum_hemisphere_height = sp.simplify(
        z_hemisphere.subs(phi, sp.pi / 2)
    )
    maximum_hemisphere_height = sp.simplify(z_hemisphere.subs(phi, 0))
    assert minimum_hemisphere_height == CYLINDER_HEIGHT
    assert maximum_hemisphere_height == TOP_HEIGHT
    assert sp.simplify(maximum_hemisphere_height - minimum_hemisphere_height) == RADIUS
    assert z_cylinder.subs(v, 0) == 0
    assert z_cylinder.subs(v, CYLINDER_HEIGHT) == CYLINDER_HEIGHT
    print("symbolic cylinder residual:", cylinder_residual)
    print("symbolic hemisphere residual:", hemisphere_residual)
    print("silo height range: [0,", maximum_hemisphere_height, "]")


def check_numeric_geometry() -> None:
    """Check sampled points numerically and confirm the seam values."""
    generator = np.random.default_rng(43)
    u = generator.uniform(0.0, 2.0 * np.pi, SAMPLE_COUNT)
    v = generator.uniform(0.0, CYLINDER_HEIGHT, SAMPLE_COUNT)
    x_cylinder = RADIUS * np.cos(u)
    y_cylinder = RADIUS * np.sin(u)
    cylinder_residual = np.max(
        np.abs(x_cylinder**2 + y_cylinder**2 - RADIUS**2)
    )

    phi = generator.uniform(0.0, np.pi / 2.0, SAMPLE_COUNT)
    x_hemisphere = RADIUS * np.sin(phi) * np.cos(u)
    y_hemisphere = RADIUS * np.sin(phi) * np.sin(u)
    z_hemisphere = CYLINDER_HEIGHT + RADIUS * np.cos(phi)
    hemisphere_residual = np.max(
        np.abs(
            x_hemisphere**2
            + y_hemisphere**2
            + (z_hemisphere - CYLINDER_HEIGHT) ** 2
            - RADIUS**2
        )
    )

    seam_radius = RADIUS * np.sin(np.pi / 2.0)
    top_radius = RADIUS * np.sin(0.0)
    top_height = CYLINDER_HEIGHT + RADIUS * np.cos(0.0)
    assert cylinder_residual < 1e-12
    assert hemisphere_residual < 1e-12
    assert np.isclose(seam_radius, RADIUS)
    assert np.isclose(top_radius, 0.0, atol=1e-15)
    assert np.isclose(top_height, TOP_HEIGHT)
    assert v.min() >= 0.0
    assert v.max() <= CYLINDER_HEIGHT
    assert z_hemisphere.min() >= CYLINDER_HEIGHT - 1e-12
    assert z_hemisphere.max() <= TOP_HEIGHT + 1e-12
    print("numeric cylinder max residual:", cylinder_residual)
    print("numeric hemisphere max residual:", hemisphere_residual)
    print("seam radius:", seam_radius)
    print("top radius:", top_radius)
    print("top height:", top_height)


def main() -> None:
    """Run the symbolic and numerical geometry checks."""
    check_symbolic_geometry()
    check_numeric_geometry()


if __name__ == "__main__":
    main()
