"""Reusable drawing helpers that extend the reference plotting module.

The helpers in this module keep the measured colours of the reference style.
They add three things that the reference module does not carry:

1. A clean coordinate axis frame whose arrow heads scale with the length of the axis.
2. An explicit drawing order, so a surface never hides an axis or a trace.
3. A two dimensional panel with crossing axes, arrow heads, and selected ticks.
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

import plot_style

INK = plot_style.INK
SURFACE_BLUE = "#4d5fc0"
SURFACE_ORANGE = "#e8963c"
SURFACE_TEAL = "#3f8f8a"
SURFACE_WINE = "#9c4a5e"
TRACE_RED = "#cc2222"
REGION_FILL = "#f7c9a0"
REGION_EDGE = "#e08a2e"


def make_3d(figsize=(3.4, 3.0)):
    """Return a white 3D panel with panes and ticks removed and a fixed drawing order."""
    figure = plt.figure(figsize=figsize)
    axes = figure.add_subplot(111, projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    axes.patch.set_alpha(0.0)
    return figure, axes


def shaded_surface(axes, x_grid, y_grid, z_grid, color=SURFACE_BLUE, alpha=0.55,
                   stride=5, wire="#1e2a72", line_width=0.35, zorder=2):
    """Draw a translucent surface with the reference face gradient and mesh."""
    contrast = min(1.9, 0.60 / alpha)
    colors = plot_style._shade(x_grid, y_grid, z_grid, color, contrast=contrast)
    axes.plot_surface(x_grid, y_grid, z_grid, rstride=stride, cstride=stride,
                      facecolors=colors, alpha=alpha, linewidth=line_width,
                      edgecolor=wire, antialiased=True, shade=False, zorder=zorder)


def flat_patch(axes, corners, color="#b0a89a", alpha=0.34, edge="#6f6f6f",
               line_width=0.6, zorder=1):
    """Draw one flat quadrilateral patch, used for a wall, a floor, or a cut plane."""
    corners = np.asarray(corners, dtype=float)
    steps = 8
    first = corners[1] - corners[0]
    second = corners[3] - corners[0]
    unit = np.linspace(0.0, 1.0, steps)
    grid_u, grid_v = np.meshgrid(unit, unit)
    x_grid = corners[0][0] + grid_u * first[0] + grid_v * second[0]
    y_grid = corners[0][1] + grid_u * first[1] + grid_v * second[1]
    z_grid = corners[0][2] + grid_u * first[2] + grid_v * second[2]
    colors = plot_style._shade(x_grid, y_grid, z_grid, color, flat_normal=True,
                               near=1.10, far=0.66)
    axes.plot_surface(x_grid, y_grid, z_grid, facecolors=colors, alpha=alpha,
                      linewidth=0.0, antialiased=True, shade=False, zorder=zorder)
    closed = np.vstack([corners, corners[:1]])
    axes.plot(closed[:, 0], closed[:, 1], closed[:, 2], color=edge,
              linewidth=line_width, zorder=zorder + 1)


def draw_curve(axes, points, color=TRACE_RED, width=1.4, zorder=8):
    """Draw one highlighted space curve on top of every surface."""
    points = np.asarray(points, dtype=float)
    axes.plot(points[0], points[1], points[2], color=color, linewidth=width,
              zorder=zorder, solid_capstyle="round")


def set_limits(axes, x_values, y_values, z_values, margin=0.05):
    """Set the three limits from the data with a small margin and no rounding."""
    for setter, values in ((axes.set_xlim, x_values), (axes.set_ylim, y_values),
                           (axes.set_zlim, z_values)):
        array = np.asarray(values, dtype=float)
        low, high = float(np.nanmin(array)), float(np.nanmax(array))
        pad = max(high - low, 1e-6) * margin
        setter(low - pad, high + pad)
    axes.set_box_aspect((1.0, 1.0, 1.0))


def _arrow_head(axes, tip, direction, length, width_ratio=0.42, zorder=12):
    """Draw a two stroke arrow head at the end of one axis."""
    tip = np.asarray(tip, dtype=float)
    direction = np.asarray(direction, dtype=float)
    direction = direction / max(np.linalg.norm(direction), 1e-12)
    back = -direction * length
    side = np.cross(direction, [0.0, 0.0, 1.0])
    if np.linalg.norm(side) < 1e-9:
        side = np.array([1.0, 0.0, 0.0])
    side = side / np.linalg.norm(side)
    for sign in (1.0, -1.0):
        corner = tip + back + side * length * width_ratio * sign
        axes.plot([tip[0], corner[0]], [tip[1], corner[1]], [tip[2], corner[2]],
                  color=INK, linewidth=0.9, zorder=zorder)


def draw_axes(axes, names=("x", "y", "z"), shrink=0.92, label_offset=0.16,
              label_size=11, zorder=11):
    """Draw three axes through the origin with proportional arrow heads and labels.

    The arm length follows the limit of each axis, so a short axis keeps a short frame
    and a long axis reaches the border of the panel.
    """
    limits = [axes.get_xlim(), axes.get_ylim(), axes.get_zlim()]
    arms = [shrink * max(abs(low), abs(high)) for low, high in limits]
    vectors = [np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0]),
               np.array([0.0, 0.0, 1.0])]
    labels = []
    for arm, vector in zip(arms, vectors):
        start = -0.90 * arm * vector
        tip = arm * vector
        axes.plot([start[0], tip[0]], [start[1], tip[1]], [start[2], tip[2]],
                  color=INK, linewidth=0.9, zorder=zorder)
        _arrow_head(axes, tip, vector, 0.09 * arm)
        labels.append((tip, vector))
    for (tip, vector), name in zip(labels, names):
        position = tip + vector * (label_offset * max(arms))
        axes.text(position[0], position[1], position[2], "$%s$" % name,
                  fontsize=label_size, color=INK, ha="center", va="center",
                  zorder=zorder + 1)


def add_panel_2d(figure, rect, x_range, y_range, x_label="$x$", y_label="$y$",
                 ticks=None, equal=True):
    """Add one flat panel with crossing axes, arrow heads, and selected tick marks."""
    axes = figure.add_axes(rect)
    axes.set_facecolor("white")
    for spine in ("left", "bottom", "right", "top"):
        axes.spines[spine].set_visible(False)
    axes.set_xticks([])
    axes.set_yticks([])
    x_low, x_high = x_range
    y_low, y_high = y_range
    axes.set_xlim(x_low, x_high)
    axes.set_ylim(y_low, y_high)
    if equal:
        axes.set_aspect("equal")
    axes.annotate("", xy=(x_high, 0.0), xytext=(0.0, 0.0),
                  arrowprops=dict(arrowstyle="-|>", color=INK, linewidth=0.9,
                                  mutation_scale=9, shrinkA=0, shrinkB=0), zorder=8)
    axes.annotate("", xy=(0.0, y_high), xytext=(0.0, 0.0),
                  arrowprops=dict(arrowstyle="-|>", color=INK, linewidth=0.9,
                                  mutation_scale=9, shrinkA=0, shrinkB=0), zorder=8)
    axes.text(x_high, -0.075 * (y_high - y_low), x_label, fontsize=10,
              ha="right", va="top", color=INK)
    axes.text(0.0, y_high, y_label, fontsize=10, ha="left", va="bottom", color=INK)
    if ticks is None:
        ticks = {}
    for value, text in ticks.get("x", ()):
        axes.plot([value, value], [-0.022 * (y_high - y_low), 0.022 * (y_high - y_low)],
                  color=INK, linewidth=0.9, zorder=9)
        axes.annotate(text, xy=(value, 0.0), xytext=(0, -7), textcoords="offset points",
                      ha="center", va="top", fontsize=9, color=INK, zorder=9)
    for value, text in ticks.get("y", ()):
        axes.plot([-0.022 * (x_high - x_low), 0.022 * (x_high - x_low)], [value, value],
                  color=INK, linewidth=0.9, zorder=9)
        axes.annotate(text, xy=(0.0, value), xytext=(-7, 0), textcoords="offset points",
                      ha="right", va="center", fontsize=9, color=INK, zorder=9)
    return axes


def fill_region(axes, x_values, lower, upper, color=REGION_FILL, edge=REGION_EDGE,
                alpha=0.85):
    """Fill the region between two curves and keep its boundary line."""
    axes.fill_between(x_values, lower, upper, color=color, alpha=alpha,
                      edgecolor=edge, linewidth=1.0, zorder=2)


def save_figure(figure, path):
    """Save one figure with a tight bounding box and a white background."""
    figure.savefig(path, dpi=240, bbox_inches="tight", pad_inches=0.06,
                   facecolor="white")
    plt.close(figure)
