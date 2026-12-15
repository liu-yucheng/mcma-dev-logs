"""Reusable plotting helpers that reproduce the reference figure style.

The 3D helpers carry a depth cue.
Every wire or face is graded from a near ink to a far ink along the camera direction,
so a line that crosses another line never merges into one flat gray mass.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection

SURFACE_FACE = "#4d5fc0"
SURFACE_WIRE = "#1e2a72"
SURFACE_EDGE = "#2a3a9c"
SURFACE_ORANGE = "#e8963c"
SURFACE_TEAL = "#3f8f8a"
SURFACE_WINE = "#9c4a5e"
PLANE_TAN = "#b0a89a"
SCENE_CYCLE = ("#4d5fc0", "#e8963c", "#3f8f8a", "#9c4a5e")
_COLOR_KEYS = {}


def color_for(key):
    """Return one stable hue for a named object, so every panel of one figure agrees.

    The same key returns the same colour for the whole run, which is what lets a 2D projection
    and a 3D body share an identity.
    """
    if key not in _COLOR_KEYS:
        _COLOR_KEYS[key] = SCENE_CYCLE[len(_COLOR_KEYS) % len(SCENE_CYCLE)]
    return _COLOR_KEYS[key]


HUE_RAMP = ("#6f5bb5", "#a8567f", "#d0714a", "#cf9a3f", "#7fa05a", "#3f8f8a")
REGION_FILL = "#f7c9a0"
REGION_EDGE = "#e08a2e"
PLANE_FILL = "#8f8f8f"
SOLID_FILL = "#b0a89a"
TRACE_RED = "#cc2222"
TRACE_BLUE = "#1f4fd8"
TRACE_TEAL = "#1f8f6f"
WIRE_NEAR = "#3b4653"
WIRE_FAR = "#b9bcc1"
WIRE_GRAY = "#9c9c9c"
INK = "#111111"
_LAST_AXES = None


def style():
    """Set the global settings of the house style."""
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "font.family": "serif",
        "font.serif": ["XITS", "Cambria", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 10,
        "axes.linewidth": 0.9,
        "figure.dpi": 220,
    })


def empty_3d(figsize=(3.0, 2.7)):
    """Return a 3D axes with panes, ticks, and grid removed."""
    figure = plt.figure(figsize=figsize)
    axes = figure.add_subplot(111, projection="3d")
    axes.set_axis_off()
    axes.set_box_aspect((1, 1, 0.9))
    global _LAST_AXES
    _LAST_AXES = axes
    return figure, axes


def _note(axes, kind, x, y, z, color, extra=None):
    """Remember one drawn primitive so a projection panel can redraw it in the same colour."""
    items = getattr(axes, "_scene_items", None)
    if items is None:
        items = []
        axes._scene_items = items
    items.append({"kind": kind, "x": np.asarray(x, dtype=float), "y": np.asarray(y, dtype=float),
                  "z": np.asarray(z, dtype=float), "color": color, "extra": extra or {}})


def _record(axes, points):
    """Remember the extent of one plotted object, so the frame can follow the data exactly."""
    array = np.asarray(points, dtype=float).reshape(3, -1)
    low = np.nanmin(array, axis=1)
    high = np.nanmax(array, axis=1)
    extent = getattr(axes, "_data_extent", None)
    if extent is None:
        axes._data_extent = [float(low[0]), float(high[0]), float(low[1]), float(high[1]),
                             float(low[2]), float(high[2])]
        return
    axes._data_extent = [min(extent[0], float(low[0])), max(extent[1], float(high[0])),
                         min(extent[2], float(low[1])), max(extent[3], float(high[1])),
                         min(extent[4], float(low[2])), max(extent[5], float(high[2]))]


def depth_of(axes, points):
    """Return the camera depth of every point, scaled to 0 at the near side and 1 at the far side."""
    array = np.asarray(points, dtype=float)
    flat = array.reshape(3, -1)
    projected = proj3d.proj_transform(flat[0], flat[1], flat[2], axes.get_proj())[2]
    depth = np.asarray(projected, dtype=float)
    lowest, highest = float(depth.min()), float(depth.max())
    if highest - lowest < 1e-12:
        return np.zeros(array.shape[1:], dtype=float)
    return ((depth - lowest) / (highest - lowest)).reshape(array.shape[1:])


def depth_palette(near=0.08, far=0.80, dark="#5b6673", light="#c6cad0"):
    """Return a color for each of the eight depth bands."""
    start = np.array(matplotlib.colors.to_rgb(dark))
    end = np.array(matplotlib.colors.to_rgb(light))
    fractions = np.linspace(near, far, 8) ** 1.6
    return [tuple(start + (end - start) * fraction) for fraction in fractions]


def _camera_direction(elevation, azimuth):
    """Return the unit vector that points from the scene toward the camera."""
    rise = np.radians(elevation)
    turn = np.radians(azimuth)
    return np.array([np.cos(rise) * np.cos(turn), np.cos(rise) * np.sin(turn), np.sin(rise)])


def camera_score(axes, points, elevation, azimuth):
    """Score one camera by how deeply it separates a long extent from a short one in the image plane."""
    extents = np.asarray(points, dtype=float).reshape(3, -1)
    direction = _camera_direction(elevation, azimuth)
    across = np.cross(direction, [0.0, 0.0, 1.0])
    if np.linalg.norm(across) < 1e-9:
        across = np.array([1.0, 0.0, 0.0])
    across = across / np.linalg.norm(across)
    vertical = np.cross(across, direction)
    vertical = vertical / np.linalg.norm(vertical)
    horizontal_span = np.ptp(extents.T @ across)
    vertical_span = np.ptp(extents.T @ vertical)
    long_extent = max(horizontal_span, vertical_span)
    short_extent = max(min(horizontal_span, vertical_span), 1e-6)
    symmetry = abs(abs(azimuth - (-90.0)) / 90.0 - 1.0)
    return (long_extent / short_extent) ** 0.7 * (0.4 + 0.6 * symmetry)


def choose_camera(axes, points, elevations=(14, 20, 26, 32), azimuths=None):
    """Return the elevation and azimuth that avoid the looking-down-an-axis illusion."""
    if azimuths is None:
        azimuths = (-72, -64, -56, -48, -40, -32)
    best = (-1.0, 20.0, -56.0)
    for elevation in elevations:
        for azimuth in azimuths:
            score = camera_score(axes, points, elevation, azimuth)
            if score > best[0]:
                best = (score, float(elevation), float(azimuth))
    return best[1], best[2]


def view(axes, elevation=20.0, azimuth=-60.0):
    """Set the camera and keep it away from the two poses that create perspective illusions.

    A camera that looks straight down a coordinate axis flattens that axis into a point.
    A camera that looks straight down at the floor loses the height cue.
    This helper keeps the elevation inside a readable band and turns the azimuth away from a
    multiple of ninety degrees.
    """
    elevation = float(min(max(elevation, 14.0), 34.0))
    azimuth = float(azimuth) % 360.0
    for flat in (0.0, 90.0, 180.0, 270.0):
        distance = min(abs(azimuth - flat), 360.0 - abs(azimuth - flat))
        if distance < 9.0:
            azimuth = (azimuth + 12.0) % 360.0
    axes.view_init(elev=elevation, azim=azimuth)


def _segments(points, stride):
    """Return the line segments of a parameter grid, thinned by a stride."""
    array = np.asarray(points, dtype=float)
    rows, columns = array.shape[1], array.shape[2]
    for row in range(0, rows, stride):
        yield array[:, row, :]
    for column in range(0, columns, stride):
        yield array[:, :, column]


def wireframe(axes, x, y, z, stride=6, color=None, width=0.40, bands=8):
    """Draw a depth graded wireframe that stays thin but reads clearly.

    The lines are split into `bands` depth layers.
    A near layer is drawn in a dark ink at full width, a far layer in a light ink at a thinner width,
    so the near and the far parts of the surface never look like one flat net.
    """
    points = np.array([x, y, z], dtype=float)
    _record(axes, points)
    depth = depth_of(axes, points)
    palette = depth_palette() if color is None else [color] * 8
    edges = np.linspace(0.0, 1.0, bands + 1)
    for index in range(bands):
        low, high = edges[index], edges[index + 1]
        segments = []
        for line in _segments(points, stride):
            line_depth = depth_of(axes, line)
            for step in range(line.shape[1] - 1):
                middle = 0.5 * (line_depth[step] + line_depth[step + 1])
                if low <= middle < high or (index == bands - 1 and middle >= low):
                    segments.append([line[:, step][:3], line[:, step + 1][:3]])
        if not segments:
            continue
        shade = palette[min(7, int(round(low * 7)))]
        collection = Line3DCollection(segments, colors=[shade], linewidths=width * (1.10 - 0.40 * low),
                                     zorder=3 + (bands - index) * 0.1)
        axes.add_collection3d(collection)


def _ramp(along, stops):
    """Return one colour per cell from a piecewise linear ramp along a normalized coordinate."""
    positions = np.linspace(0.0, 1.0, len(stops))
    stops = [matplotlib.colors.to_rgb(stop) for stop in stops]
    channels = [np.interp(along, positions, [stop[index] for stop in stops]) for index in range(3)]
    return np.dstack(channels)


def _shade(x, y, z, face, flat_normal=False, contrast=1.0, hues=None,
           key=(-0.45, -0.62, 0.65), fill=(0.60, -0.30, 0.35),
           camera=(-0.55, -0.62, 0.56), near=1.12, far=0.70):
    """Return one RGBA per patch cell: normal shading times a depth ramp along the view axis.

    The normal terms separate the walls of one surface, and they also curve a smooth body.
    The depth ramp reads the position of the cell along the camera axis, so the near end of a
    flat sheet is dark and the far end is pale. A surface that carries no curvature therefore
    still shows a gradient, which is what a plane, a floor, or a wall needs.
    """
    base = np.array(matplotlib.colors.to_rgb(face), dtype=float)
    xs = np.asarray(x, dtype=float)
    ys = np.asarray(y, dtype=float)
    zs = np.asarray(z, dtype=float)

    if flat_normal:
        shading = np.full(xs.shape, 0.70)
    else:
        dx = np.gradient(xs, axis=1); dy = np.gradient(ys, axis=1); dz = np.gradient(zs, axis=1)
        ex = np.gradient(xs, axis=0); ey = np.gradient(ys, axis=0); ez = np.gradient(zs, axis=0)
        nx = dy * ez - dz * ey
        ny = dz * ex - dx * ez
        nz = dx * ey - dy * ex
        length = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
        length = np.where(length < 1e-12, 1.0, length)
        nx, ny, nz = nx / length, ny / length, nz / length
        key = np.array(key, dtype=float); key = key / np.linalg.norm(key)
        fill = np.array(fill, dtype=float); fill = fill / np.linalg.norm(fill)
        lambert_key = np.abs(nx * key[0] + ny * key[1] + nz * key[2])
        lambert_fill = np.abs(nx * fill[0] + ny * fill[1] + nz * fill[2])
        shading = 0.30 + 0.70 * (0.72 * lambert_key + 0.28 * lambert_fill)

    axis = np.array(camera, dtype=float); axis = axis / np.linalg.norm(axis)
    along = xs * axis[0] + ys * axis[1] + zs * axis[2]
    span = np.nanmax(along) - np.nanmin(along)
    along = (along - np.nanmin(along)) / (span if span > 1e-9 else 1.0)
    depth = near - (near - far) * along

    height_span = np.nanmax(zs) - np.nanmin(zs)
    height = (zs - np.nanmin(zs)) / (height_span if height_span > 1e-9 else 1.0)
    brightness = shading * depth * (0.82 + 0.36 * height)
    brightness = 0.98 + (brightness - 0.98) * contrast
    brightness = np.clip(brightness, 0.42, 1.30)
    if hues is not None:
        base_map = _ramp(along, hues)
    else:
        base_map = np.broadcast_to(base[None, None, :], along.shape + (3,))
    colors = np.clip(base_map * brightness[..., None], 0.0, 1.0)
    alpha = np.ones(colors.shape[:2])
    return np.dstack([colors, alpha])


def surface(axes, x, y, z, alpha=0.72, stride=6, wire=None, face=None, gradient=True, hues=None,
            key=None):
    """Draw a translucent surface with one mesh, in the reference ink.

    The face keeps a single translucent color, and the mesh lines are drawn once by the surface call.
    A second wireframe pass would double the mesh and turn the panel into a brick pattern.
    """
    _record(axes, np.array([x, y, z], dtype=float))
    if face is None and key is not None:
        face = color_for(key)
    elif face is None:
        index = getattr(axes, "_surface_count", 0)
        face = SCENE_CYCLE[index % len(SCENE_CYCLE)]
        axes._surface_count = index + 1
    _note(axes, "surface", x, y, z, face if hues is None else HUE_RAMP[2], {"hues": hues is not None})
    if gradient:
        alpha = float(min(max(alpha, 0.45), 0.92))
        colors = _shade(x, y, z, face, contrast=min(1.9, 0.60 / alpha), hues=hues)
        if wire is None:
            wire = "#f2f0e8" if hues is not None else SURFACE_WIRE
        axes.plot_surface(x, y, z, rstride=stride, cstride=stride, facecolors=colors,
                          alpha=alpha, linewidth=0.30 if hues is not None else 0.40,
                          edgecolor=wire, antialiased=True, shade=False, zorder=3)
    else:
        axes.plot_surface(x, y, z, rstride=stride, cstride=stride, color=face,
                          alpha=alpha, linewidth=0.40, edgecolor=wire or SURFACE_WIRE,
                          antialiased=True, shade=False, zorder=3)


def silhouette(axes, points, color=None, width=0.75):
    """Draw one closed rim curve in a darker ink, so the outline of a wire ghost stays readable."""
    _record(axes, np.array(points, dtype=float))
    axes.plot(points[0], points[1], points[2], color=color or "#4a5563", lw=width, zorder=7)


def curve(axes, points, color=TRACE_RED, width=1.25, zorder=8):
    """Draw a highlighted curve through three coordinate arrays."""
    _record(axes, np.array(points, dtype=float))
    _note(axes, "curve", points[0], points[1], points[2], color)
    axes.plot(points[0], points[1], points[2], color=color, lw=width, zorder=zorder)


def plane(axes, corners, alpha=0.55, color=PLANE_FILL, edge="#6f6f6f", steps=10):
    """Draw a translucent flat polygon, graded from its near edge to its far edge.

    The quad is subdivided so that the same depth ramp that shades a curved surface also shades a
    cut face. A single flat fill would make every wall and every floor read as one dead tone.
    """
    corners = np.array(corners, dtype=float)
    corners = np.asarray(corners, dtype=float)
    if corners.shape[0] == 3:                      # a triangle is a legal plane patch
        corners = np.vstack([corners, corners[0] + (corners[1] - corners[0]) + (corners[2] - corners[0])])
    first, second = corners[1] - corners[0], corners[3] - corners[0]
    u = np.linspace(0.0, 1.0, steps)
    uu, vv = np.meshgrid(u, u)
    xs = corners[0][0] + uu * first[0] + vv * second[0]
    ys = corners[0][1] + uu * first[1] + vv * second[1]
    zs = corners[0][2] + uu * first[2] + vv * second[2]
    _record(axes, corners.T)
    _note(axes, "plane", corners[:, 0], corners[:, 1], corners[:, 2], color)
    colors = _shade(xs, ys, zs, color, flat_normal=True, near=1.10, far=0.66)
    axes.plot_surface(xs, ys, zs, facecolors=colors, alpha=alpha, linewidth=0.0,
                      antialiased=True, shade=False, zorder=2)
    edges = np.vstack([corners, corners[:1]])
    axes.plot(edges[:, 0], edges[:, 1], edges[:, 2], color=edge, lw=0.6, zorder=4)


def note(axes, position, text, color=INK, size=9.5, ha="left", va="center"):
    """Place a text annotation in the 3D scene."""
    axes.text(position[0], position[1], position[2], text, color=color, fontsize=size,
              ha=ha, va=va, zorder=11)


def point(axes, position, label=None, size=2.2, offset=(0.06, 0.06, 0.06)):
    """Mark one point and optionally label its coordinates."""
    axes.scatter([position[0]], [position[1]], [position[2]], color=INK, s=size, zorder=12)
    if label:
        note(axes, (position[0] + offset[0], position[1] + offset[1], position[2] + offset[2]),
             label, size=9)


def _head(axes, tip, back, side, size):
    """Draw a two stroke arrow head in 3D."""
    tip = np.array(tip, dtype=float)
    back = np.array(back, dtype=float)
    side = np.array(side, dtype=float)
    for sign in (1.0, -1.0):
        corner = tip + back * size + side * size * 0.72 * sign
        axes.plot([tip[0], corner[0]], [tip[1], corner[1]], [tip[2], corner[2]],
                  color=INK, lw=0.9, zorder=9)


def axes_3d(axes, radius=None, names=("x", "y", "z"), offsets=None):
    """Draw three coordinate axes with arrow heads and deferred italic labels.

    The arms are symmetric around the origin and slightly longer than the data, so every label
    lands outside the surface. When `radius` is omitted, the arms follow the current limits.
    """
    limits = [axes.get_xlim(), axes.get_ylim(), axes.get_zlim()]
    reach = [max(abs(limits[index][0]), abs(limits[index][1])) for index in range(3)]
    if radius is None:
        radius = max(reach) * 1.02
    arms = [0.88 * reach[index] for index in range(3)]
    if offsets is None:
        offsets = {names[0]: (13, -8), names[1]: (11, -12), names[2]: (2, 15)}
    spec = (
        ((arms[0], 0, 0), (-arms[0] * 0.92, 0, 0), (-1, 0, 0), (0, 0, 1), names[0]),
        ((0, arms[1], 0), (0, -arms[1] * 0.92, 0), (0, -1, 0), (0, 0, 1), names[1]),
        ((0, 0, arms[2]), (0, 0, -arms[2] * 0.92), (0, 0, -1), (1, 0, 0), names[2]),
    )
    for tip, start, back, side, name in spec:
        axes.plot([start[0], tip[0]], [start[1], tip[1]], [start[2], tip[2]],
                  color=INK, lw=0.9, zorder=10)
        _head(axes, tip, back, side, radius * 0.10)
        axes._pending_labels = getattr(axes, "_pending_labels", [])
        axes._pending_labels.append((tip, name, None))


def fit(axes, x, y, z, margin=0.12):
    """Set the three limits from the data, so the object fills the box instead of floating in it."""
    for limits, values in ((axes.set_xlim, x), (axes.set_ylim, y), (axes.set_zlim, z)):
        array = np.asarray(values, dtype=float)
        low, high = float(np.nanmin(array)), float(np.nanmax(array))
        span = max(high - low, 1e-6)
        limits(low - margin * span, high + margin * span)


def finish(axes, margin=0.04):
    """Set the three limits from the recorded data and give the box equal axis lengths.

    Equal box lengths map one unit of x, one unit of y, and one unit of z to the same drawn length.
    A shallow surface then keeps its real proportions in the drawing instead of being flattened
    against a wide frame, which is the pancake failure.
    """
    extent = getattr(axes, "_data_extent", None)
    if extent:
        spans = [extent[1] - extent[0], extent[3] - extent[2], extent[5] - extent[4]]
        for index, (low, high) in enumerate(((extent[0], extent[1]), (extent[2], extent[3]),
                                             (extent[4], extent[5]))):
            pad = max(spans[index], 1e-6) * margin
            limits = (low - pad, high + pad)
            if index == 0:
                axes.set_xlim(limits)
            elif index == 1:
                axes.set_ylim(limits)
            else:
                axes.set_zlim(limits)
    axes.set_box_aspect((1.0, 1.0, 1.0))


def proportional_aspect(axes):
    """Make the box aspect follow the data ranges, so a long axis reads as long.

    A default 3D axes squeezes every range into one cube, and a flat ellipsoid then looks
    like a sphere. This function keeps the drawn proportions equal to the data proportions.
    """
    spans = np.array([axes.get_xlim(), axes.get_ylim(), axes.get_zlim()], dtype=float)
    lengths = np.abs(spans[:, 1] - spans[:, 0])
    lengths = np.where(lengths < 1e-9, 1.0, lengths)
    lengths = lengths / lengths.max()
    axes.set_box_aspect(tuple(np.clip(lengths, 0.55, 1.0)))


def add_projection(figure, rect, scene, plane="xy", title_labels=None, fill_alpha=0.22,
                   caption=None):
    """Draw an orthogonal projection of the captured scene into a 2D panel.

    Every primitive keeps the colour it had in the 3D panel, so one surface has one identity across
    the figure. The projection is a real projection of the same arrays, not a second drawing.
    """
    axes = figure.add_axes(rect)
    axes.set_facecolor("white")
    for spine in ("top", "right"):
        axes.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        axes.spines[spine].set_color("#c9c9c9")
        axes.spines[spine].set_linewidth(0.7)

    drop = {"xy": 2, "xz": 1, "yz": 0}[plane]
    if caption is None:
        caption = "projection onto the %s-plane" % plane
    first, second = [index for index in range(3) if index != drop]
    longest = 0.0

    for item in getattr(scene, "_scene_items", []):
        arrays = (item["x"], item["y"], item["z"])
        if item["kind"] == "surface":
            horizontal = arrays[first]
            vertical = arrays[second]
            color = item["color"]
            rows, columns = horizontal.shape
            step_row = max(1, rows // 10)
            step_column = max(1, columns // 14)
            for index in range(0, rows, step_row):
                axes.plot(horizontal[index], vertical[index], color=color, lw=0.45, alpha=0.75, zorder=2)
            for index in range(0, columns, step_column):
                axes.plot(horizontal[:, index], vertical[:, index], color=color, lw=0.45, alpha=0.55, zorder=2)
            longest = max(longest, np.nanmax(np.abs(horizontal)), np.nanmax(np.abs(vertical)))
        elif item["kind"] == "plane":
            horizontal = arrays[first]
            vertical = arrays[second]
            axes.fill(horizontal, vertical, color=item["color"], alpha=fill_alpha, zorder=1)
            axes.plot(np.append(horizontal, horizontal[0]), np.append(vertical, vertical[0]),
                      color="#6f6f6f", lw=0.6, zorder=3)
        else:
            axes.plot(arrays[first], arrays[second], color=item["color"], lw=1.1, zorder=5)
            longest = max(longest, np.nanmax(np.abs(arrays[first])), np.nanmax(np.abs(arrays[second])))

    reach = longest if longest > 0 else 1.0
    axes.set_xlim(-1.15 * reach, 1.15 * reach)
    axes.set_ylim(-1.15 * reach, 1.15 * reach)
    axes.set_aspect("equal")
    axes.axhline(0.0, color=INK, lw=0.7, zorder=6)
    axes.axvline(0.0, color=INK, lw=0.7, zorder=6)
    axes.tick_params(labelsize=7, length=2.2, width=0.55, colors=INK, pad=1.5)
    names = title_labels or ("x", "y", "z")
    axes.set_xlabel("$%s$" % names[first], fontsize=10, color=INK, labelpad=1)
    axes.set_ylabel("$%s$" % names[second], fontsize=10, color=INK, labelpad=1)
    axes.yaxis.tick_right()
    axes.yaxis.set_label_position("right")
    if caption:
        axes.set_title(caption, fontsize=9, color="#555555", pad=6, style="italic")
    return axes


def flush_labels(axes):
    """Place the axis labels after the limits and the camera are final.

    Each label sits just beyond its arrow tip, pushed along the projected axis direction,
    so a label can never land inside the silhouette of the surface.
    """
    pending = getattr(axes, "_pending_labels", [])
    if not pending:
        return
    origin = proj3d.proj_transform(0.0, 0.0, 0.0, axes.get_proj())
    for tip, name, _ in pending:
        tip_x, tip_y, _ = proj3d.proj_transform(tip[0], tip[1], tip[2], axes.get_proj())
        direction = np.array([tip_x - origin[0], tip_y - origin[1]], dtype=float)
        length = float(np.hypot(*direction))
        direction = direction / length if length > 1e-9 else np.array([1.0, 0.0])
        axes.annotate("$%s$" % name, xy=(tip_x, tip_y),
                      xytext=(direction[0] * 17.0, direction[1] * 17.0),
                      textcoords="offset points", fontsize=11, color=INK,
                      ha="center", va="center", zorder=14)


REGION_FILL = "#c9d2ef"
REGION_EDGE = "#4d5fc0"


def region_2d(axes, xs, lower, upper, fill=None, edge=None, key="body", alpha=0.30):
    """Fill the region between two curves in a 2D panel.

    The fill takes the hue of the body it projects, so one surface keeps one colour across the
    3D panel and the projection beside it.
    """
    base = color_for(key)
    if fill is None:
        red, green, blue = matplotlib.colors.to_rgb(base)
        fill = (1.0 - (1.0 - red) * 0.78, 1.0 - (1.0 - green) * 0.78, 1.0 - (1.0 - blue) * 0.78)
    if edge is None:
        edge = base
    axes.fill_between(xs, lower, upper, color=fill, alpha=alpha, edgecolor=edge,
                      linewidth=1.0, zorder=2)


def axes_2d(axes, x_range, y_range, x_label="x", y_label="y", ticks=None):
    """Draw a 2D panel with crossing axes, arrow heads, and tick marks."""
    x0, x1 = x_range
    y0, y1 = y_range
    axes.set_xlim(x0, x1)
    axes.set_ylim(y0, y1)
    axes.set_aspect("equal")
    for spine in ("left", "bottom", "right", "top"):
        axes.spines[spine].set_visible(False)
    axes.set_xticks([])
    axes.set_yticks([])
    axes.annotate("", xy=(x1, 0), xytext=(x0, 0),
                  arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, mutation_scale=9), zorder=5)
    axes.annotate("", xy=(0, y1), xytext=(0, y0),
                  arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, mutation_scale=9), zorder=5)
    axes.text(x1, -0.09 * (y1 - y0), "$%s$" % x_label, ha="right", va="top", fontsize=10)
    axes.text(-0.06 * (x1 - x0), y1, "$%s$" % y_label, ha="right", va="top", fontsize=10)
    if ticks:
        for value in ticks.get("x", ()):
            axes.plot([value, value], [-0.03 * (y1 - y0), 0.03 * (y1 - y0)], color=INK, lw=0.9)
            axes.text(value, -0.10 * (y1 - y0), "%g" % value, ha="center", va="top", fontsize=9)
        for value in ticks.get("y", ()):
            axes.plot([-0.03 * (x1 - x0), 0.03 * (x1 - x0)], [value, value], color=INK, lw=0.9)
            axes.text(-0.05 * (x1 - x0), value, "%g" % value, ha="right", va="center", fontsize=9)
    return axes


def check_layout(figure, tolerance=0.012, require_projection=True):
    """Warn when panels overlap or when a 3D panel has no 2D companion.

    Two panels drawn on top of each other look like one broken panel, and a lone 3D view leaves the
    reader without a place to read a bound. Both are cheap to catch here.
    """
    rects = [(panel, panel.get_position()) for panel in figure.axes if panel.get_visible()]
    for index in range(len(rects)):
        for other in range(index + 1, len(rects)):
            first, second = rects[index][1], rects[other][1]
            overlap_w = min(first.x1, second.x1) - max(first.x0, second.x0)
            overlap_h = min(first.y1, second.y1) - max(first.y0, second.y0)
            if overlap_w > tolerance and overlap_h > tolerance:
                print("LAYOUT overlap: %s and %s share %.2f x %.2f"
                      % (rects[index][0].name, rects[other][0].name, overlap_w, overlap_h))
    kinds = [panel.name for panel, _ in rects]
    if require_projection and "3d" in kinds and "rectilinear" not in kinds:
        print("LAYOUT warning: a 3D panel has no 2D projection beside it")


def save(figure, path, axes=None, require_projection=True):
    """Save a figure with a tight bounding box and no padding."""
    if axes is None and _LAST_AXES is not None and _LAST_AXES.figure is figure:
        axes = _LAST_AXES
    if axes is not None:
        finish(axes)
        flush_labels(axes)
    check_layout(figure, require_projection=require_projection)
    figure.savefig(path, dpi=220, bbox_inches="tight", pad_inches=0.08)
    plt.close(figure)
