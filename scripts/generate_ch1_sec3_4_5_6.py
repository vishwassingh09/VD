"""Generate Chapter 1 problems 1.29 - 1.53 diagrams (§1.3 - §1.6)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def proj(x, y, z):
    return (y - 0.55 * x, z - 0.35 * x)


def draw_box(ax, L=1.0, c=u.SLATE, lw=1.0):
    pts = {(x, y, z): proj(x * L, y * L, z * L) for x in (0, 1) for y in (0, 1) for z in (0, 1)}
    edges = [
        ((0,0,0),(1,0,0)), ((0,0,0),(0,1,0)), ((0,0,0),(0,0,1)),
        ((1,0,0),(1,1,0)), ((1,0,0),(1,0,1)),
        ((0,1,0),(1,1,0)), ((0,1,0),(0,1,1)),
        ((0,0,1),(1,0,1)), ((0,0,1),(0,1,1)),
        ((1,1,0),(1,1,1)), ((1,0,1),(1,1,1)), ((0,1,1),(1,1,1)),
    ]
    for p1, p2 in edges:
        ls = ":" if p1 == (0,0,0) else "-"
        ax.plot([pts[p1][0], pts[p2][0]], [pts[p1][1], pts[p2][1]], color=c, lw=lw, ls=ls, zorder=1)
    return pts


def fig_p1_29():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.1, 1.8), ylim=(-0.8, 1.65))
    pts = draw_box(ax, 1.15)
    # Path (a) red: (0,0,0) -> (1,0,0) -> (1,1,0) -> (1,1,1)
    for a, b in [((0,0,0),(1,0,0)), ((1,0,0),(1,1,0)), ((1,1,0),(1,1,1))]:
        u.arrow(ax, pts[a], pts[b], color=u.RED, lw=2.0, mutation_scale=10, zorder=4)
    # Path (b) blue: (0,0,0) -> (0,0,1) -> (0,1,1) -> (1,1,1)
    for a, b in [((0,0,0),(0,0,1)), ((0,0,1),(0,1,1)), ((0,1,1),(1,1,1))]:
        u.arrow(ax, pts[a], pts[b], color=u.BLUE, lw=2.0, mutation_scale=10, zorder=4)
    # Path (c) green direct diagonal
    u.arrow(ax, pts[(0,0,0)], pts[(1,1,1)], color=u.GREEN, lw=2.2, ls="--", mutation_scale=11, zorder=5)
    ax.plot(*pts[(0,0,0)], "o", color=u.DARK, ms=5, zorder=6)
    ax.plot(*pts[(1,1,1)], "o", color=u.DARK, ms=5, zorder=6)
    ax.text(pts[(0,0,0)][0] - 0.18, pts[(0,0,0)][1] - 0.22, r"$(0,0,0)$", fontsize=9.5, color=u.DARK, ha="right")
    ax.text(pts[(1,1,1)][0] + 0.10, pts[(1,1,1)][1] + 0.08, r"$(1,1,1)$", fontsize=9.5, color=u.DARK)
    ax.text(0.15, -0.62, r"$\mathrm{(a)}$", color=u.RED, fontsize=10)
    ax.text(-0.22, 0.95, r"$\mathrm{(b)}$", color=u.BLUE, fontsize=10)
    ax.text(0.24, 0.48, r"$\mathrm{(c)}$", color=u.GREEN, fontsize=10)
    u.save_fig(fig, "ch1-p1-29")


def fig_p1_30():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.1, 1.8), ylim=(-0.95, 1.65))
    pts = draw_box(ax, 1.15)
    bot = Polygon([pts[(0,0,0)], pts[(1,0,0)], pts[(1,1,0)], pts[(0,1,0)]],
                  fc=u.AMBER_FILL, ec=u.AMBER, lw=1.8, alpha=0.65, zorder=2)
    ax.add_patch(bot)
    c = proj(0.575, 0.575, 0.0)
    u.arrow(ax, c, (c[0], c[1] + 0.55), color=u.GREEN, lw=2.0, mutation_scale=10, zorder=5)
    u.arrow(ax, c, (c[0], c[1] - 0.55), color=u.RED, lw=2.0, mutation_scale=10, zorder=5)
    ax.text(c[0] + 0.10, c[1] + 0.48, r"$d\vec{a}_{\mathrm{up}}$", color=u.GREEN, fontsize=9.5)
    ax.text(c[0] + 0.10, c[1] - 0.52, r"$d\vec{a}_{\mathrm{out}}$", color=u.RED, fontsize=9.5)
    ax.text(1.32, 0.95, r"$\mathrm{cube}\ [0,2]^3$", color=u.DARK, fontsize=10)
    u.save_fig(fig, "ch1-p1-30")


def fig_p1_31():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.1, 1.8), ylim=(-0.85, 1.65))
    O = (0, 0)
    p1 = (-0.75, -0.52)
    p2 = (1.25, 0.0)
    p3 = (0.0, 1.25)
    ax.add_patch(Polygon([p1, p2, p3], fc=u.BLUE_FILL, ec=u.BLUE, lw=1.8, alpha=0.55, zorder=3))
    ax.plot([0, p1[0]], [0, p1[1]], ls="--", color=u.SLATE, lw=1.2)
    ax.plot([0, p2[0]], [0, p2[1]], ls="--", color=u.SLATE, lw=1.2)
    ax.plot([0, p3[0]], [0, p3[1]], ls="--", color=u.SLATE, lw=1.2)
    ax.text(p1[0] - 0.10, p1[1] - 0.18, r"$(1,0,0)$", fontsize=9.5, color=u.DARK, ha="center")
    ax.text(p2[0] + 0.10, p2[1] - 0.18, r"$(0,1,0)$", fontsize=9.5, color=u.DARK)
    ax.text(p3[0] + 0.10, p3[1] + 0.08, r"$(0,0,1)$", fontsize=9.5, color=u.DARK)
    ax.text(0.68, 0.72, r"$x+y+z=1$", fontsize=9.8, color=u.BLUE)
    u.save_fig(fig, "ch1-p1-31")


def fig_p1_32():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.1, 1.8), ylim=(-0.8, 1.65))
    pts = draw_box(ax, 1.15)
    for a, b in [((0,0,0),(1,0,0)), ((1,0,0),(1,1,0)), ((1,1,0),(1,1,1))]:
        u.arrow(ax, pts[a], pts[b], color=u.RED, lw=1.8, mutation_scale=10, zorder=3)
    for a, b in [((0,0,0),(0,0,1)), ((0,0,1),(0,1,1)), ((0,1,1),(1,1,1))]:
        u.arrow(ax, pts[a], pts[b], color=u.BLUE, lw=1.8, mutation_scale=10, zorder=3)
    ts = np.linspace(0, 1, 60)
    cx = [proj(1.15 * t, 1.15 * t, 1.15 * t**2)[0] for t in ts]
    cy = [proj(1.15 * t, 1.15 * t, 1.15 * t**2)[1] for t in ts]
    ax.plot(cx, cy, color=u.GREEN, lw=2.3, zorder=5)
    u.arrow(ax, (cx[40], cy[40]), (cx[48], cy[48]), color=u.GREEN, lw=2.3, mutation_scale=11, zorder=6)
    ax.text(pts[(0,0,0)][0] - 0.12, pts[(0,0,0)][1] - 0.20, r"$\mathbf{a}$", fontsize=11, color=u.DARK)
    ax.text(pts[(1,1,1)][0] + 0.16, pts[(1,1,1)][1] + 0.08, r"$\mathbf{b}$", fontsize=11, color=u.DARK)
    ax.text(0.55, 0.25, r"$\mathrm{(c)}\ z=x^2$", color=u.GREEN, fontsize=9.8)
    u.save_fig(fig, "ch1-p1-32")


def fig_p1_33():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.1, 1.8), ylim=(-0.85, 1.65))
    pts = draw_box(ax, 1.15)
    # Outward normals on visible top, right, front faces
    c_top = proj(0.575, 0.575, 1.15)
    c_right = proj(0.575, 1.15, 0.575)
    c_front = proj(1.15, 0.575, 0.575)
    u.arrow(ax, c_top, (c_top[0], c_top[1] + 0.48), color=u.RED, lw=2.0, mutation_scale=10, zorder=5)
    u.arrow(ax, c_right, (c_right[0] + 0.48, c_right[1]), color=u.BLUE, lw=2.0, mutation_scale=10, zorder=5)
    u.arrow(ax, c_front, (c_front[0] - 0.35, c_front[1] - 0.28), color=u.GREEN, lw=2.0, mutation_scale=10, zorder=5)
    ax.text(c_top[0] + 0.12, c_top[1] + 0.38, r"$\hat{z}$", color=u.RED, fontsize=10.5)
    ax.text(c_right[0] + 0.50, c_right[1] + 0.06, r"$\hat{y}$", color=u.BLUE, fontsize=10.5)
    ax.text(c_front[0] - 0.46, c_front[1] - 0.34, r"$\hat{x}$", color=u.GREEN, fontsize=10.5)
    ax.text(1.25, 1.25, r"$[0,2]^3$", color=u.DARK, fontsize=10.5)
    u.save_fig(fig, "ch1-p1-33")


def fig_p1_34():
    fig, ax = u.setup_ax(figsize=(5.2, 3.0), xlim=(-0.6, 2.2), ylim=(-0.55, 1.85))
    u.arrow(ax, (-0.3, 0), (1.95, 0), color=u.SLATE, lw=1.1, mutation_scale=10)
    u.arrow(ax, (0, -0.3), (0, 1.65), color=u.SLATE, lw=1.1, mutation_scale=10)
    ax.text(2.00, 0, r"$y$", color=u.SLATE, fontsize=11, va="center")
    ax.text(-0.18, 1.62, r"$z$", color=u.SLATE, fontsize=11)
    tri = Polygon([(0, 0), (1.35, 0), (0, 1.35)], fc=u.BLUE_FILL, ec=u.RED_DARK, lw=2.2, alpha=0.55, zorder=3)
    ax.add_patch(tri)
    u.arrow(ax, (0.4, 0), (0.95, 0), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax, (0.85, 0.50), (0.45, 0.90), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax, (0, 0.90), (0, 0.40), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax.text(1.35, -0.22, r"$(0,2,0)$", color=u.DARK, fontsize=9.8, ha="center")
    ax.text(-0.14, 1.35, r"$(0,0,2)$", color=u.DARK, fontsize=9.8, ha="right")
    ax.text(0.45, 0.42, r"$d\vec{a}=dy\,dz\,\hat{x}$", color=u.BLUE, fontsize=9.5, ha="center")
    u.save_fig(fig, "ch1-p1-34")


def fig_p1_35():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.1, 1.8), ylim=(-0.85, 1.65))
    pts = draw_box(ax, 1.15)
    # Open back face x=0 highlighted perimeter
    back = [pts[(0,0,0)], pts[(0,1,0)], pts[(0,1,1)], pts[(0,0,1)]]
    ax.plot([p[0] for p in back + [back[0]]], [p[1] for p in back + [back[0]]], color=u.RED, lw=2.4, zorder=4)
    u.arrow(ax, pts[(0,0,0)], pts[(0,1,0)], color=u.RED, lw=2.4, mutation_scale=11, zorder=5)
    u.arrow(ax, pts[(0,1,0)], pts[(0,1,1)], color=u.RED, lw=2.4, mutation_scale=11, zorder=5)
    ax.text(0.95, 1.32, r"$5\ \mathrm{faces\ share}\ \mathcal{P}$", color=u.BLUE, fontsize=9.8)
    ax.text(-0.95, 0.85, r"$x=0\ \mathrm{open}$", color=u.RED, fontsize=9.8)
    u.save_fig(fig, "ch1-p1-35")


def fig_p1_36():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Vector\ Integration\ by\ Parts\ Identities}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-3.0, 0.10), 6.0, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4))
    ax.text(0, 0.46, r"$\mathrm{(a)}\ \int_{\mathcal{S}} f(\nabla\times\mathbf{A})\cdot d\mathbf{a} = \int_{\mathcal{S}}[\mathbf{A}\times(\nabla f)]\cdot d\mathbf{a} + \oint_{\mathcal{P}} f\mathbf{A}\cdot d\mathbf{l}$",
            ha="center", va="center", fontsize=9.2, color=u.DARK)
    ax.add_patch(FancyBboxPatch((-3.0, -0.88), 6.0, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.GREEN_FILL, ec=u.GREEN, lw=1.4))
    ax.text(0, -0.52, r"$\mathrm{(b)}\ \int_{\mathcal{V}}\mathbf{B}\cdot(\nabla\times\mathbf{A})\,d\tau = \int_{\mathcal{V}}\mathbf{A}\cdot(\nabla\times\mathbf{B})\,d\tau + \oint_{\mathcal{S}}(\mathbf{A}\times\mathbf{B})\cdot d\mathbf{a}$",
            ha="center", va="center", fontsize=9.2, color=u.DARK)
    u.save_fig(fig, "ch1-p1-36")


def fig_p1_37():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: vertical plane (s = sqrt(x^2+y^2), z) -> r, theta
    ax1.set_xlim(-0.4, 2.0)
    ax1.set_ylim(-0.4, 1.75)
    ax1.text(0.8, 1.58, r"$\theta=\cos^{-1}(z/r)$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    u.arrow(ax1, (0, 0), (1.7, 0), color=u.SLATE, lw=1.1, mutation_scale=9)
    u.arrow(ax1, (0, 0), (0, 1.45), color=u.SLATE, lw=1.1, mutation_scale=9)
    ax1.text(1.75, 0, r"$s$", color=u.SLATE, fontsize=10.5)
    ax1.text(-0.14, 1.40, r"$z$", color=u.SLATE, fontsize=10.5)
    ax1.plot([0, 1.25], [0, 1.05], color=u.RED, lw=2.2)
    ax1.plot([1.25, 1.25], [0, 1.05], ls="--", color=u.DARK, lw=1.1)
    u.right_angle(ax1, (1.25, 0), -0.11, 0.11, color=u.DARK)
    u.angle_arc(ax1, (0, 0), 0.36, 40, 90, label=r"$\theta$", label_pos=(0.14, 0.44), color=u.BLUE, fontsize=10)
    ax1.text(0.55, 0.62, r"$r$", color=u.RED, fontsize=11)
    ax1.text(1.36, 0.52, r"$z$", color=u.DARK, fontsize=10)

    # Right: xy-plane -> s, phi
    ax2.set_xlim(-0.4, 2.0)
    ax2.set_ylim(-0.4, 1.75)
    ax2.text(0.8, 1.58, r"$\phi=\tan^{-1}(y/x)$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    u.arrow(ax2, (0, 0), (1.7, 0), color=u.SLATE, lw=1.1, mutation_scale=9)
    u.arrow(ax2, (0, 0), (0, 1.45), color=u.SLATE, lw=1.1, mutation_scale=9)
    ax2.text(1.75, 0, r"$x$", color=u.SLATE, fontsize=10.5)
    ax2.text(-0.14, 1.40, r"$y$", color=u.SLATE, fontsize=10.5)
    ax2.plot([0, 1.25], [0, 0.95], color=u.GREEN, lw=2.2)
    ax2.plot([1.25, 1.25], [0, 0.95], ls="--", color=u.DARK, lw=1.1)
    u.right_angle(ax2, (1.25, 0), -0.11, 0.11, color=u.DARK)
    u.angle_arc(ax2, (0, 0), 0.42, 0, 37, label=r"$\phi$", label_pos=(0.54, 0.16), color=u.GREEN, fontsize=10)
    ax2.text(0.62, -0.22, r"$x$", color=u.DARK, fontsize=10)
    ax2.text(1.36, 0.46, r"$y$", color=u.DARK, fontsize=10)

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-37")


def fig_p1_38():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.4, 2.2), ylim=(-1.1, 1.65))
    ax.text(0.4, 1.48, r"$\mathrm{Spherical\ Triad:}\ \hat{r}\times\hat{\theta}=\hat{\phi}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax.plot([0, 0], [0, 1.3], color=u.SLATE, lw=1.1)
    ax.plot([0, -0.85], [0, -0.58], color=u.SLATE, lw=1.1)
    ax.plot([0, 1.4], [0, 0], color=u.SLATE, lw=1.1)
    ax.text(-0.14, 1.25, r"$z$", color=u.SLATE, fontsize=10.5)
    ax.text(-1.02, -0.66, r"$x$", color=u.SLATE, fontsize=10.5)
    ax.text(1.48, 0, r"$y$", color=u.SLATE, fontsize=10.5, va="center")
    P = (0.85, 0.85)
    ax.plot([0, P[0]], [0, P[1]], color=u.DARK, lw=1.8)
    ax.plot(*P, "o", color=u.DARK, ms=5, zorder=6)
    u.angle_arc(ax, (0, 0), 0.36, 45, 90, label=r"$\theta$", label_pos=(0.14, 0.42), color=u.DARK, fontsize=10)
    u.arrow(ax, P, (P[0] + 0.45, P[1] + 0.45), color=u.RED, lw=2.0, mutation_scale=11)
    u.arrow(ax, P, (P[0] + 0.42, P[1] - 0.36), color=u.BLUE, lw=2.0, mutation_scale=11)
    u.arrow(ax, P, (P[0] + 0.50, P[1] + 0.06), color=u.GREEN, lw=2.0, mutation_scale=11)
    ax.text(P[0] + 0.50, P[1] + 0.48, r"$\hat{r}$", color=u.RED, fontsize=11)
    ax.text(P[0] + 0.48, P[1] - 0.42, r"$\hat{\theta}$", color=u.BLUE, fontsize=11)
    ax.text(P[0] + 0.56, P[1] + 0.06, r"$\hat{\phi}$", color=u.GREEN, fontsize=11)
    u.save_fig(fig, "ch1-p1-38")


def fig_p1_39():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.35, 1.45)

    ax1.text(0, 1.28, r"$\mathrm{(a)}\ \mathbf{v}_1=r^2\hat{r}:\ 4\pi R^4$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, -0.05), 0.85, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6, alpha=0.5))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        u.arrow(ax1, (0.25 * np.cos(ang), -0.05 + 0.25 * np.sin(ang)), (0.98 * np.cos(ang), -0.05 + 0.98 * np.sin(ang)),
                color=u.BLUE, lw=1.6, mutation_scale=9)
    ax1.text(0, -1.20, r"$\nabla\cdot\mathbf{v}_1 = 4r$", color=u.BLUE, fontsize=9.8, ha="center")

    ax2.text(0, 1.28, r"$\mathrm{(b)}\ \mathbf{v}_2=\hat{r}/r^2:\ 4\pi$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, -0.05), 0.85, fc=u.RED_FILL, ec=u.RED, lw=1.6, alpha=0.45))
    ax2.add_patch(Circle((0, -0.05), 0.13, fc=u.RED, ec=u.DARK, lw=1.0, zorder=6))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        u.arrow(ax2, (0.22 * np.cos(ang), -0.05 + 0.22 * np.sin(ang)), (0.72 * np.cos(ang), -0.05 + 0.72 * np.sin(ang)),
                color=u.RED, lw=1.5, mutation_scale=9)
    ax2.text(0, -1.20, r"$\nabla\cdot\mathbf{v}_2 = 4\pi\delta^3(\mathbf{r})$", color=u.RED_DARK, fontsize=9.8, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-39")


def fig_p1_40():
    fig, ax = u.setup_ax(figsize=(5.4, 3.1), xlim=(-1.75, 1.85), ylim=(-1.15, 1.65))
    th = np.linspace(0, np.pi, 120)
    R = 1.15
    ax.fill(R * np.cos(th), -0.15 + R * np.sin(th), color=u.BLUE_FILL, alpha=0.55, zorder=2)
    ax.plot(R * np.cos(th), -0.15 + R * np.sin(th), color=u.BLUE, lw=2.0, zorder=3)
    u.draw_ellipse_ring(ax, 0, -0.15, R, 0.28, color=u.BLUE, fill=u.AMBER_FILL, lw=1.8, alpha=0.65, zorder=3)
    u.arrow(ax, (0.65, 0.68), (1.05, 1.12), color=u.RED, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(1.12, 1.15, r"$d\vec{a}_{\mathrm{hemi}}\ (\hat{r})$", color=u.RED, fontsize=9.8)
    u.arrow(ax, (0, -0.25), (0, -0.88), color=u.GREEN, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.14, -0.82, r"$d\vec{a}_{\mathrm{base}}\ (-\hat{z}=+\hat{\theta})$", color=u.GREEN, fontsize=9.5)
    ax.text(-0.95, 0.95, r"$r=R$", color=u.DARK, fontsize=10)
    u.save_fig(fig, "ch1-p1-40")


def fig_p1_41():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.3, 2.0), ylim=(-1.0, 1.85))
    ax.plot([0, 0], [0, 1.65], color=u.SLATE, lw=1.1)
    ax.plot([0, 1.65], [0, 0], color=u.SLATE, lw=1.1)
    ax.plot([0, -1.05], [0, -0.75], color=u.SLATE, lw=1.1)
    ax.text(-0.14, 1.60, r"$z$", color=u.SLATE, fontsize=10.5)
    ax.text(1.70, 0, r"$y$", color=u.SLATE, fontsize=10.5, va="center")
    ax.text(-1.18, -0.82, r"$x$", color=u.SLATE, fontsize=10.5)

    p1 = (-0.75, -0.53)  # (2,0,0)
    p2 = (1.15, 0.0)    # (0,2,0)
    p3 = (0.0, 1.25)    # (0,0,2)
    u.arrow(ax, (0, 0), p1, color=u.RED, lw=2.2, mutation_scale=11, zorder=4)
    # Arc p1 -> p2 in xy plane
    t = np.linspace(0, 1, 60)
    ax.plot((1 - t) * p1[0] + t * p2[0] + 0.18 * np.sin(np.pi * t),
            (1 - t) * p1[1] + t * p2[1] - 0.18 * np.sin(np.pi * t), color=u.BLUE, lw=2.2, zorder=4)
    # Arc p2 -> p3 in yz plane
    th = np.linspace(0, np.pi / 2, 60)
    ax.plot(1.15 * np.cos(th), 1.25 * np.sin(th), color=u.GREEN, lw=2.2, zorder=4)
    ax.text(-0.55, -0.68, r"$(2,0,0)$", fontsize=9.2, color=u.DARK)
    ax.text(1.22, -0.18, r"$(0,2,0)$", fontsize=9.2, color=u.DARK)
    ax.text(0.10, 1.32, r"$(0,0,2)$", fontsize=9.2, color=u.DARK)
    ax.text(-0.18, -0.22, r"$(1)$", color=u.RED, fontsize=9.5)
    ax.text(0.45, -0.42, r"$(2)$", color=u.BLUE, fontsize=9.5)
    ax.text(0.95, 0.85, r"$(3)$", color=u.GREEN, fontsize=9.5)
    u.save_fig(fig, "ch1-p1-41")


def fig_p1_42():
    fig, ax = u.setup_ax(figsize=(5.2, 3.1), xlim=(-0.6, 2.2), ylim=(-0.55, 1.85))
    u.arrow(ax, (0, 0), (1.85, 0), color=u.SLATE, lw=1.2, mutation_scale=10)
    u.arrow(ax, (0, 0), (0, 1.65), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(1.90, 0, r"$x$", color=u.SLATE, fontsize=11, va="center")
    ax.text(-0.16, 1.60, r"$y$", color=u.SLATE, fontsize=11)

    ph = np.radians(36)
    P = (1.15 * np.cos(ph), 1.15 * np.sin(ph))
    ax.plot([0, P[0]], [0, P[1]], ls="--", color=u.DARK, lw=1.2)
    ax.plot(*P, "o", color=u.DARK, ms=4.5)
    u.angle_arc(ax, (0, 0), 0.42, 0, 36, label=r"$\phi$", label_pos=(0.52, 0.14), color=u.DARK, fontsize=10)
    u.arrow(ax, P, (P[0] + 0.55 * np.cos(ph), P[1] + 0.55 * np.sin(ph)), color=u.RED, lw=2.2, mutation_scale=11)
    u.arrow(ax, P, (P[0] - 0.55 * np.sin(ph), P[1] + 0.55 * np.cos(ph)), color=u.GREEN, lw=2.2, mutation_scale=11)
    ax.text(P[0] + 0.62 * np.cos(ph), P[1] + 0.62 * np.sin(ph), r"$\hat{s}$", color=u.RED, fontsize=11.5)
    ax.text(P[0] - 0.64 * np.sin(ph), P[1] + 0.62 * np.cos(ph), r"$\hat{\phi}$", color=u.GREEN, fontsize=11.5)
    u.save_fig(fig, "ch1-p1-42")


def fig_p1_43():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.2, 1.9), ylim=(-0.95, 1.75))
    # Quarter-cylinder 0 <= s <= 2, 0 <= phi <= pi/2, 0 <= z <= 5
    ax.plot([0, 0], [0, 1.35], color=u.DARK, lw=1.6)
    ax.plot([0, 1.25], [0, 0], color=u.DARK, lw=1.6)
    ax.plot([0, -0.72], [0, -0.52], color=u.DARK, lw=1.6)
    ax.plot([0, 1.25], [1.35, 1.35], color=u.BLUE, lw=1.8)
    ax.plot([0, -0.72], [1.35, 1.35 - 0.52], color=u.BLUE, lw=1.8)
    ax.plot([1.25, 1.25], [0, 1.35], color=u.BLUE, lw=1.8)
    ax.plot([-0.72, -0.72], [-0.52, 1.35 - 0.52], color=u.BLUE, lw=1.8)
    t = np.linspace(0, 1, 50)
    # Curved quarter-circle arcs at z=0 and z=5
    ax.plot((1 - t) * (-0.72) + t * 1.25 + 0.25 * np.sin(np.pi * t),
            (1 - t) * (-0.52) + 0 - 0.22 * np.sin(np.pi * t), color=u.BLUE, lw=1.8)
    ax.plot((1 - t) * (-0.72) + t * 1.25 + 0.25 * np.sin(np.pi * t),
            (1 - t) * (1.35 - 0.52) + t * 1.35 - 0.22 * np.sin(np.pi * t), color=u.BLUE, lw=1.8)
    ax.text(1.38, 0.72, r"$h=5$", color=u.DARK, fontsize=10)
    ax.text(0.75, -0.52, r"$R=2$", color=u.BLUE, fontsize=10)
    ax.text(0.25, 1.48, r"$0\leq\phi\leq\frac{\pi}{2}$", color=u.DARK, fontsize=10, ha="center")
    u.save_fig(fig, "ch1-p1-43")


def fig_p1_44():
    fig, ax = u.setup_ax(figsize=(6.0, 2.5), xlim=(-2.4, 7.2), ylim=(-0.95, 1.45))
    ax.plot([-2.1, 6.8], [0, 0], color=u.DARK, lw=1.5)
    for x in [-1, 0, 2, 3, 5, 6]:
        ax.plot([x, x], [-0.08, 0.08], color=u.DARK, lw=1.2)
    # Interval [2,6] & [0,5] & [0,3]
    ax.plot([2, 6], [-0.28, -0.28], color=u.BLUE, lw=3.0, alpha=0.65)
    ax.text(4.0, -0.52, r"$\mathrm{(a)}\ [2,6]$", color=u.BLUE, fontsize=9, ha="center")
    ax.plot([0, 5], [-0.68, -0.68], color=u.GREEN, lw=3.0, alpha=0.65)
    ax.text(2.5, -0.90, r"$\mathrm{(b)}\ [0,5]$", color=u.GREEN, fontsize=9, ha="center")

    # Delta spikes at x0 = -2 (d), -1 (c, outside [0,3]), pi (b), 3 (a)
    for x0, lbl, c in [(-2.0, r"$-2$", u.PURPLE), (-1.0, r"$-1\ (\mathrm{out})$", u.MUTED),
                       (3.0, r"$3$", u.RED), (3.1416, r"$\pi$", u.GREEN)]:
        u.arrow(ax, (x0, 0), (x0, 0.92), color=c, lw=1.8, mutation_scale=10)
        dy = 1.05 if x0 != 3.1416 else 1.25
        dx = 0.0 if x0 != 3.1416 else 0.35
        ax.text(x0 + dx, dy, lbl, color=c, fontsize=9.2, ha="center")
    u.save_fig(fig, "ch1-p1-44")


def fig_p1_45():
    fig, ax = u.setup_ax(figsize=(6.2, 2.7), xlim=(-3.0, 3.0), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Delta\ Scaling\ Rule:}\ \delta(k(x-x_0)) = \frac{1}{|k|}\delta(x-x_0)$",
            fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    rows = [
        (0.45, u.BLUE_FILL, u.BLUE, r"$\mathrm{(a)}\ \delta(3x) = \frac{1}{3}\delta(x)$"),
        (-0.22, u.GREEN_FILL, u.GREEN, r"$\mathrm{(b)}\ \delta(1-x) = \delta(x-1)$"),
        (-0.89, u.RED_FILL, u.RED, r"$\mathrm{(c)}\ \delta(3x+1) = \frac{1}{3}\delta\left(x+\frac{1}{3}\right)$"),
    ]
    for y, fc, ec, txt in rows:
        ax.add_patch(FancyBboxPatch((-2.65, y - 0.16), 5.3, 0.50, boxstyle="round,pad=0.04,rounding_size=0.10", fc=fc, ec=ec, lw=1.3))
        ax.text(0, y + 0.09, txt, ha="center", va="center", fontsize=9.8, color=u.DARK)
    u.save_fig(fig, "ch1-p1-45")


def fig_p1_46():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    # Left: Derivative of narrow Gaussian showing odd doublet x delta'(x) = -delta(x)
    x = np.linspace(-1.5, 1.5, 300)
    s = 0.20
    d_gauss = -(x / (s**3 * np.sqrt(2 * np.pi))) * np.exp(-0.5 * (x / s) ** 2)
    ax1.plot(x, d_gauss, color=u.RED, lw=2.1)
    ax1.axhline(0, color=u.SLATE, lw=0.8)
    ax1.set_title(r"$\mathrm{(a)}\ x\,\delta'(x) = -\delta(x)$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax1.set_xlabel(r"$x$", fontsize=9.5)
    ax1.grid(alpha=0.25)

    # Right: Step function theta(x) -> delta(x)
    ax2.plot([-1.5, 0.0], [0, 0], color=u.BLUE, lw=2.3)
    ax2.plot([0.0, 1.5], [1, 1], color=u.BLUE, lw=2.3)
    ax2.plot([0, 0], [0, 1], ls=":", color=u.BLUE, lw=1.1)
    u.arrow(ax2, (0, 0), (0, 1.35), color=u.RED, lw=2.1, mutation_scale=11)
    ax2.text(0.18, 1.15, r"$\frac{d\theta}{dx}=\delta(x)$", color=u.RED, fontsize=10)
    ax2.set_title(r"$\mathrm{(b)}\ \theta(x)\ \mathrm{and}\ \delta(x)$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$x$", fontsize=9.5)
    ax2.set_ylim(-0.15, 1.5)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-46")


def fig_p1_47():
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(8.2, 2.6), dpi=160)
    for ax in (ax1, ax2, ax3):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.4, 1.4)
        ax.set_ylim(-1.25, 1.35)

    ax1.text(0, 1.15, r"$\mathrm{(a)\ Point}\ q\ \mathrm{at}\ \vec{r}'$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    u.charge_dot(ax1, 0.3, 0.15, "+", r"$q$", offset=(0.15, 0.10))
    u.arrow(ax1, (-0.8, -0.6), (0.24, 0.10), color=u.SLATE, lw=1.4, mutation_scale=9)
    ax1.text(-0.4, -0.35, r"$\vec{r}'$", color=u.SLATE, fontsize=10)
    ax1.text(0, -1.05, r"$\rho=q\,\delta^3(\vec{r}-\vec{r}')$", color=u.RED_DARK, fontsize=9.2, ha="center")

    ax2.text(0, 1.15, r"$\mathrm{(b)\ Dipole}$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    u.charge_dot(ax2, -0.4, -0.3, "-", r"$-q$", offset=(-0.22, -0.20))
    u.charge_dot(ax2, 0.5, 0.4, "+", r"$+q$", offset=(0.14, 0.12))
    u.arrow(ax2, (-0.34, -0.25), (0.44, 0.35), color=u.DARK, lw=1.5, mutation_scale=10)
    ax2.text(0.18, -0.02, r"$\vec{a}$", color=u.DARK, fontsize=10)
    ax2.text(0, -1.05, r"$q\delta^3(\vec{r}-\vec{a})-q\delta^3(\vec{r})$", color=u.DARK, fontsize=8.8, ha="center")

    ax3.text(0, 1.15, r"$\mathrm{(c)\ Thin\ Shell}\ R$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    ax3.add_patch(Circle((0, -0.05), 0.72, fc="none", ec=u.RED, lw=2.8))
    ax3.plot([0, 0.72], [-0.05, -0.05], color=u.DARK, lw=1.2)
    ax3.text(0.36, 0.06, r"$R$", color=u.DARK, fontsize=10, ha="center")
    ax3.text(0, -1.05, r"$\rho=\frac{Q}{4\pi R^2}\delta(r-R)$", color=u.RED_DARK, fontsize=9.0, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-47")


def fig_p1_48():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.3, 1.45)

    # (c) Sphere radius 6, c has |c| = sqrt(38) > 6 -> outside -> 0
    ax1.text(0, 1.28, r"$\mathrm{(c)}\ |\vec{c}|=\sqrt{38}>6\ \mathrm{(outside)}$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, -0.1), 0.75, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6, alpha=0.5))
    ax1.text(0, -0.1, r"$R=6$", color=u.BLUE, fontsize=10, ha="center", va="center")
    ax1.plot(1.05, 0.45, "o", color=u.RED, ms=6)
    ax1.text(1.12, 0.52, r"$\vec{c}$", color=u.RED, fontsize=11)
    ax1.text(0, -1.15, r"$\mathrm{Integral}=0$", color=u.RED_DARK, fontsize=9.5, ha="center")

    # (d) Sphere radius 1.5 centered at (2,2,2), e=(3,2,1) at distance sqrt(2) < 1.5 -> inside -> -4
    ax2.text(0, 1.28, r"$\mathrm{(d)}\ |\vec{e}-\vec{r}_0|=\sqrt{2}<1.5\ \mathrm{(inside)}$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, -0.1), 0.85, fc=u.GREEN_FILL, ec=u.GREEN, lw=1.6, alpha=0.5))
    ax2.plot(0, -0.1, "o", color=u.DARK, ms=4)
    ax2.plot(0.55, 0.25, "o", color=u.RED, ms=6)
    ax2.text(0.65, 0.30, r"$\vec{e}$", color=u.RED, fontsize=11)
    ax2.text(0, -1.15, r"$\mathrm{Integral}=-4$", color=u.GREEN, fontsize=9.5, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-48")


def fig_p1_49():
    fig, ax = u.setup_ax(figsize=(6.0, 2.8), xlim=(-3.0, 3.0), ylim=(-1.25, 1.4))
    ax.text(0, 1.18, r"$J = \int_V e^{-r}\,\nabla\cdot(\hat{r}/r^2)\,d\tau = 4\pi$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.85, -0.90), 2.6, 1.75, boxstyle="round,pad=0.05,rounding_size=0.12", fc=u.RED_FILL, ec=u.RED, lw=1.5))
    ax.text(-1.55, 0.45, r"$\mathrm{Method\ 1\ (Delta)}$", ha="center", fontsize=9.8, fontweight="bold", color=u.RED_DARK)
    ax.text(-1.55, -0.25, r"$4\pi\int_V e^{-r}\delta^3(\vec{r})\,d\tau = 4\pi$", ha="center", fontsize=9.5, color=u.DARK)

    ax.add_patch(FancyBboxPatch((0.25, -0.90), 2.6, 1.75, boxstyle="round,pad=0.05,rounding_size=0.12", fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5))
    ax.text(1.55, 0.45, r"$\mathrm{Method\ 2\ (IBP)}$", ha="center", fontsize=9.8, fontweight="bold", color=u.BLUE)
    ax.text(1.55, -0.25, r"$4\pi(1-e^{-R}) + 4\pi e^{-R} = 4\pi$", ha="center", fontsize=9.2, color=u.DARK)
    u.save_fig(fig, "ch1-p1-49")


def fig_p1_50():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.25, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Classification\ of\ Fields\ by\ Divergence\ and\ Curl}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    cards = [
        (-3.0, r"$\mathbf{F}_1 = x^2\hat{z}$", r"$\nabla\cdot\mathbf{F}_1=0 \Rightarrow \nabla\times\mathbf{A}_1$", u.BLUE_FILL, u.BLUE),
        (-0.95, r"$\mathbf{F}_2 = \vec{r}$", r"$\nabla\times\mathbf{F}_2=\mathbf{0} \Rightarrow \nabla U_2$", u.GREEN_FILL, u.GREEN),
        (1.10, r"$\mathbf{F}_3 = (yz,zx,xy)$", r"$\mathrm{Both}\ \nabla U_3\ \mathrm{and}\ \nabla\times\mathbf{A}_3$", u.AMBER_FILL, u.AMBER),
    ]
    for x, t, f, fc, ec in cards:
        ax.add_patch(FancyBboxPatch((x, -0.85), 1.9, 1.55, boxstyle="round,pad=0.05,rounding_size=0.12", fc=fc, ec=ec, lw=1.5))
        ax.text(x + 0.95, 0.30, t, ha="center", fontsize=9.5, fontweight="bold", color=u.DARK)
        ax.text(x + 0.95, -0.35, f, ha="center", fontsize=9.0, color=u.DARK)
    u.save_fig(fig, "ch1-p1-50")


def fig_p1_51():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Loop split into paths I and II between a and b
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.25, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{Irrotational\ Paths\ I\ and\ II}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    th1 = np.linspace(0, np.pi, 80)
    ax1.plot(-0.95 * np.cos(th1), 0.65 * np.sin(th1), color=u.BLUE, lw=2.2)
    ax1.plot(-0.95 * np.cos(th1), -0.65 * np.sin(th1), color=u.RED, lw=2.2)
    u.arrow(ax1, (-0.1, 0.65), (0.2, 0.65), color=u.BLUE, lw=2.2, mutation_scale=11)
    u.arrow(ax1, (-0.1, -0.65), (0.2, -0.65), color=u.RED, lw=2.2, mutation_scale=11)
    ax1.plot(-0.95, 0, "o", color=u.DARK, ms=5.5, zorder=6)
    ax1.plot(0.95, 0, "o", color=u.DARK, ms=5.5, zorder=6)
    ax1.text(-1.14, 0, r"$\mathbf{a}$", fontsize=11, color=u.DARK, ha="right", va="center")
    ax1.text(1.12, 0, r"$\mathbf{b}$", fontsize=11, color=u.DARK, va="center")
    ax1.text(0, 0.85, r"$\mathrm{I}$", color=u.BLUE, fontsize=10.5, ha="center")
    ax1.text(0, -0.92, r"$\mathrm{II}$", color=u.RED, fontsize=10.5, ha="center")

    # Right: Equivalence chain
    ax2.set_xlim(-1.6, 1.6)
    ax2.set_ylim(-1.25, 1.45)
    ax2.text(0, 1.28, r"$\mathrm{Theorem\ 1\ Equivalences}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.text(0, 0.55, r"$\mathrm{(d)}\ \mathbf{F}=-\nabla V \Rightarrow \mathrm{(a)}\ \nabla\times\mathbf{F}=\mathbf{0}$", fontsize=9.2, color=u.BLUE, ha="center")
    ax2.text(0, 0.0, r"$\Updownarrow$", fontsize=12, color=u.DARK, ha="center")
    ax2.text(0, -0.55, r"$\mathrm{(c)}\ \oint\mathbf{F}\cdot d\mathbf{l}=0 \Leftrightarrow \mathrm{(b)\ path\ indep.}$", fontsize=9.2, color=u.RED_DARK, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-51")


def fig_p1_52():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.25, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{Gluing\ Two\ Surfaces\ Along}\ \mathcal{P}$", fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    th = np.linspace(0, np.pi, 80)
    ax1.fill(0.95 * np.cos(th), 0.72 * np.sin(th), color=u.BLUE_FILL, alpha=0.5)
    ax1.plot(0.95 * np.cos(th), 0.72 * np.sin(th), color=u.BLUE, lw=2.0)
    ax1.fill(0.95 * np.cos(th), -0.72 * np.sin(th), color=u.GREEN_FILL, alpha=0.5)
    ax1.plot(0.95 * np.cos(th), -0.72 * np.sin(th), color=u.GREEN, lw=2.0)
    ax1.plot([-0.95, 0.95], [0, 0], color=u.DARK, lw=1.6)
    ax1.text(1.08, 0, r"$\mathcal{P}$", fontsize=11, color=u.DARK, va="center")
    ax1.text(0, 0.38, r"$\mathrm{I}$", color=u.BLUE, fontsize=11, ha="center")
    ax1.text(0, -0.45, r"$\mathrm{II}$", color=u.GREEN, fontsize=11, ha="center")

    ax2.set_xlim(-1.6, 1.6)
    ax2.set_ylim(-1.25, 1.45)
    ax2.text(0, 1.28, r"$\mathrm{Theorem\ 2\ Equivalences}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.text(0, 0.55, r"$\mathrm{(d)}\ \mathbf{F}=\nabla\times\mathbf{A} \Rightarrow \mathrm{(a)}\ \nabla\cdot\mathbf{F}=0$", fontsize=9.2, color=u.BLUE, ha="center")
    ax2.text(0, 0.0, r"$\Updownarrow$", fontsize=12, color=u.DARK, ha="center")
    ax2.text(0, -0.55, r"$\mathrm{(c)}\ \oint\mathbf{F}\cdot d\mathbf{a}=0 \Leftrightarrow \mathrm{(b)\ surf.\ indep.}$", fontsize=9.2, color=u.GREEN, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-52")


def fig_p1_53():
    fig, ax = u.setup_ax(figsize=(6.2, 2.7), xlim=(-3.0, 3.0), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Potentials\ for\ Problem\ 1.15\ Fields}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.85, 0.12), 5.7, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.GREEN_FILL, ec=u.GREEN, lw=1.4))
    ax.text(0, 0.48, r"$\mathrm{(a)}\ \mathbf{v}_c = \nabla t,\quad t = xy^2 + yz^2\ \ (\nabla\times\mathbf{v}_c=\mathbf{0})$",
            ha="center", va="center", fontsize=9.8, color=u.DARK)
    ax.add_patch(FancyBboxPatch((-2.85, -0.88), 5.7, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4))
    ax.text(0, -0.52, r"$\mathrm{(b)}\ \mathbf{v}_a = \nabla\times\mathbf{W},\quad \mathbf{W}=-x^2 z\,\hat{y}-\frac{3}{2}x^2 z^2\,\hat{z}\ \ (\nabla\cdot\mathbf{v}_a=0)$",
            ha="center", va="center", fontsize=9.5, color=u.DARK)
    u.save_fig(fig, "ch1-p1-53")


if __name__ == "__main__":
    funcs = [
        fig_p1_29, fig_p1_30, fig_p1_31, fig_p1_32, fig_p1_33, fig_p1_34, fig_p1_35,
        fig_p1_36, fig_p1_37, fig_p1_38, fig_p1_39, fig_p1_40, fig_p1_41, fig_p1_42,
        fig_p1_43, fig_p1_44, fig_p1_45, fig_p1_46, fig_p1_47, fig_p1_48, fig_p1_49,
        fig_p1_50, fig_p1_51, fig_p1_52, fig_p1_53,
    ]
    names = [f"ch1-p1-{i:02d}" for i in range(29, 54)]
    for fn in funcs:
        fn()
    u.make_contact_sheet(names[:12], "sheet_ch1_sec3_4", ncols=3)
    u.make_contact_sheet(names[12:], "sheet_ch1_sec5_6", ncols=3)
    print("Generated Chapter 1 problems 1.29 - 1.53.")
