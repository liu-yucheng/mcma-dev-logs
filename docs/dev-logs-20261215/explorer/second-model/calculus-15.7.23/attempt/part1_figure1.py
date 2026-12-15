"""Figure for Exercise 15.7.23: the wedge solid and its yz-plane projection.

The left panel answers one question: the projection of the wedge along the
x-axis onto the yz-plane is the quarter disk D.
The right panel answers the other question: the planes y=x and x=1 and the
cylinder y^2+z^2=1 bound the wedge E in the first octant.
"""

import base64
import sys

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt
import numpy as np

import plot_style as ps

EDGE_PLANE_COLOR = "#5a6b9e"
EDGE_CURVED_COLOR = "#3540d6"
RAY_COLOR = "#8a5a2b"


def quarter_arc(count: int = 65):
    """Return (y, z) samples of the unit quarter circle with y >= 0 and z >= 0."""
    angle = np.linspace(0.0, np.pi / 2.0, count)
    return np.cos(angle), np.sin(angle)


def cylinder_patch(n_theta: int = 84, n_s: int = 54):
    """Return X, Y, Z grids on the cylinder patch y^2+z^2=1, y,z>=0, y<=x<=1."""
    theta_line = np.linspace(0.0, np.pi / 2.0, n_theta)
    s_line = np.linspace(0.0, 1.0, n_s)
    theta, s = np.meshgrid(theta_line, s_line, indexing="ij")
    y = np.cos(theta)
    z = np.sin(theta)
    x = y + s * (1.0 - y)
    return x, y, z


def check_patch(x, y, z) -> None:
    """Assert the cylinder patch lies on its surface inside the wedge bounds."""
    patch_residual = float(np.abs(y * y + z * z - 1.0).max())
    assert patch_residual < 1e-12, f"cylinder patch residual {patch_residual}"
    assert float((x - y).min()) >= -1e-12, "patch crosses the plane y = x"
    assert float(x.max()) <= 1.0 + 1e-12, "patch passes the plane x = 1"
    arc_y, arc_z = quarter_arc()
    arc_residual = float(np.abs(arc_y**2 + arc_z**2 - 1.0).max())
    assert arc_residual < 1e-12, f"quarter arc residual {arc_residual}"
    print("cylinder patch and quarter arc residuals are zero: OK")


def check_rays(rays) -> None:
    """Assert every projection ray starts on the unit quarter circle."""
    for _, ray_y, ray_z in rays:
        residual = abs(ray_y**2 + ray_z**2 - 1.0)
        assert residual < 1e-12, f"ray rim point misses the arc by {residual}"
        assert ray_y >= 0.0 and ray_z >= 0.0, "ray rim point leaves the first octant"
    print(f"all {len(rays)} ray rim points lie on the quarter arc: OK")


def draw_projection_panel(ax) -> None:
    """Draw the quarter-disk projection D on the yz-plane with equal aspect."""
    ys = np.linspace(0.0, 1.0, 200)
    ps.region_2d(ax, ys, np.zeros_like(ys), np.sqrt(1.0 - ys * ys))
    ps.axes_2d(
        ax,
        (-0.28, 1.32),
        (-0.28, 1.32),
        xlabel="y",
        ylabel="z",
        xticks=(1.0,),
        yticks=(1.0,),
    )
    ps.region_label(ax, 0.50, 0.92, "$y^2+z^2=1$")


def draw_faces(ax) -> None:
    """Draw the four translucent tan planar faces in back-to-front order."""
    ps.plane(
        ax,
        [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 1.0), (0.0, 0.0, 1.0)],
        zorder=3,
    )
    ps.plane(ax, [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 1.0, 0.0)], zorder=4)
    wedge_s = np.linspace(1.0, 0.0, 49)
    wedge_face = [(0.0, 0.0, 0.0), (1.0, 1.0, 0.0)] + list(
        zip(wedge_s, wedge_s, np.sqrt(1.0 - wedge_s**2))
    )
    ps.plane(ax, wedge_face, zorder=5)
    disk_y, disk_z = quarter_arc(49)
    disk_face = [(1.0, 0.0, 0.0)] + list(zip(np.ones_like(disk_y), disk_y, disk_z))
    ps.plane(ax, disk_face, zorder=7)


def draw_edges(ax) -> None:
    """Draw the boundary edges: gray-blue plane-plane, blue-violet on the cylinder."""
    straight_edges = [
        ((0.0, 0.0, 0.0), (1.0, 0.0, 0.0)),
        ((0.0, 0.0, 0.0), (1.0, 1.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 0.0)),
        ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
        ((1.0, 0.0, 0.0), (1.0, 0.0, 1.0)),
    ]
    for start, end in straight_edges:
        ax.plot(
            [start[0], end[0]],
            [start[1], end[1]],
            [start[2], end[2]],
            color=EDGE_PLANE_COLOR,
            lw=1.0,
            zorder=8,
        )
    ax.plot(
        [0.0, 1.0], [0.0, 0.0], [1.0, 1.0],
        color=EDGE_CURVED_COLOR, lw=1.3, zorder=8,
    )
    arc_y, arc_z = quarter_arc(65)
    ax.plot(
        np.ones_like(arc_y), arc_y, arc_z,
        color=EDGE_CURVED_COLOR, lw=1.3, zorder=8,
    )
    wedge_s = np.linspace(1.0, 0.0, 65)
    ax.plot(
        wedge_s, wedge_s, np.sqrt(1.0 - wedge_s**2),
        color=EDGE_CURVED_COLOR, lw=1.3, zorder=8,
    )


def draw_labels(ax) -> None:
    """Place surface equations, vertex coordinates, and the projection note."""
    ps.label_3d(ax, 1.12, 0.30, 0.55, "$x=1$", fontsize=9, dx=-8, dy=0)
    ps.label_3d(ax, 0.55, 0.55, 0.0, "$y=x$", fontsize=9, dx=6, dy=-12)
    ps.label_3d(ax, 0.60, 0.64, 0.77, "$y^2+z^2=1$", fontsize=9, dx=14, dy=4)
    ps.point(ax, 1.0, 1.0, 0.0)
    ps.label_3d(ax, 1.0, 1.0, 0.0, "$(1,\\,1,\\,0)$", fontsize=8.5, dx=10, dy=-6)
    ps.point(ax, 0.0, 0.0, 1.0)
    ps.label_3d(ax, 0.0, 0.0, 1.0, "$(0,\\,0,\\,1)$", fontsize=8.5, dx=-62, dy=0)


def write_base64(png_path: str, b64_path: str) -> None:
    """Write the Base64 text of one PNG file next to the figure scripts."""
    with open(png_path, "rb") as handle:
        encoded = base64.b64encode(handle.read()).decode("ascii")
    with open(b64_path, "w", encoding="utf-8") as handle:
        handle.write(encoded)


def main() -> None:
    """Build the two-panel figure, verify the geometry, save the PNG and Base64."""
    ps.style()
    x_patch, y_patch, z_patch = cylinder_patch()
    check_patch(x_patch, y_patch, z_patch)

    figure = plt.figure(figsize=(6.5, 3.3))
    ax_proj = figure.add_axes([0.02, 0.13, 0.30, 0.74])
    ax_solid = figure.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    ax_solid.set_axis_off()
    ax_solid.computed_zorder = False

    draw_projection_panel(ax_proj)

    outline_y, outline_z = quarter_arc()
    path_y = np.concatenate([[0.0], outline_y, [0.0]])
    path_z = np.concatenate([[0.0], outline_z, [0.0]])
    ray_angles = np.radians([30.0, 55.0, 75.0])
    ray_starts = [
        (1.0, float(np.cos(angle)), float(np.sin(angle))) for angle in ray_angles
    ]
    ray_starts.append((1.0, 1.0, 0.0))
    check_rays(ray_starts)

    ps.fit_3d(
        ax_solid,
        [
            (x_patch, y_patch, z_patch),
            (np.zeros_like(path_y), path_y, path_z),
            (
                [item[0] for item in ray_starts],
                [item[1] for item in ray_starts],
                [item[2] for item in ray_starts],
            ),
        ],
        margin=0.12,
    )
    ax_solid.view_init(elev=24, azim=62)

    ax_solid.plot(
        np.zeros_like(path_y), path_y, path_z,
        color=ps.REGION_EDGE, lw=1.4, zorder=2,
    )
    ps.projection_rays(
        ax_solid, ray_starts, axis=0, plane_value=0.0,
        color=RAY_COLOR, zorder=2,
    )

    draw_faces(ax_solid)
    ps.surface(ax_solid, x_patch, y_patch, z_patch, alpha=0.56, stride=3, zorder=6)
    draw_edges(ax_solid)

    ps.axes_3d(ax_solid, signed=False)
    draw_labels(ax_solid)
    figure.text(
        0.72,
        0.010,
        "project along $x$ onto the $yz$-plane",
        color=RAY_COLOR,
        fontsize=8,
        ha="left",
        va="baseline",
    )

    ps.save(figure, "attempt/part1_figure1.png")
    write_base64("attempt/part1_figure1.png", "attempt/part1_figure1.b64.txt")
    print("saved attempt/part1_figure1.png and attempt/part1_figure1.b64.txt")


if __name__ == "__main__":
    main()
