"""Figure for part (a): the maximizing region E and its projection and z-bounds.

Two panels answer one question: what does E look like?

- Left panel: the projection D = {x^2 + 2*y^2 <= 1} of E onto the xy-plane, orange fill
  with equal aspect, vertices (1, 0) and (0, 1/sqrt(2)) marked.
- Right panel: the translucent blue-violet ellipsoid x^2 + 2*y^2 + 3*z^2 = 1 with the
  orange equatorial outline (the boundary of the projection) on the z = 0 plane, dashed
  vertical drops parallel to z from four characteristic surface points to the xy-plane,
  the decisive vertices (1, 0, 0) and (0, 0, 1/sqrt(3)) marked, and a short projection
  note. The outline and rays render below the surface so the shell mutes them, per the
  projection depth-order rule.

The script asserts that every highlighted curve satisfies the surface equation to
machine precision before saving.
"""

import sys

import numpy as np

sys.path.insert(0, "attempt")
import matplotlib.pyplot as plt  # noqa: E402

import plot_style as ps  # noqa: E402

A, B, C = 1.0, 1 / np.sqrt(2.0), 1 / np.sqrt(3.0)


def ellipsoid_grid(n_theta: int = 61, n_phi: int = 61):
    """Return the parametrized surface grid of the ellipsoid x^2 + 2*y^2 + 3*z^2 = 1."""
    theta = np.linspace(0.0, 2.0 * np.pi, n_theta)
    phi = np.linspace(0.0, np.pi, n_phi)
    theta_g, phi_g = np.meshgrid(theta, phi)
    x_grid = A * np.sin(phi_g) * np.cos(theta_g)
    y_grid = B * np.sin(phi_g) * np.sin(theta_g)
    z_grid = C * np.cos(phi_g)
    return x_grid, y_grid, z_grid


def z_top(x_val: float, y_val: float) -> float:
    """Return the upper z bound sqrt((1 - x^2 - 2*y^2)/3) at an interior point."""
    return np.sqrt((1.0 - x_val**2 - 2.0 * y_val**2) / 3.0)


def check_geometry(x_grid, y_grid, z_grid, outline, drops) -> None:
    """Assert that the surface, the outline, and every drop endpoint lie on the ellipsoid."""
    residual = np.abs(x_grid**2 + 2 * y_grid**2 + 3 * z_grid**2 - 1.0)
    assert residual.max() < 1e-9, f"surface residual {residual.max():.2e}"
    ox, oy, oz = outline
    outline_residual = np.abs(ox**2 + 2 * oy**2 + 3 * oz**2 - 1.0)
    assert outline_residual.max() < 1e-12, f"outline residual {outline_residual.max():.2e}"
    for top, foot in drops:
        top_residual = abs(1.0 - top[0] ** 2 - 2 * top[1] ** 2 - 3 * top[2] ** 2)
        assert top_residual < 1e-12, f"drop endpoint residual {top_residual:.2e}"
        assert foot[2] == 0.0 and foot[0] == top[0] and foot[1] == top[1]
    print(f"[ok] geometry residuals: surface {residual.max():.1e}, "
          f"outline {outline_residual.max():.1e}, drop endpoints < 1e-12")


def draw_projection_panel(ax2) -> None:
    """Draw the orange projection of E onto the xy-plane with equal aspect."""
    xs = np.linspace(-1.0, 1.0, 400)
    upper = np.sqrt(np.clip((1.0 - xs**2) / 2.0, 0.0, None))
    ps.region_2d(ax2, xs, -upper, upper)
    ps.axes_2d(ax2, (-1.4, 1.4), (-1.05, 1.05), xlabel="x", ylabel="y", xticks=(1,))
    ax2.plot([0.0], [B], marker="o", ms=3.5, color=ps.INK, zorder=9)
    ax2.text(0.10, B + 0.06, r"$(0,\,1/\sqrt{2})$", fontsize=9, color=ps.INK,
             ha="left", va="bottom")
    ps.region_label(ax2, 0.30, -0.90, r"$x^2 + 2y^2 = 1$", fontsize=10)


def draw_solid_panel(fig, ax3) -> None:
    """Draw the ellipsoid, the equatorial outline, the drops, and the labeled vertices."""
    x_grid, y_grid, z_grid = ellipsoid_grid()
    theta = np.linspace(0.0, 2.0 * np.pi, 240)
    outline = (A * np.cos(theta), B * np.sin(theta), np.zeros_like(theta))
    drop_specs = [(0.85, 0.0), (0.0, 0.55), (-0.7, -0.35), (0.0, -0.5)]
    tops = [(xv, yv, z_top(xv, yv)) for xv, yv in drop_specs]
    feet = [(xv, yv, 0.0) for xv, yv in drop_specs]
    check_geometry(x_grid, y_grid, z_grid, outline, list(zip(tops, feet)))

    # The camera sits at azimuth 30 deg, so the near (front) half of the z = 0 equator
    # spans theta in (-60 deg, 120 deg); that arc lies on the front-facing shell and is
    # drawn above it, while the far half (120 deg to 300 deg) is drawn below the shell
    # so it renders muted, per the projection depth-order rule.
    deg = np.rad2deg(theta)
    front = (deg <= 120.0) | (deg >= 300.0)
    back = ~front
    ax3.plot(*[a[back] for a in outline], color=ps.REGION_EDGE, lw=1.2, zorder=2.2)
    ps.projection_rays(ax3, tops, axis=2, plane_value=0.0, mark=False, zorder=2.2)
    tops_arr = np.asarray(tops)
    feet_arr = np.asarray(feet)

    ps.surface(ax3, x_grid, y_grid, z_grid, alpha=0.56, stride=3)
    ax3.plot(*[a[front] for a in outline], color=ps.REGION_EDGE, lw=1.5, zorder=12)

    # Decisive vertices; both sit on the near silhouette.
    ps.point(ax3, A, 0.0, 0.0, text=r"$(1,\,0,\,0)$", dx=2, dy=-14)
    ps.point(ax3, 0.0, 0.0, C, text=r"$(0,\,0,\,1/\sqrt{3})$", dx=10, dy=6)

    ps.fit_3d(ax3, [(x_grid, y_grid, z_grid), outline,
                    (tops_arr[:, 0], tops_arr[:, 1], tops_arr[:, 2]),
                    (feet_arr[:, 0], feet_arr[:, 1], feet_arr[:, 2])],
              margin=0.14, zoom=1.5)
    ax3.view_init(elev=22, azim=30)
    ps.axes_3d(ax3, zorder=1, signed=True)

    place_solid_labels(fig, ax3, x_grid, y_grid, z_grid)


def proj_pixels(ax3, pts):
    """Map 3D data points to display pixels through the axes projection."""
    from mpl_toolkits.mplot3d import proj3d
    pts = np.asarray(pts, float)
    x2, y2, _ = proj3d.proj_transform(pts[:, 0], pts[:, 1], pts[:, 2], ax3.get_proj())
    return ax3.transData.transform(np.column_stack([x2, y2]))


def text_extent(fig, text, fontsize):
    """Measure the rendered pixel size of a string without keeping the probe artist."""
    fig.canvas.draw()
    probe = fig.text(0.0, 0.0, text, fontsize=fontsize)
    ext = probe.get_window_extent(fig.canvas.get_renderer())
    probe.remove()
    return ext.width, ext.height


def place_solid_labels(fig, ax3, x_grid, y_grid, z_grid):
    """Place the bound formula and the projection note in measured open space."""
    surf_px = proj_pixels(ax3, np.column_stack(
        [x_grid.ravel(), y_grid.ravel(), z_grid.ravel()]))
    blob = (surf_px[:, 0].min(), surf_px[:, 0].max(),
            surf_px[:, 1].min(), surf_px[:, 1].max())
    blob_h = blob[3] - blob[2]

    vertex_px = proj_pixels(ax3, np.array([[0.0, 0.0, C]]))[0]
    origin_px = proj_pixels(ax3, np.array([[0.0, 0.0, 0.0]]))[0]
    ppu = 220.0 / 72.0  # offset points -> pixels at the figure dpi

    formula = r"$z = \pm\frac{1}{\sqrt{3}}\sqrt{1 - x^2 - 2y^2}$"
    w_f, h_f = text_extent(fig, formula, 8.5)
    # Right edge 14 px left of the top vertex, vertically centered on it: this keeps the
    # formula clear of the vertex label (which starts right of the vertex) and above the
    # blob's upper-left shoulder.
    dx_f = (-14.0 - w_f) / ppu
    # The screen rim bulges about 50 px above the top vertex toward the upper left, so
    # the formula floats 62 px above the vertex to clear the shell entirely.
    dy_f = (62.0 - h_f / 2.0) / ppu
    ps.label_3d(ax3, 0.0, 0.0, C, formula, fontsize=8.5, dx=dx_f, dy=dy_f)

    note = "project along $z$ onto the $xy$-plane"
    w_n, h_n = text_extent(fig, note, 8.5)
    # Right edge 10 px left of the blob center (clear of the lower z-axis tail), with the
    # vertical center 26 px below the blob's bottom edge.
    dx_n = (blob[0] + (blob[1] - blob[0]) / 2.0 - 10.0 - w_n - origin_px[0]) / ppu
    dy_n = (blob[2] - 26.0 - h_n / 2.0 - origin_px[1]) / ppu
    ps.label_3d(ax3, 0.0, 0.0, 0.0, note, fontsize=8.5, dx=dx_n, dy=dy_n)

    # Quality check: no two text boxes on the figure may overlap, and every text box
    # must sit inside its own axes.
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = []
    for ax in fig.axes:
        ax_box = ax.get_window_extent(renderer)
        for t in ax.texts:
            if not t.get_text().strip():
                continue  # axis arrows are blank-text annotations, not labels
            ext = t.get_window_extent(renderer)
            if ext.width > 0 and ext.height > 0:
                boxes.append((t.get_text()[:24], ext, ax_box))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            if (a.x0 < b.x1 - 1 and b.x0 < a.x1 - 1
                    and a.y0 < b.y1 - 1 and b.y0 < a.y1 - 1):
                raise AssertionError(
                    f"overlapping text: {boxes[i][0]!r} and {boxes[j][0]!r}")
    for name, ext, ax_box in boxes:
        inside = (ext.x0 >= ax_box.x0 - 2 and ext.x1 <= ax_box.x1 + 2
                  and ext.y0 >= ax_box.y0 - 2 and ext.y1 <= ax_box.y1 + 2)
        if not inside:
            raise AssertionError(f"text outside its axes: {name!r}")
    print(f"[ok] {len(boxes)} text boxes, no overlaps, all inside their axes")

    # Object-size check: the ellipsoid should occupy 55-80 percent of the height of the
    # content that the trimmed PNG will keep (union of all drawn ink plus the save pad).
    from matplotlib.transforms import Bbox
    ink = [Bbox([[blob[0], blob[2]], [blob[1], blob[3]]])]
    ink += [ext for _, ext, _ in boxes]
    for ax in fig.axes:
        for artist in list(ax.lines) + list(ax.patches):
            try:
                ext = artist.get_window_extent(renderer)
            except Exception:
                continue
            if ext.width > 0 and ext.height > 0:
                ink.append(ext)
    x0 = min(b.x0 for b in ink)
    x1 = max(b.x1 for b in ink)
    y0 = min(b.y0 for b in ink)
    y1 = max(b.y1 for b in ink)
    content_h = (y1 - y0) + 24.0
    frac = blob_h / content_h
    print(f"[info] blob height {blob_h:.0f} px, content {content_h:.0f} px, "
          f"fraction {frac:.2f}")
    assert 0.55 <= frac <= 0.80, f"object height fraction {frac:.2f} outside 0.55-0.80"


def main() -> None:
    """Build the two-panel figure and save it to attempt/part1_figure1.png."""
    ps.style()
    fig = plt.figure(figsize=(6.4, 3.3))
    ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
    ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    ax3.set_axis_off()
    ax3.computed_zorder = False
    draw_projection_panel(ax2)
    draw_solid_panel(fig, ax3)
    ps.save(fig, "attempt/part1_figure1.png")
    print("[ok] saved attempt/part1_figure1.png")


if __name__ == "__main__":
    main()
