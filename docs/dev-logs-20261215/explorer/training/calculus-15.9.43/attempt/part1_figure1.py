"""Draw the silo as a four-panel composite figure.

Panel (a) keeps the boxed CAS-style assembled silo.
Panel (b) separates the cylinder and hemisphere along z and marks the seam.
Panel (c) shows the axial cross-section in the r-z plane.
Panel (d) plots the radius profile r(z) of the two pieces.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Wedge
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps

RADIUS = 3.0
CYLINDER_HEIGHT = 10.0
TOP = 13.0
EXPLODE_SHIFT = 4.0
THETA_COUNT = 121
CYLINDER_ROW_COUNT = 45
HEMISPHERE_ROW_COUNT = 49
MESH_STRIDE = 3
COLOR_STOPS = (
    "#3b4cc0",
    "#7b3fbf",
    "#c43b8c",
    "#e86a33",
    "#e0aa3e",
    "#3f9a8a",
)
STOP_POSITIONS = np.linspace(0.0, 1.0, len(COLOR_STOPS))
STOP_RGB = np.array([mcolors.to_rgb(color) for color in COLOR_STOPS])


def build_cylinder(
    z_offset: float = 0.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return a cylinder grid with display z and original z coordinates."""
    theta = np.linspace(0.0, 2.0 * np.pi, THETA_COUNT)
    height = np.linspace(0.0, CYLINDER_HEIGHT, CYLINDER_ROW_COUNT)
    theta_grid, height_grid = np.meshgrid(theta, height)
    x_grid = RADIUS * np.cos(theta_grid)
    y_grid = RADIUS * np.sin(theta_grid)
    return x_grid, y_grid, height_grid + z_offset, height_grid


def build_hemisphere() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return the hemisphere grid, from the rim at z=10 to the top at z=13."""
    theta = np.linspace(0.0, 2.0 * np.pi, THETA_COUNT)
    phi = np.linspace(0.5 * np.pi, 0.0, HEMISPHERE_ROW_COUNT)
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    radius = RADIUS * np.sin(phi_grid)
    x_grid = radius * np.cos(theta_grid)
    y_grid = radius * np.sin(theta_grid)
    z_grid = CYLINDER_HEIGHT + RADIUS * np.cos(phi_grid)
    return x_grid, y_grid, z_grid


def color_by_height(height_grid: np.ndarray) -> np.ndarray:
    """Map a height in [0, 13] to the shared multi-hue CAS color ramp."""
    normalized_height = np.clip(height_grid / TOP, 0.0, 1.0)
    facecolors = np.empty(height_grid.shape + (3,), dtype=float)
    for channel in range(3):
        facecolors[..., channel] = np.interp(
            normalized_height,
            STOP_POSITIONS,
            STOP_RGB[:, channel],
        )
    return facecolors


def style_cas_3d(ax) -> None:
    """Apply the boxed CAS frame style used by the original figure."""
    ax.set_axis_on()
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1.0, 1.0, 1.0, 1.0))
        axis.pane.set_edgecolor("#a8a8a8")
        axis.pane.fill = False
        axis._axinfo["grid"]["color"] = (1.0, 1.0, 1.0, 0.0)
        axis._axinfo["grid"]["linewidth"] = 0.0
        axis._axinfo["axisline"]["color"] = (0.35, 0.35, 0.35, 1.0)
    ax.tick_params(labelsize=6.5, pad=-2, colors="#333333")


def plot_surface_cas(ax, x, y, z, colors, zorder=1) -> None:
    """Draw one CAS-style surface piece."""
    ax.plot_surface(
        x,
        y,
        z,
        rstride=MESH_STRIDE,
        cstride=MESH_STRIDE,
        facecolors=colors,
        edgecolor="#353535",
        linewidth=0.22,
        antialiased=True,
        shade=False,
        zorder=zorder,
    )


def projected(ax, x: float, y: float, z: float) -> tuple[float, float]:
    """Project a 3D point into the 2D coordinate space of its axes."""
    return proj3d.proj_transform(x, y, z, ax.get_proj())[:2]


def label_at(ax, point, text, offset, fontsize=9.5, color="#1a1a1a",
             ha="left", va="center", arrow=True) -> None:
    """Attach a label to a 3D point with an optional leader arrow."""
    xy = projected(ax, *point)
    arrowprops = None
    if arrow:
        arrowprops = dict(
            arrowstyle="-",
            color="#555555",
            lw=0.8,
            shrinkA=2,
            shrinkB=2,
        )
    ax.annotate(
        text,
        xy=xy,
        xytext=offset,
        textcoords="offset points",
        fontsize=fontsize,
        color=color,
        ha=ha,
        va=va,
        zorder=40,
        arrowprops=arrowprops,
    )


def draw_assembled_panel(fig, slot, x, y, z, colors) -> None:
    """Panel (a): the original boxed CAS view of the assembled silo."""
    ax = fig.add_subplot(slot, projection="3d")
    plot_surface_cas(ax, x, y, z, colors)
    style_cas_3d(ax)
    ax.set_xlim(-4.2, 4.2)
    ax.set_ylim(-4.2, 4.2)
    ax.set_zlim(-2.0, 15.0)
    ax.set_xticks([-3.0, 0.0, 3.0])
    ax.set_yticks([-3.0, 0.0, 3.0])
    ax.set_zticks([0.0, 5.0, 10.0, 13.0])
    ax.set_box_aspect((8.4, 8.4, 17.0), zoom=0.82)
    ax.view_init(elev=20, azim=30)
    ax.set_xlabel("$x$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_ylabel("$y$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_zlabel("$z$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_title("(a) Assembled silo (CAS view)", fontsize=11, pad=-2)


def draw_exploded_panel(fig, slot, colors_cyl, colors_hemi) -> None:
    """Panel (b): cylinder shifted down 4 units, dome held at its true height."""
    ax = fig.add_subplot(slot, projection="3d")
    ax.computed_zorder = False

    xc, yc, zc_disp, zc_orig = build_cylinder(z_offset=-EXPLODE_SHIFT)
    xh, yh, zh = build_hemisphere()
    plot_surface_cas(ax, xc, yc, zc_disp, color_by_height(zc_orig), zorder=1)
    plot_surface_cas(ax, xh, yh, zh, colors_hemi, zorder=1)

    theta = np.linspace(0.0, 2.0 * np.pi, 240)
    rim_x = RADIUS * np.cos(theta)
    rim_y = RADIUS * np.sin(theta)
    cyl_top = CYLINDER_HEIGHT - EXPLODE_SHIFT
    # Dashed seam circle on the cylinder rim and on the hemisphere rim.
    ax.plot(rim_x, rim_y, np.full_like(theta, cyl_top), color="#222222",
            lw=1.15, dashes=(4, 3), zorder=20)
    ax.plot(rim_x, rim_y, np.full_like(theta, CYLINDER_HEIGHT),
            color="#222222", lw=1.15, dashes=(4, 3), zorder=20)
    # Vertical guides that show how the two rims slide together along z.
    for angle in (0.0, np.pi):
        gx = RADIUS * np.cos(angle)
        gy = RADIUS * np.sin(angle)
        ax.plot([gx, gx], [gy, gy], [cyl_top, CYLINDER_HEIGHT],
                color="#666666", lw=0.9, dashes=(3, 3), zorder=15)

    # Height dimension for the cylinder, drawn beside the body.
    dim_x = 4.4
    z_base = -EXPLODE_SHIFT
    z_top = CYLINDER_HEIGHT - EXPLODE_SHIFT
    ax.plot([dim_x, dim_x], [0.0, 0.0], [z_base, z_top],
            color="#222222", lw=1.0, zorder=30)
    for z_end in (z_base, z_top):
        ax.plot([dim_x - 0.35, dim_x + 0.35], [0.0, 0.0], [z_end, z_end],
                color="#222222", lw=1.0, zorder=30)
    p_bottom = projected(ax, dim_x, 0.0, z_base)
    p_top = projected(ax, dim_x, 0.0, z_top)
    ax.annotate("", xy=p_top, xytext=p_bottom,
                arrowprops=dict(arrowstyle="<->", color="#222222", lw=0.9,
                                shrinkA=0, shrinkB=0),
                zorder=41)
    ax.annotate("cylinder\nheight 10",
                xy=projected(ax, dim_x, 0.0, 0.5 * (z_base + z_top)),
                xytext=(12, 0), textcoords="offset points",
                fontsize=9.5, color="#1a1a1a", ha="left", va="center",
                zorder=41)

    # Radius line from the hemisphere center to the dome surface.
    center = (0.0, 0.0, CYLINDER_HEIGHT)
    phi_r = np.pi / 4.0
    azimuth = np.deg2rad(35.0)
    r_horizontal = RADIUS * np.sin(phi_r)
    surface_point = (
        r_horizontal * np.cos(azimuth),
        r_horizontal * np.sin(azimuth),
        CYLINDER_HEIGHT + RADIUS * np.cos(phi_r),
    )
    ax.plot([center[0], surface_point[0]], [center[1], surface_point[1]],
            [center[2], surface_point[2]], color="#7a2e00", lw=1.7,
            zorder=30)
    ax.scatter([center[0], surface_point[0]],
               [center[1], surface_point[1]],
               [center[2], surface_point[2]],
               color="#7a2e00", s=12, depthshade=False, zorder=31)

    # Labels at the key geometric features.
    # Radius of the cylinder across the visible top opening.
    top_rim_point = (
        RADIUS * np.cos(azimuth),
        RADIUS * np.sin(azimuth),
        cyl_top,
    )
    ax.plot([0.0, top_rim_point[0]], [0.0, top_rim_point[1]],
            [cyl_top, cyl_top], color="#1d3470", lw=1.5, zorder=30)
    ax.scatter([0.0, top_rim_point[0]], [0.0, top_rim_point[1]],
               [cyl_top, cyl_top], color="#1d3470", s=12,
               depthshade=False, zorder=31)
    label_at(ax, (0.5 * top_rim_point[0], 0.5 * top_rim_point[1], cyl_top),
             "radius 3", offset=(0, 14), ha="center")
    label_at(ax, (surface_point[0], surface_point[1],
                  0.5 * (center[2] + surface_point[2])),
             "hemisphere\nradius 3", offset=(40, -6))
    label_at(ax, (0.0, 0.0, TOP), "top at $z = 13$", offset=(-8, 42),
             ha="right")
    label_at(ax, (RADIUS * np.cos(np.deg2rad(55.0)),
                  RADIUS * np.sin(np.deg2rad(55.0)), CYLINDER_HEIGHT),
             "dashed seam\ncircle ($r = 3$)", offset=(12, 44))

    style_cas_3d(ax)
    ax.set_xlim(-5.2, 5.2)
    ax.set_ylim(-5.2, 5.2)
    ax.set_zlim(-6.0, 15.5)
    ax.set_xticks([-3.0, 0.0, 3.0])
    ax.set_yticks([-3.0, 0.0, 3.0])
    ax.set_zticks([-4.0, 0.0, 6.0, 10.0, 13.0])
    ax.set_box_aspect((10.4, 10.4, 21.5), zoom=0.80)
    ax.view_init(elev=18, azim=35)
    ax.set_xlabel("$x$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_ylabel("$y$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_zlabel("$z$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_title("(b) Exploded view: cylinder shifted down 4 units",
                 fontsize=10.5, pad=-2)


def draw_cross_section_panel(fig, slot) -> None:
    """Panel (c): rectangle plus quarter disk in the r-z plane."""
    ax = fig.add_subplot(slot)
    ax.set_axis_off()
    ax.set_aspect("equal", adjustable="box")

    # Shaded pieces.
    ax.add_patch(Rectangle((0.0, 0.0), RADIUS, CYLINDER_HEIGHT,
                           facecolor="#c7d6f2", edgecolor="#35559b",
                           linewidth=1.5, alpha=0.92, zorder=2))
    ax.add_patch(Wedge((0.0, CYLINDER_HEIGHT), RADIUS, 0.0, 90.0,
                       facecolor="#f7d4b2", edgecolor="#b45f1d",
                       linewidth=1.5, alpha=0.95, zorder=2))

    # Axes.
    ax.annotate("", xy=(4.7, 0.0), xytext=(-0.25, 0.0),
                arrowprops=dict(arrowstyle="-|>", color="#111111", lw=1.0,
                                mutation_scale=10, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.annotate("", xy=(0.0, 15.2), xytext=(0.0, -0.3),
                arrowprops=dict(arrowstyle="-|>", color="#111111", lw=1.0,
                                mutation_scale=10, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.text(4.82, -0.12, "$r$", fontsize=12, ha="left", va="top")
    ax.text(-0.14, 15.35, "$z$", fontsize=12, ha="right", va="top")

    # Tick labels.
    for r_tick in (0.0, RADIUS):
        ax.plot([r_tick, r_tick], [-0.12, 0.12], color="#111111", lw=0.9,
                zorder=6)
    ax.text(RADIUS, -0.22, "3", fontsize=9, ha="center", va="top")
    for z_tick in (0.0, CYLINDER_HEIGHT, TOP):
        ax.plot([-0.12, 0.12], [z_tick, z_tick], color="#111111", lw=0.9,
                zorder=6)
    ax.text(-0.22, 0.0, "0", fontsize=9, ha="right", va="center")
    ax.text(-0.22, CYLINDER_HEIGHT, "10", fontsize=9, ha="right", va="center")
    ax.text(-0.22, TOP, "13", fontsize=9, ha="right", va="center")

    # Seam line z = 10.
    ax.plot([0.0, 4.35], [CYLINDER_HEIGHT, CYLINDER_HEIGHT], color="#333333",
            lw=1.05, dashes=(5, 3), zorder=5)
    ax.text(1.5, 9.52, "$z = 10$ (seam)", fontsize=9, color="#333333",
            ha="center", va="top",
            bbox=dict(facecolor="#eef2fa", edgecolor="none", alpha=0.92,
                      pad=1.0), zorder=8)

    # Dimension r = 3 below the base.
    ax.annotate("", xy=(RADIUS, -0.55), xytext=(0.0, -0.55),
                arrowprops=dict(arrowstyle="<->", color="#111111", lw=0.95,
                                mutation_scale=8, shrinkA=0, shrinkB=0),
                zorder=6)
    for r_end in (0.0, RADIUS):
        ax.plot([r_end, r_end], [-0.40, -0.70], color="#111111", lw=0.8,
                zorder=6)
    ax.text(RADIUS / 2.0, -0.78, "$r = 3$", fontsize=9.5, ha="center",
            va="top")

    # Dimension h = 10 to the right of the rectangle.
    dim_r = 3.72
    ax.annotate("", xy=(dim_r, CYLINDER_HEIGHT), xytext=(dim_r, 0.0),
                arrowprops=dict(arrowstyle="<->", color="#111111", lw=0.95,
                                mutation_scale=8, shrinkA=0, shrinkB=0),
                zorder=6)
    for z_end in (0.0, CYLINDER_HEIGHT):
        ax.plot([dim_r - 0.14, dim_r + 0.14], [z_end, z_end],
                color="#111111", lw=0.8, zorder=6)
    ax.text(dim_r + 0.15, CYLINDER_HEIGHT / 2.0, "$h = 10$", fontsize=9.5,
            ha="left", va="center", rotation=90)

    # Top point label and arc equation.
    ax.scatter([0.0], [TOP], color="#111111", s=16, zorder=8)
    ax.annotate("top $(0, 13)$", xy=(0.0, TOP), xytext=(10, 6),
                textcoords="offset points", fontsize=9.5, ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color="#555555", lw=0.8),
                zorder=9)
    arc_angle = np.deg2rad(38.0)
    arc_point = (RADIUS * np.cos(arc_angle),
                 CYLINDER_HEIGHT + RADIUS * np.sin(arc_angle))
    ax.annotate("$r^2 + (z - 10)^2 = 9$\n$z \\geq 10$", xy=arc_point,
                xytext=(2.95, 12.55), fontsize=9.5, ha="left", va="center",
                color="#8a3d08",
                arrowprops=dict(arrowstyle="-", color="#8a3d08", lw=0.85),
                zorder=9)

    # Region labels.
    ax.text(1.42, 4.7, "cylinder\n(rectangle)", fontsize=10.5,
            color="#1d3470", ha="center", va="center", zorder=9)
    ax.text(1.15, 11.22, "hemisphere\n(quarter disk)", fontsize=10.5,
            color="#7a3a06", ha="center", va="center", zorder=9)

    ax.set_xlim(-1.0, 6.1)
    ax.set_ylim(-1.25, 15.6)
    ax.set_title("(c) Axial cross-section in the $r$–$z$ plane\n"
                 "rectangle rotated about $z$ + quarter disk rotated about $z$",
                 fontsize=10.5, pad=8)


def draw_profile_panel(fig, slot) -> None:
    """Panel (d): radius r as a function of height z."""
    ax = fig.add_subplot(slot)
    ax.set_axis_off()

    z_wall = np.linspace(0.0, CYLINDER_HEIGHT, 200)
    r_wall = np.full_like(z_wall, RADIUS)
    z_dome = np.linspace(CYLINDER_HEIGHT, TOP, 240)
    r_dome = np.sqrt(np.maximum(RADIUS**2 - (z_dome - CYLINDER_HEIGHT) ** 2, 0.0))

    ax.fill_between(z_wall, 0.0, r_wall, color="#c7d6f2", alpha=0.60,
                    zorder=1)
    ax.fill_between(z_dome, 0.0, r_dome, color="#f7d4b2", alpha=0.80,
                    zorder=1)
    ax.plot(z_wall, r_wall, color="#35559b", lw=2.2, zorder=4)
    ax.plot(z_dome, r_dome, color="#b45f1d", lw=2.2, zorder=4)

    # Axes.
    ax.annotate("", xy=(15.2, 0.0), xytext=(-0.4, 0.0),
                arrowprops=dict(arrowstyle="-|>", color="#111111", lw=1.0,
                                mutation_scale=10, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.annotate("", xy=(0.0, 4.0), xytext=(0.0, -0.4),
                arrowprops=dict(arrowstyle="-|>", color="#111111", lw=1.0,
                                mutation_scale=10, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.text(15.3, -0.12, "$z$", fontsize=12, ha="left", va="top")
    ax.text(-0.25, 4.12, "$r$", fontsize=12, ha="right", va="top")

    for z_tick in (0.0, CYLINDER_HEIGHT, TOP):
        ax.plot([z_tick, z_tick], [-0.10, 0.10], color="#111111", lw=0.9,
                zorder=6)
    ax.text(CYLINDER_HEIGHT, -0.20, "%g" % CYLINDER_HEIGHT, fontsize=9,
            ha="center", va="top")
    ax.text(TOP, -0.20, "%g" % TOP, fontsize=9, ha="center", va="top")
    for r_tick in (0.0, RADIUS):
        ax.plot([-0.12, 0.12], [r_tick, r_tick], color="#111111", lw=0.9,
                zorder=6)
    ax.text(-0.20, RADIUS, "%g" % RADIUS, fontsize=9, ha="right",
            va="center")
    ax.text(-0.15, -0.18, "0", fontsize=9, ha="right", va="top")

    # Seam line and top marker.
    ax.plot([CYLINDER_HEIGHT, CYLINDER_HEIGHT], [0.0, RADIUS], color="#333333",
            lw=1.0, dashes=(5, 3), zorder=5)
    ax.scatter([CYLINDER_HEIGHT], [RADIUS], color="#111111", s=16, zorder=8)
    ax.scatter([TOP], [0.0], color="#111111", s=16, zorder=8)

    ax.annotate("seam $z = 10$", xy=(CYLINDER_HEIGHT, RADIUS),
                xytext=(-10, 14), textcoords="offset points", fontsize=9,
                ha="right", va="bottom",
                arrowprops=dict(arrowstyle="-", color="#555555", lw=0.8),
                zorder=9)
    ax.annotate("top $z = 13$", xy=(TOP, 0.0), xytext=(8, 6),
                textcoords="offset points", fontsize=9, ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color="#555555", lw=0.8),
                zorder=9)

    ax.text(4.4, 1.45, "cylinder: $0 \\leq z \\leq 10$\n$r = 3$",
            fontsize=9.5, color="#1d3470", ha="center", va="center",
            zorder=9)
    ax.annotate("hemisphere:\n$10 \\leq z \\leq 13$\n"
                "$r = \\sqrt{9 - (z - 10)^2}$",
                xy=(12.70, 1.30), xytext=(13.25, 2.72), fontsize=9.0,
                color="#7a3a06", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color="#7a3a06", lw=0.85),
                zorder=9)

    ax.set_xlim(-1.0, 16.9)
    ax.set_ylim(-0.85, 4.3)
    ax.set_title("(d) Radius profile $r(z)$ of the two pieces\n"
                 "wall $r = 3$; dome is a quarter-circle in $r$ and $z$",
                 fontsize=10.5, pad=8)


def main() -> None:
    """Create and save the four-panel composite figure."""
    ps.style()
    fig = plt.figure(figsize=(10.6, 10.4))
    grid = fig.add_gridspec(
        2,
        2,
        left=0.015,
        right=0.985,
        top=0.945,
        bottom=0.015,
        wspace=0.045,
        hspace=0.14,
    )

    x_cyl, y_cyl, z_cyl, _ = build_cylinder()
    x_hemi, y_hemi, z_hemi = build_hemisphere()
    colors_cyl = color_by_height(z_cyl)
    colors_hemi = color_by_height(z_hemi)

    # Assemble one connected grid for panel (a), as in the original figure.
    x_all = np.concatenate((x_cyl, x_hemi[1:, :]), axis=0)
    y_all = np.concatenate((y_cyl, y_hemi[1:, :]), axis=0)
    z_all = np.concatenate((z_cyl, z_hemi[1:, :]), axis=0)
    colors_all = np.concatenate((colors_cyl, colors_hemi[1:, :]), axis=0)

    draw_assembled_panel(fig, grid[0, 0], x_all, y_all, z_all, colors_all)
    draw_exploded_panel(fig, grid[0, 1], colors_cyl, colors_hemi)
    draw_cross_section_panel(fig, grid[1, 0])
    draw_profile_panel(fig, grid[1, 1])

    output_path = Path(__file__).resolve().parent / "part1_figure1.png"
    fig.savefig(output_path, dpi=200, facecolor="white", bbox_inches="tight",
                pad_inches=0.10)
    plt.close(fig)
    print("saved", output_path.name)
    print("height range", float(z_all.min()), float(z_all.max()))


if __name__ == "__main__":
    main()
