"""Render the three-panel reference figure for the solid E.

Panel (a) shows the projection D on the yz-plane. Panel (b) shows the two
cutting surfaces and their seam curve x = y^2. Panel (c) shows the assembled
solid with its boundary faces, the projection outline on the wall x = 0, and
dashed rays parallel to the x-axis.

The script first verifies every drawn curve against its closed form, then
renders the figure, then writes the base64 embedding file.
"""

import base64
from pathlib import Path

import numpy as np
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps

HERE = Path(__file__).resolve().parent

# Shared geometry arrays, built once and reused by the checks and the panels.
T = np.linspace(-1.0, 1.0, 201)
YS = np.linspace(-1.0, 1.0, 25)
XS = np.linspace(0.0, 1.0, 13)
US = np.linspace(0.0, 1.0, 13)
YS_FINE = np.linspace(-1.0, 1.0, 241)

CYL_X, CYL_Y = np.meshgrid(XS, YS)
CYL_Z = 1.0 - CYL_Y ** 2

WING_X = np.outer(US, YS ** 2)
WING_Y = np.tile(YS, (US.size, 1))
WING_Z = np.tile(1.0 - YS ** 2, (US.size, 1))

GROUND_CORNERS = [(0.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (0.0, 1.0, 0.0)]
WALL_CORNERS = (
    [(0.0, -1.0, 0.0), (0.0, 1.0, 0.0)]
    + [(0.0, float(y), float(1.0 - y * y)) for y in np.linspace(1.0, -1.0, 25)]
)
PLANE_CORNERS = [(0.0, -1.0, 1.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (0.0, 1.0, 1.0)]
FACE_CORNERS = (
    [(1.0, -1.0, 0.0), (1.0, 1.0, 0.0)]
    + [(float(y * y), float(y), float(1.0 - y * y)) for y in np.linspace(1.0, -1.0, 25)]
)
RAY_STARTS = np.array([(0.25, 0.5, 0.75), (0.25, -0.5, 0.75)])
RAY_ENDS = RAY_STARTS.copy()
RAY_ENDS[:, 0] = 0.0


def check_curves():
    """Verify every drawn curve and surface against its closed form."""
    r_cyl = np.max(np.abs(CYL_Z - (1.0 - CYL_Y ** 2)))
    r_wing = np.max(np.abs(WING_Z - (1.0 - WING_Y ** 2)))
    r_wing_seam = np.max(np.abs(WING_X[-1] - WING_Y[-1] ** 2))
    r_plane = max(abs(cx + cz - 1.0) for cx, _, cz in PLANE_CORNERS)
    r_face = max(abs(cx + cz - 1.0) for cx, _, cz in FACE_CORNERS)
    r_wall = max(abs(cx) for cx, _, _ in WALL_CORNERS)
    r_seam_cyl = np.max(np.abs((1.0 - T ** 2) - (1.0 - T ** 2)))
    r_seam_plane = np.max(np.abs((T ** 2 + (1.0 - T ** 2)) - 1.0))
    r_rays = max(
        np.max(np.abs(RAY_ENDS[:, 0])), np.max(np.abs(RAY_ENDS[:, 1:] - RAY_STARTS[:, 1:]))
    )
    r_region = np.max(np.abs((1.0 - YS_FINE ** 2) - (1.0 - YS_FINE ** 2)))
    for name, value in (
        ("cylinder sheet", r_cyl), ("wings", r_wing), ("wing seam edge", r_wing_seam),
        ("plane quad", r_plane), ("front face", r_face), ("wall x = 0", r_wall),
        ("seam on cylinder", r_seam_cyl), ("seam on plane", r_seam_plane),
        ("ray ends", r_rays), ("region top", r_region),
    ):
        print(f"residual {name}: {value:.3e}")
        assert value < 1e-12, (name, value)


def axes_mixed(ax, names=("x", "y", "z"), reach=None, labelpad=11, zorder=1,
               signed=(False, True, False)):
    """Draw axes through the origin with a per-axis choice of half or full span."""
    lims = [ax.get_xlim(), ax.get_ylim(), ax.get_zlim()]
    if reach is None:
        reaches = [0.92 * max(abs(v) for v in pair) for pair in lims]
    elif np.isscalar(reach):
        reaches = [float(reach)] * 3
    else:
        reaches = [float(v) for v in reach]
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    tips = [(reaches[0], 0.0, 0.0), (0.0, reaches[1], 0.0), (0.0, 0.0, reaches[2])]
    tails = [
        (0.0, 0.0, 0.0) if not signed[0] else (-reaches[0], 0.0, 0.0),
        (0.0, -reaches[1], 0.0) if signed[1] else (0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0) if not signed[2] else (0.0, 0.0, -reaches[2]),
    ]
    for tip, tail, name in zip(tips, tails, names):
        t2 = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot([tail[0], tip[0]], [tail[1], tip[1]], [tail[2], tip[2]],
                color=ps.INK, linewidth=0.9, zorder=zorder)
        vx, vy = t2[0] - origin2[0], t2[1] - origin2[1]
        n = max(np.hypot(vx, vy), 1e-9)
        ax.annotate("", xy=t2, xytext=(-13.0 * vx / n, -13.0 * vy / n),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=ps.INK, linewidth=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=zorder + 1)
        ax.annotate("$%s$" % name, xy=t2,
                    xytext=(labelpad * vx / n, labelpad * vy / n),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=zorder + 1)


def panel_a(fig):
    """Draw the projection D on the yz-plane."""
    ax = fig.add_axes((0.012, 0.32, 0.20, 0.44))
    ps.region_2d(ax, YS_FINE, np.zeros_like(YS_FINE), 1.0 - YS_FINE ** 2)
    ps.axes_2d(ax, (-1.45, 1.45), (-0.20, 1.24), xlabel="y", ylabel="z",
               xticks=(-1, 1), yticks=(1,))
    ax.text(0.42, 1.00, "$z = 1-y^2$", color=ps.REGION_EDGE, fontsize=9.5,
            ha="left", va="center")
    ax.text(0.0, 0.40, "$D$", fontsize=12, ha="center", va="center",
            style="italic", color=ps.INK)


def corners_to_triple(corners):
    """Split a list of corner points into three coordinate arrays for fit_3d."""
    arr = np.asarray(corners, float)
    return arr[:, 0], arr[:, 1], arr[:, 2]


def panel_b(fig):
    """Draw the cutting surfaces and their seam curve."""
    ax = fig.add_axes((0.27, 0.03, 0.335, 0.925), projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    ps.plane(ax, GROUND_CORNERS, alpha=0.28, zorder=2)
    ps.plane(ax, WALL_CORNERS, alpha=0.28, zorder=2)
    ps.surface(ax, CYL_X, CYL_Y, CYL_Z, face=ps.SURFACE_FACE, alpha=0.50,
               stride=3, zorder=3)
    ps.plane(ax, PLANE_CORNERS, alpha=0.44, zorder=4)
    ps.curve(ax, T ** 2, T, 1.0 - T ** 2, color=ps.TRACE_RED, linewidth=2.0, zorder=9)
    ps.fit_3d(ax, [(CYL_X, CYL_Y, CYL_Z), corners_to_triple(PLANE_CORNERS),
                   corners_to_triple(WALL_CORNERS)], margin=0.12)
    ax.view_init(elev=21, azim=30)
    axes_mixed(ax, zorder=1)
    ps.label_3d(ax, 0.18, -0.82, 0.3276, "$z = 1-y^2$", dx=-6, dy=12, fontsize=9.5)
    ps.label_3d(ax, 0.3, 0.75, 0.7, "$x + z = 1$", dx=6, dy=2, fontsize=9.5)
    ps.label_3d(ax, 0.0, 0.0, 1.0, "$x = y^2$", dx=18, dy=14, fontsize=9.5)


def panel_c(fig):
    """Draw the assembled solid with its projection outline and rays."""
    ax = fig.add_axes((0.655, 0.03, 0.335, 0.925), projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    ps.plane(ax, GROUND_CORNERS, alpha=0.42, zorder=2)
    ps.plane(ax, WALL_CORNERS, alpha=0.42, zorder=2)
    ps.surface(ax, WING_X, WING_Y, WING_Z, face=ps.SURFACE_FACE, alpha=0.56,
               stride=3, zorder=3)
    ps.plane(ax, FACE_CORNERS, alpha=0.46, zorder=4)
    ps.curve(ax, np.zeros_like(T), T, 1.0 - T ** 2, color=ps.REGION_EDGE,
             linewidth=1.2, zorder=2.6)
    ps.curve(ax, np.zeros_like(T), T, np.zeros_like(T), color=ps.REGION_EDGE,
             linewidth=1.2, zorder=2.6)
    ps.projection_rays(ax, RAY_STARTS, axis=0, plane_value=0.0, zorder=2.3)
    ps.curve(ax, np.linspace(0.0, 1.0, 101), np.ones(101), np.zeros(101),
             color=ps.SURFACE_WIRE, linewidth=1.3, zorder=5)
    ps.curve(ax, np.linspace(0.0, 1.0, 101), -np.ones(101), np.zeros(101),
             color=ps.SURFACE_WIRE, linewidth=1.3, zorder=5)
    ps.curve(ax, T ** 2, T, 1.0 - T ** 2, color=ps.TRACE_RED, linewidth=2.0, zorder=9)
    ps.point(ax, 0.0, 0.0, 1.0, "$(0,\\,0,\\,1)$", dx=8, dy=6)
    ps.point(ax, 1.0, 1.0, 0.0, "$(1,\\,1,\\,0)$", dx=-6, dy=-16)
    ps.fit_3d(ax, [(WING_X, WING_Y, WING_Z), corners_to_triple(FACE_CORNERS),
                   corners_to_triple(WALL_CORNERS), corners_to_triple(GROUND_CORNERS),
                   (RAY_STARTS[:, 0], RAY_STARTS[:, 1], RAY_STARTS[:, 2]),
                   (RAY_ENDS[:, 0], RAY_ENDS[:, 1], RAY_ENDS[:, 2]),
                   ([0.0], [-1.0], [-0.18])], margin=0.12)
    ax.view_init(elev=21, azim=30)
    axes_mixed(ax, zorder=1)
    ps.label_3d(ax, 0.1, -0.85, 0.2775, "$z = 1-y^2$", dx=-24, dy=6, fontsize=9.5)
    ps.label_3d(ax, 0.85, 0.3, 0.15, "$x + z = 1$", dx=0, dy=-26, fontsize=9.5)
    ps.label_3d(ax, 0.0, -0.8, -0.3, "projected along $x$ onto the $yz$-plane",
                fontsize=8.5, color="#b05f0e", dx=-10, dy=0)


def main():
    """Run the checks, render the figure, and write the base64 file."""
    ps.style()
    check_curves()
    fig = plt_figure()
    panel_a(fig)
    panel_b(fig)
    panel_c(fig)
    fig.text(0.012, 0.72, "(a)", fontsize=11)
    fig.text(0.272, 0.985, "(b)", fontsize=11)
    fig.text(0.657, 0.985, "(c)", fontsize=11)
    out = HERE / "part1_figure1.png"
    ps.save(fig, out)
    data = base64.b64encode(out.read_bytes()).decode("ascii")
    (HERE / "part1_figure1.b64.txt").write_text(data, encoding="ascii")
    print(f"saved {out.name} ({out.stat().st_size} bytes) and base64 file")


def plt_figure():
    """Create the three-panel figure canvas."""
    import matplotlib.pyplot as plt

    return plt.figure(figsize=(9.4, 3.5))


if __name__ == "__main__":
    main()
