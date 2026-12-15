"""Plotting helpers for the reference calculus solution style.

The module draws clean white-background figures with no grid, no title, and no legend.
Use `surface` for a filled blue-violet boundary surface, `wireframe` for a pale trace net,
`curve` for a highlighted trace, and `region_2d` for an orange plane region.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection

INK = "#111111"
SURFACE_FACE = "#4650ff"
SURFACE_WIRE = "#1c2782"
PLANE_FACE = "#b8aa99"
PLANE_EDGE = "#666666"
WIRE_GRAY = "#b6b6b6"
TRACE_RED = "#e02020"
TRACE_BLUE = "#2048ee"
TRACE_TEAL = "#1f8f8f"
REGION_FILL = "#fee6cc"
REGION_EDGE = "#ff8a1f"
CURVE_ORANGE = "#f39a3d"


def style():
    """Set the shared font and line defaults."""
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "font.family": "serif",
        "font.serif": ["Cambria", "STIX Two Text", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 10,
        "axes.linewidth": 0.9,
        "figure.dpi": 220,
        "savefig.dpi": 220,
    })


def figure_3d(figsize=(3.4, 3.1), rect=(0.04, 0.05, 0.92, 0.90)):
    """Create one clean 3D axes in the given figure rectangle."""
    fig = plt.figure(figsize=figsize)
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    return fig, ax


def _all_points(arrays):
    """Stack several coordinate triples and drop non-finite points."""
    chunks = []
    for x, y, z in arrays:
        a = np.column_stack([np.asarray(x).ravel(), np.asarray(y).ravel(),
                             np.asarray(z).ravel()])
        chunks.append(a)
    pts = np.vstack(chunks)
    return pts[np.isfinite(pts).all(axis=1)]


def fit_3d(ax, arrays, margin=0.08, reach=None, zoom=1.38):
    """Set isotropic limits around all plotted geometry and keep the origin visible."""
    pts = _all_points(arrays)
    if pts.size == 0:
        pts = np.array([[0.0, 0.0, 0.0]])
    low, high = pts.min(axis=0), pts.max(axis=0)
    center = 0.5 * (low + high)
    span = float(np.max(high - low)) * (1.0 + 2.0 * margin)
    span = max(span, 1.0)
    if reach is not None:
        span = max(span, 2.0 * float(reach) * (1.0 + margin))
    for setter, c in ((ax.set_xlim, center[0]), (ax.set_ylim, center[1]),
                      (ax.set_zlim, center[2])):
        setter(c - 0.5 * span, c + 0.5 * span)
    ax.set_box_aspect((1.0, 1.0, 1.0), zoom=zoom)
    return center, span


def _lighting(X, Y, Z, face, alpha=0.56, contrast=1.0):
    """Return facecolors with a soft normal and depth gradient."""
    xs, ys, zs = (np.asarray(a, float) for a in (X, Y, Z))
    dx, dy, dz = np.gradient(xs, axis=1), np.gradient(ys, axis=1), np.gradient(zs, axis=1)
    ex, ey, ez = np.gradient(xs, axis=0), np.gradient(ys, axis=0), np.gradient(zs, axis=0)
    nx, ny, nz = dy * ez - dz * ey, dz * ex - dx * ez, dx * ey - dy * ex
    norm = np.sqrt(nx * nx + ny * ny + nz * nz)
    norm = np.where(norm < 1e-12, 1.0, norm)
    nx, ny, nz = nx / norm, ny / norm, nz / norm
    key = np.array([-0.45, -0.62, 0.65])
    key = key / np.linalg.norm(key)
    fill = np.array([0.60, -0.30, 0.35])
    fill = fill / np.linalg.norm(fill)
    lam = 0.72 * np.abs(nx * key[0] + ny * key[1] + nz * key[2])
    lam += 0.28 * np.abs(nx * fill[0] + ny * fill[1] + nz * fill[2])
    shade = 0.72 + 0.34 * lam
    axis = np.array([-0.55, -0.62, 0.56])
    axis = axis / np.linalg.norm(axis)
    along = xs * axis[0] + ys * axis[1] + zs * axis[2]
    span = np.nanmax(along) - np.nanmin(along)
    t = (along - np.nanmin(along)) / (span if span > 1e-9 else 1.0)
    depth = 1.06 - 0.28 * t
    bright = np.clip(shade * depth, 0.58, 1.16)
    base = np.array(mcolors.to_rgb(face))
    colors = np.clip(base[None, None, :] * bright[..., None], 0.0, 1.0)
    return colors


def surface(ax, X, Y, Z, face=SURFACE_FACE, alpha=0.56, stride=3,
            wire=SURFACE_WIRE, linewidth=0.38, gradient=True, zorder=3):
    """Draw a smooth translucent surface with a fine dark mesh."""
    kwargs = dict(rstride=stride, cstride=stride, alpha=alpha, edgecolor=wire,
                  linewidth=linewidth, antialiased=True, shade=False, zorder=zorder)
    if gradient:
        kwargs["facecolors"] = _lighting(X, Y, Z, face, alpha=alpha)
    else:
        kwargs["color"] = face
    ax.plot_surface(X, Y, Z, **kwargs)


def wireframe(ax, X, Y, Z, color=WIRE_GRAY, stride=2, linewidth=0.42):
    """Draw a pale pencil-style wireframe with no fill."""
    X, Y, Z = (np.asarray(a, float) for a in (X, Y, Z))
    rows, cols = X.shape
    segments = []
    for i in range(0, rows, stride):
        for j in range(cols - 1):
            segments.append([(X[i, j], Y[i, j], Z[i, j]),
                             (X[i, j + 1], Y[i, j + 1], Z[i, j + 1])])
    for j in range(0, cols, stride):
        for i in range(rows - 1):
            segments.append([(X[i, j], Y[i, j], Z[i, j]),
                             (X[i + 1, j], Y[i + 1, j], Z[i + 1, j])])
    coll = Line3DCollection(segments, colors=color, linewidths=linewidth,
                            alpha=0.92, zorder=2)
    ax.add_collection3d(coll)


def curve(ax, X, Y, Z, color=TRACE_RED, linewidth=2.0, zorder=9):
    """Draw a highlighted trace or boundary curve."""
    ax.plot(X, Y, Z, color=color, lw=linewidth, zorder=zorder,
            solid_capstyle="round")


def projection_rays(ax, points, axis, plane_value=0.0, color="#8a5a2b",
                    linewidth=1.0, dashes=(4, 3), mark=True, zorder=8):
    """Draw dashed rays parallel to one axis from 3D points to a coordinate plane."""
    pts = np.asarray(points, float).reshape(-1, 3)
    ends = pts.copy()
    ends[:, axis] = plane_value
    for p, q in zip(pts, ends):
        ax.plot([p[0], q[0]], [p[1], q[1]], [p[2], q[2]],
                color=color, lw=linewidth, ls=(0, dashes), zorder=zorder)
    if mark:
        ax.scatter(ends[:, 0], ends[:, 1], ends[:, 2], color=color, s=10,
                   depthshade=False, zorder=zorder + 1)
    return ends


def plane(ax, corners, face=PLANE_FACE, alpha=0.46, edge=PLANE_EDGE,
          linewidth=0.55, zorder=2):
    """Draw a translucent planar face from three or more corner points."""
    corners = np.asarray(corners, float)
    poly = Poly3DCollection([corners], facecolors=[mcolors.to_rgba(face, alpha)],
                            edgecolors=edge, linewidths=linewidth, zorder=zorder)
    ax.add_collection3d(poly)


def axes_3d(ax, names=("x", "y", "z"), reach=None, labelpad=11, zorder=12,
            signed=True):
    """Draw black axes through the origin with arrow tips and italic labels.

    Set signed=False for a solid in the first octant. The three positive half-axes
    then start at the origin and have no negative tail.
    """
    lims = [ax.get_xlim(), ax.get_ylim(), ax.get_zlim()]
    if reach is None:
        reaches = [0.92 * max(abs(v) for v in pair) for pair in lims]
    elif np.isscalar(reach):
        reaches = [float(reach)] * 3
    else:
        reaches = [float(v) for v in reach]
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    factor = -1.0 if signed else 0.0
    specs = [((reaches[0], 0, 0), (factor * reaches[0], 0, 0), names[0]),
             ((0, reaches[1], 0), (0, factor * reaches[1], 0), names[1]),
             ((0, 0, reaches[2]), (0, 0, factor * reaches[2]), names[2])]
    for tip, tail, name in specs:
        t2 = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot([tail[0], tip[0]], [tail[1], tip[1]], [tail[2], tip[2]],
                color=INK, lw=0.9, zorder=zorder)
        vx, vy = t2[0] - origin2[0], t2[1] - origin2[1]
        n = max(np.hypot(vx, vy), 1e-9)
        ax.annotate("", xy=t2, xytext=(-13.0 * vx / n, -13.0 * vy / n),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=zorder + 1)
        ax.annotate("$%s$" % name, xy=t2,
                    xytext=(labelpad * vx / n, labelpad * vy / n),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=INK, zorder=zorder + 1)

def label_3d(ax, x, y, z, text, fontsize=9.5, color=INK, dx=0, dy=0, zorder=20):
    """Place a small label at a projected 3D point using pixel offsets."""
    p = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    return ax.annotate(text, xy=p, xytext=(dx, dy), textcoords="offset points",
                       fontsize=fontsize, color=color, zorder=zorder,
                       ha="left", va="center")


def point(ax, x, y, z, text=None, dx=4, dy=4, size=3.0):
    """Mark a 3D point and optionally place its coordinates beside it."""
    ax.scatter([x], [y], [z], color=INK, s=size, depthshade=False, zorder=15)
    if text:
        label_3d(ax, x, y, z, text, dx=dx, dy=dy)


def region_2d(ax, xs, lower, upper, fill=REGION_FILL, edge=REGION_EDGE,
              linewidth=1.25):
    """Fill the region between two curves in a 2D panel."""
    ax.fill_between(xs, lower, upper, facecolor=fill, edgecolor=edge,
                    linewidth=linewidth, zorder=2)


def axes_2d(ax, xlim, ylim, xlabel="x", ylabel="y", xticks=(), yticks=(),
            label_font=11):
    """Draw clean cross axes with arrow tips and sparse tick labels."""
    x0, x1 = xlim
    y0, y1 = ylim
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal", adjustable="box")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    dx = 0.045 * (x1 - x0)
    dy = 0.045 * (y1 - y0)
    ax.annotate("", xy=(x1, 0), xytext=(x0, 0),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.95,
                                mutation_scale=9, shrinkA=0, shrinkB=0),
                zorder=8)
    ax.annotate("", xy=(0, y1), xytext=(0, y0),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.95,
                                mutation_scale=9, shrinkA=0, shrinkB=0),
                zorder=8)
    ax.text(x1, -dy, "$%s$" % xlabel, ha="right", va="top", fontsize=label_font)
    ax.text(-dx, y1, "$%s$" % ylabel, ha="right", va="top", fontsize=label_font)
    for value in xticks:
        ax.plot([value, value], [-dy * 0.55, dy * 0.55], color=INK, lw=0.8, zorder=7)
        ax.text(value, -dy, "%g" % value, ha="center", va="top", fontsize=9)
    for value in yticks:
        ax.plot([-dx * 0.55, dx * 0.55], [value, value], color=INK, lw=0.8, zorder=7)
        ax.text(-dx, value, "%g" % value, ha="right", va="center", fontsize=9)
    if x0 < 0 < x1 and y0 < 0 < y1:
        ax.text(-dx * 0.45, -dy * 0.45, "0", ha="right", va="top", fontsize=8)
    return ax


def region_label(ax, x, y, text, color=CURVE_ORANGE, fontsize=10, ha="left"):
    """Label a boundary curve in orange italic math text."""
    ax.text(x, y, text, color=color, fontsize=fontsize, ha=ha, va="center",
            style="italic")


def save(fig, path, pad=12):
    """Save a figure, trim its white border, then add a uniform white pad."""
    fig.savefig(path, dpi=220, bbox_inches="tight", pad_inches=0.0,
                facecolor="white", edgecolor="none")
    plt.close(fig)
    image = Image.open(path).convert("RGB")
    pixels = np.asarray(image)
    mask = np.any(pixels < 248, axis=2)
    if mask.any():
        rows, columns = np.where(mask)
        box = (int(columns.min()), int(rows.min()),
               int(columns.max()) + 1, int(rows.max()) + 1)
        cropped = image.crop(box)
        canvas = Image.new("RGB", (cropped.width + 2 * pad, cropped.height + 2 * pad), "white")
        canvas.paste(cropped, (pad, pad))
        canvas.save(path)


def figure_cas(figsize=(3.0, 3.2), rect=(0.02, 0.02, 0.96, 0.96)):
    """Create a small boxed 3D axes for a graphing-device or CAS figure."""
    fig = plt.figure(figsize=figsize)
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_on()
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1.0, 1.0, 1.0, 1.0))
        axis.pane.set_edgecolor("#a8a8a8")
        axis.pane.fill = False
        axis._axinfo["grid"]["color"] = (1.0, 1.0, 1.0, 0.0)
        axis._axinfo["grid"]["linewidth"] = 0.0
        axis._axinfo["axisline"]["color"] = (0.35, 0.35, 0.35, 1.0)
    ax.tick_params(labelsize=7, pad=-2, colors="#333333")
    ax.set_xlabel("$x$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_ylabel("$y$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_zlabel("$z$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_box_aspect((1.0, 1.0, 1.0))
    return fig, ax


def cas_surface(ax, X, Y, Z, stride=2, linewidth=0.26, edge="#353535",
                stops=("#3b4cc0", "#7b3fbf", "#c43b8c", "#e86a33", "#e0aa3e", "#3f9a8a")):
    """Draw a smooth opaque surface in the multi-hue style of a CAS rendering."""
    X, Y, Z = (np.asarray(a, float) for a in (X, Y, Z))
    axis = np.array([-0.55, -0.62, 0.56])
    axis = axis / np.linalg.norm(axis)
    along = X * axis[0] + Y * axis[1] + Z * axis[2]
    span = np.nanmax(along) - np.nanmin(along)
    t = (along - np.nanmin(along)) / (span if span > 1e-9 else 1.0)
    positions = np.linspace(0.0, 1.0, len(stops))
    rgb_stops = np.array([mcolors.to_rgb(s) for s in stops])
    colors = np.stack([np.interp(t, positions, rgb_stops[:, k]) for k in range(3)], axis=-1)
    ax.plot_surface(X, Y, Z, rstride=stride, cstride=stride, facecolors=colors,
                    edgecolor=edge, linewidth=linewidth, antialiased=True,
                    shade=False)

