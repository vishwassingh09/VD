"""Generate Chapter 2 Sections 2.1, 2.2, 2.3 problem diagrams (Prob. 2.1 - 2.30)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, Rectangle
from ed_diag_utils import (
    DARK, SLATE, MUTED, LIGHT_SLATE, RED, RED_FILL, RED_DARK,
    BLUE, BLUE_FILL, BLUE_SOFT, GREEN, GREEN_FILL, AMBER, AMBER_FILL,
    PURPLE, METAL_FILL, save_fig, arrow, double_arrow, charge_dot,
    angle_arc, right_angle, draw_ellipse_ring, make_contact_sheet,
)


# -------------------- SECTION 2.1 (2.1 - 2.8) --------------------

def make_p2_01():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.3))

    # Left: 12-gon (clock) with 6 o'clock removed
    ax = axes[0]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.65, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=LIGHT_SLATE, lw=1.0, ls=":"))
    for k in range(12):
        ang = np.deg2rad(90 - 30 * k)  # k=0 is 12 o'clock, k=6 is 6 o'clock
        x, y = R * np.cos(ang), R * np.sin(ang)
        if k == 6:
            ax.add_patch(Circle((x, y), 0.085, facecolor="white", edgecolor=BLUE, lw=1.5, ls="--", zorder=5))
            ax.text(x + 0.16, y - 0.04, r"missing ($-q$)", fontsize=9.8, color=BLUE)
        else:
            charge_dot(ax, x, y, "+", radius=0.065)
        if k in (0, 3, 9):
            lbl = {0: "12", 3: "3", 9: "9"}[k]
            ax.text(1.25 * np.cos(ang), 1.25 * np.sin(ang), lbl, ha="center", va="center", fontsize=9.5, color=MUTED)

    charge_dot(ax, 0, 0, "+", r"$Q$", offset=(0.12, 0.08), radius=0.085, color=GREEN)
    arrow(ax, (0, 0), (0, -0.62), color=BLUE, lw=2.2, mutation_scale=13, zorder=7)
    ax.text(0.10, -0.42, r"$\vec{F}_{\mathrm{net}}$", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(0, -1.50, r"$n=12$: equal to $-q$ at 6 o'clock", ha="center", fontsize=10.8, color=DARK)

    # Right: 13-gon with bottom charge removed
    ax = axes[1]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.65, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=LIGHT_SLATE, lw=1.0, ls=":"))
    for k in range(13):
        ang = np.deg2rad(-90 + k * (360.0 / 13.0))
        x, y = R * np.cos(ang), R * np.sin(ang)
        if k == 0:
            ax.add_patch(Circle((x, y), 0.085, facecolor="white", edgecolor=BLUE, lw=1.5, ls="--", zorder=5))
            ax.text(x + 0.15, y - 0.04, r"missing ($-q$)", fontsize=9.8, color=BLUE)
        else:
            charge_dot(ax, x, y, "+", radius=0.065)

    charge_dot(ax, 0, 0, "+", r"$Q$", offset=(0.12, 0.08), radius=0.085, color=GREEN)
    arrow(ax, (0, 0), (0, -0.62), color=BLUE, lw=2.2, mutation_scale=13, zorder=7)
    ax.text(0.10, -0.42, r"$\vec{F}_{\mathrm{net}}$", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(0, -1.50, r"$n=13$: no opposite pairs, same trick", ha="center", fontsize=10.8, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-01")


def make_p2_02():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    ax.set_xlim(-2.1, 2.3)
    ax.set_ylim(-0.55, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    d2 = 1.05
    z = 1.35
    ax.plot([-1.65, 1.75], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.plot([0, 0], [-0.25, 2.15], color=MUTED, lw=1.1, ls=":")
    ax.text(1.80, -0.05, r"$x$", fontsize=12, color=SLATE)
    ax.text(0.06, 2.12, r"$z$", fontsize=12, color=SLATE)

    charge_dot(ax, -d2, 0, "+", r"$+q$", offset=(-0.20, -0.30), radius=0.09)
    charge_dot(ax, d2, 0, "-", r"$-q$", offset=(0.06, -0.30), radius=0.09)
    ax.text(-d2 - 0.16, 0.18, r"$-d/2$", ha="center", fontsize=10, color=SLATE)
    ax.text(d2 + 0.16, 0.18, r"$+d/2$", ha="center", fontsize=10, color=SLATE)

    P = (0, z)
    ax.plot([-d2, 0], [0, z], color=SLATE, lw=1.3, ls="--")
    ax.plot([d2, 0], [0, z], color=SLATE, lw=1.3, ls="--")
    ax.scatter([0], [z], s=34, color=DARK, zorder=6)
    ax.text(-0.22, z + 0.02, r"$P$", fontsize=12, color=DARK)
    ax.text(-0.72, 0.72, r"$\mathfrak{r}$", fontsize=12, color=SLATE)
    ax.text(0.62, 0.72, r"$\mathfrak{r}$", fontsize=12, color=SLATE)
    ax.text(0.06, 0.62, r"$z$", fontsize=11.5, color=SLATE)

    angle_arc(ax, P, 0.34, 270, 270 + np.rad2deg(np.arctan2(d2, z)), label=r"$\theta$", label_pos=(0.14, z - 0.44))

    # E+ and E- vectors
    r_len = np.hypot(d2, z)
    ux, uz = d2 / r_len, z / r_len
    L_e = 0.78
    arrow(ax, P, (L_e * ux, z + L_e * uz), color=RED, lw=1.7, mutation_scale=11)
    arrow(ax, P, (L_e * ux, z - L_e * uz), color=BLUE, lw=1.7, mutation_scale=11)
    arrow(ax, P, (2 * L_e * ux, z), color=GREEN, lw=2.3, mutation_scale=13, zorder=7)

    ax.text(L_e * ux + 0.06, z + L_e * uz, r"$\vec{E}_+$", fontsize=12, color=RED)
    ax.text(L_e * ux + 0.16, z - L_e * uz + 0.02, r"$\vec{E}_-$", fontsize=12, color=BLUE)
    ax.text(2 * L_e * ux + 0.08, z - 0.04, r"$\vec{E}_{\mathrm{net}}$", fontsize=12.5, color=GREEN, fontweight="bold")
    ax.plot([L_e * ux, 2 * L_e * ux], [z + L_e * uz, z], color=LIGHT_SLATE, lw=1.0, ls=":")
    ax.plot([L_e * ux, 2 * L_e * ux], [z - L_e * uz, z], color=LIGHT_SLATE, lw=1.0, ls=":")

    save_fig(fig, "ch2-p2-02")


def make_p2_03():
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.set_xlim(-1.2, 2.8)
    ax.set_ylim(-0.55, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-0.3, 0), (2.5, 0), color=MUTED, lw=1.2, mutation_scale=10)
    arrow(ax, (0, -0.25), (0, 2.15), color=MUTED, lw=1.2, mutation_scale=10)
    ax.text(2.55, -0.05, r"$x$", fontsize=12.5, color=SLATE)
    ax.text(0.08, 2.10, r"$z$", fontsize=12.5, color=SLATE)

    L = 2.0
    ax.plot([0, L], [0, 0], color=RED, lw=3.6, zorder=3)
    ax.text(1.65, -0.25, r"$\lambda$", fontsize=12.5, color=RED)
    ax.text(L, -0.25, r"$L$", ha="center", fontsize=11.5, color=DARK)
    ax.text(-0.14, -0.22, r"$0$", fontsize=11, color=DARK)

    x0 = 1.05
    ax.plot([x0 - 0.09, x0 + 0.09], [0, 0], color=AMBER, lw=5.5, zorder=4)
    ax.text(x0, -0.26, r"$dq=\lambda\,dx$", ha="center", fontsize=10.5, color=AMBER)

    z = 1.25
    P = (0, z)
    ax.scatter([0], [z], s=36, color=DARK, zorder=6)
    ax.text(0.10, z + 0.04, r"$P(0,z)$", fontsize=11.5, color=DARK)
    ax.plot([x0, 0], [0, z], color=SLATE, lw=1.3, ls="--")
    ax.text(0.62, 0.68, r"$\mathfrak{r}=\sqrt{z^2+x^2}$", fontsize=11, color=SLATE)

    ang_deg = np.rad2deg(np.arctan2(x0, z))
    angle_arc(ax, P, 0.34, 270, 270 + ang_deg, label=r"$\theta$", label_pos=(0.16, z - 0.44))

    r_len = np.hypot(x0, z)
    ux, uz = -x0 / r_len, z / r_len
    dE = 0.85
    arrow(ax, P, (dE * ux, z + dE * uz), color=BLUE, lw=2.1, mutation_scale=12, zorder=7)
    ax.text(dE * ux - 0.35, z + dE * uz + 0.04, r"$d\vec{E}$", fontsize=12.5, color=BLUE)
    # components
    arrow(ax, P, (dE * ux, z), color=GREEN, lw=1.3, ls="--", mutation_scale=9)
    arrow(ax, P, (0, z + dE * uz), color=GREEN, lw=1.3, ls="--", mutation_scale=9)
    ax.text(dE * ux * 0.55, z - 0.18, r"$dE_x$", ha="center", fontsize=10.5, color=GREEN)
    ax.text(0.10, z + dE * uz * 0.55, r"$dE_z$", fontsize=10.5, color=GREEN)

    save_fig(fig, "ch2-p2-03")


def make_p2_04():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.1, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")

    # 3D perspective square of side a in xy-plane
    pts = np.array([[-1.25, -0.55], [0.75, -0.55], [1.25, 0.35], [-0.75, 0.35]])
    for i in range(4):
        p1, p2 = pts[i], pts[(i + 1) % 4]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=RED, lw=3.0, zorder=3)

    O = (0.0, -0.10)
    P = (0.0, 1.45)
    mid_right = 0.5 * (pts[1] + pts[2])  # (1.0, -0.10)

    ax.plot([O[0], P[0]], [O[1], P[1]], color=MUTED, lw=1.2, ls="--")
    ax.plot([O[0], mid_right[0]], [O[1], mid_right[1]], color=SLATE, lw=1.3, ls="--")
    ax.plot([mid_right[0], P[0]], [mid_right[1], P[1]], color=GREEN, lw=1.6, ls="--")
    right_angle(ax, O, dx=0.12, dy=0.12)

    ax.scatter([O[0], P[0]], [O[1], P[1]], s=[22, 36], color=DARK, zorder=6)
    ax.text(-0.18, 0.65, r"$z$", fontsize=12, color=DARK)
    ax.text(0.45, -0.26, r"$a/2$", fontsize=11, color=SLATE)
    ax.text(0.62, 0.72, r"$r_\perp$", fontsize=12, color=GREEN)
    ax.text(-0.30, -0.78, r"$a$ (side, $\lambda$)", fontsize=11.5, color=RED)

    angle_arc(ax, P, 0.36, 270, 270 + np.rad2deg(np.arctan2(1.0, 1.55)), label=r"$\theta$", label_pos=(0.16, 1.00))

    # E1 from right edge + net E along z
    arrow(ax, P, (-0.38, 2.02), color=BLUE, lw=1.5, mutation_scale=10, alpha=0.75)
    arrow(ax, P, (0.0, 2.15), color=BLUE, lw=2.3, mutation_scale=13, zorder=7)
    ax.text(-0.62, 1.98, r"$\vec{E}_1$", fontsize=11.5, color=BLUE)
    ax.text(0.10, 2.05, r"$\vec{E}_{\mathrm{net}}$", fontsize=12.5, color=BLUE, fontweight="bold")
    ax.text(-0.28, 1.48, r"$P$", fontsize=12, color=DARK)

    save_fig(fig, "ch2-p2-04")


def make_p2_05():
    fig, ax = plt.subplots(figsize=(5.0, 3.4))
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-0.85, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    R, ry = 1.15, 0.34
    draw_ellipse_ring(ax, 0, 0, R, ry, color=RED, lw=2.8, zorder=3)
    ax.plot([-R, R], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.plot([0, 0], [0, 1.40], color=MUTED, lw=1.2, ls="--")
    right_angle(ax, (0, 0), 0.12, 0.12)

    P = (0, 1.35)
    ax.scatter([0, 0], [0, P[1]], s=[20, 36], color=DARK, zorder=6)
    ax.text(0.48, -0.15, r"$r$", fontsize=12, color=DARK)
    ax.text(-0.18, 0.60, r"$z$", fontsize=12, color=DARK)
    ax.text(-0.26, P[1] + 0.02, r"$P$", fontsize=12, color=DARK)

    # Opposite elements dq
    ax.scatter([-R, R], [0, 0], s=42, color=AMBER, zorder=5)
    ax.text(R + 0.08, -0.06, r"$dq=\lambda\,dl$", fontsize=11, color=AMBER)
    ax.plot([-R, 0], [0, P[1]], color=SLATE, lw=1.3, ls="--")
    ax.plot([R, 0], [0, P[1]], color=SLATE, lw=1.3, ls="--")
    ax.text(0.68, 0.72, r"$\mathfrak{r}=\sqrt{r^2+z^2}$", fontsize=11, color=SLATE)

    ang_deg = np.rad2deg(np.arctan2(R, P[1]))
    angle_arc(ax, P, 0.34, 270, 270 + ang_deg, label=r"$\theta$", label_pos=(0.15, P[1] - 0.44))

    # dE vectors and net E
    arrow(ax, P, (-0.42, 1.98), color=BLUE, lw=1.5, mutation_scale=10, alpha=0.7)
    arrow(ax, P, (0.42, 1.98), color=BLUE, lw=1.5, mutation_scale=10, alpha=0.7)
    arrow(ax, P, (0.0, 2.18), color=BLUE, lw=2.3, mutation_scale=13, zorder=7)
    ax.text(-0.68, 1.95, r"$d\vec{E}$", fontsize=11, color=BLUE)
    ax.text(0.10, 2.08, r"$\vec{E}\parallel\hat{z}$", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(0, -0.62, r"Circular loop of radius $r$, line charge $\lambda$", ha="center", fontsize=10.5, color=SLATE)

    save_fig(fig, "ch2-p2-05")


def make_p2_06():
    fig, ax = plt.subplots(figsize=(5.0, 3.4))
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-0.85, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    R, ry = 1.25, 0.38
    draw_ellipse_ring(ax, 0, 0, R, ry, color=RED, lw=1.8, fill=RED_FILL, zorder=1)
    # Concentric ring of radius r, width dr
    r_in, r_out = 0.68, 0.84
    draw_ellipse_ring(ax, 0, 0, r_out, r_out * ry / R, color=AMBER, lw=1.2, fill=AMBER_FILL, zorder=2)
    draw_ellipse_ring(ax, 0, 0, r_in, r_in * ry / R, color=AMBER, lw=1.2, fill=RED_FILL, zorder=3)

    P = (0, 1.38)
    ax.plot([0, 0], [0, P[1]], color=MUTED, lw=1.2, ls="--", zorder=4)
    ax.plot([0, R], [0, 0], color=DARK, lw=1.2, zorder=4)
    ax.plot([0.76, 0], [0, P[1]], color=SLATE, lw=1.2, ls="--", zorder=4)
    ax.scatter([0, 0], [0, P[1]], s=[20, 36], color=DARK, zorder=6)

    ax.text(0.36, -0.14, r"$r$", fontsize=11.5, color=AMBER, fontweight="bold")
    ax.text(1.06, 0.12, r"$R$", fontsize=11.5, color=RED)
    ax.text(0.84, -0.34, r"$dr$", fontsize=10.5, color=AMBER)
    ax.text(-0.18, 0.65, r"$z$", fontsize=12, color=DARK)
    ax.text(0.48, 0.74, r"$\sqrt{r^2+z^2}$", fontsize=10.8, color=SLATE)
    ax.text(-0.24, P[1] + 0.02, r"$P$", fontsize=12, color=DARK)

    arrow(ax, P, (0, 2.15), color=BLUE, lw=2.3, mutation_scale=13, zorder=7)
    ax.text(0.10, 1.98, r"$\vec{E}_{\mathrm{disk}}$", fontsize=12.5, color=BLUE, fontweight="bold")
    ax.text(0, -0.64, r"Ring $dq = \sigma(2\pi r\,dr)$, $\sigma$ uniform", ha="center", fontsize=10.5, color=SLATE)

    save_fig(fig, "ch2-p2-06")


def make_p2_07():
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    ax.set_xlim(-1.5, 3.1)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    z = 2.15
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=RED, lw=2.0, zorder=2))
    ax.plot([-1.3, 2.85], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.text(2.88, -0.05, r"$z$", fontsize=12, color=SLATE)

    # Ring slice at angle theta
    th = np.deg2rad(50)
    dth = np.deg2rad(6)
    x1, x2 = R * np.cos(th + dth), R * np.cos(th - dth)
    y1, y2 = R * np.sin(th + dth), R * np.sin(th - dth)
    ax.add_patch(Polygon([(x1, y1), (x2, y2), (x2, -y2), (x1, -y1)],
                         closed=True, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.2, alpha=0.8, zorder=3))
    ax.plot([x1, x2], [y1, y2], color=AMBER, lw=4.0, zorder=4)

    px, py = R * np.cos(th), R * np.sin(th)
    ax.plot([0, px], [0, py], color=DARK, lw=1.5, zorder=5)
    ax.plot([px, z], [py, 0], color=BLUE, lw=1.6, ls="--", zorder=5)
    ax.scatter([0, z], [0, 0], s=[22, 42], color=[DARK, BLUE], zorder=6)
    ax.text(-0.18, -0.18, r"$O$", fontsize=11, color=DARK)
    ax.text(z + 0.06, -0.22, r"$P\;(z)$", fontsize=11.5, color=BLUE)

    ax.text(0.32, 0.56, r"$R$", fontsize=11.5, color=DARK)
    ax.text(1.42, 0.55, r"$\mathfrak{r}$", fontsize=12.5, color=BLUE)
    ax.text(px + 0.04, py + 0.14, r"$R\,d\theta$", fontsize=10.5, color=AMBER)

    angle_arc(ax, (0, 0), 0.30, 0, 50, label=r"$\theta$", label_pos=(0.38, 0.17))
    psi_deg = np.rad2deg(np.arctan2(py, z - px))
    angle_arc(ax, (z, 0), 0.42, 180 - psi_deg, 180, label=r"$\psi$", label_pos=(z - 0.54, 0.14))

    arrow(ax, (z, 0), (z + 0.65, 0), color=BLUE, lw=2.2, mutation_scale=12, zorder=7)
    ax.text(z + 0.35, 0.14, r"$\vec{E}$", fontsize=12.5, color=BLUE)
    ax.text(0.0, -1.32, r"$z > R$: point-like $q$;   $z < R$: $\vec{E} = \mathbf{0}$", ha="center", fontsize=10.5, color=SLATE)

    save_fig(fig, "ch2-p2-07")


def make_p2_08():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.12
    r = 0.62
    ax.add_patch(Circle((0, 0), R, facecolor="#fee2e2", edgecolor=RED, lw=1.8, alpha=0.45, zorder=1))
    ax.add_patch(Circle((0, 0), r, facecolor="#fca5a5", edgecolor=RED_DARK, lw=1.6, ls="--", zorder=2))
    ax.scatter([0], [0], s=22, color=DARK, zorder=5)
    px, py = r * np.cos(0.6), r * np.sin(0.6)
    ax.scatter([px], [py], s=36, color=BLUE, zorder=6)
    arrow(ax, (0, 0), (px, py), color=DARK, lw=1.4, mutation_scale=10)
    arrow(ax, (0, 0), (-0.80, 0.78), color=RED, lw=1.4, mutation_scale=10)
    ax.text(0.20, 0.28, r"$r$", fontsize=11.5, color=DARK)
    ax.text(-0.56, 0.36, r"$R$", fontsize=11.5, color=RED)
    ax.text(px + 0.08, py + 0.04, r"$Q_{\mathrm{int}}$", fontsize=11, color=BLUE)
    ax.text(0, -1.32, r"Outer shells ($r'>r$) give $0$", ha="center", fontsize=10.5, color=SLATE)

    ax = axes[1]
    rr_in = np.linspace(0, 1, 50)
    rr_out = np.linspace(1, 2.5, 80)
    ax.plot(rr_in, rr_in, color=BLUE, lw=2.2)
    ax.plot(rr_out, 1.0 / rr_out**2, color=BLUE, lw=2.2)
    ax.axvline(1.0, color=RED, lw=1.2, ls="--")
    ax.set_xlim(0, 2.55)
    ax.set_ylim(0, 1.25)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([])
    ax.set_xlabel(r"$r$", fontsize=12)
    ax.set_ylabel(r"$E(r)$", fontsize=12, color=BLUE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(0.45, 0.62, r"$\propto r$", fontsize=11, color=BLUE)
    ax.text(1.42, 0.58, r"$\propto 1/r^2$", fontsize=11, color=BLUE)
    ax.set_title("Radial Field Profile", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-08")


# -------------------- SECTION 2.2 (2.9 - 2.20) --------------------

def make_p2_09():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.95, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.6, ls="--", zorder=1))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.25 * np.cos(ang), 0.25 * np.sin(ang)),
              (0.55 * np.cos(ang), 0.55 * np.sin(ang)), color=BLUE, lw=1.3, mutation_scale=9)
        arrow(ax, (0.72 * np.cos(ang), 0.72 * np.sin(ang)),
              (1.22 * np.cos(ang), 1.22 * np.sin(ang)), color=BLUE, lw=1.9, mutation_scale=11)
    arrow(ax, (0, 0), (0.67, -0.67), color=DARK, lw=1.4, mutation_scale=10)
    ax.text(0.38, -0.26, r"$R$", fontsize=11.5, color=DARK)
    ax.text(0, -1.32, r"$\vec{E}=kr^3\hat{r}$ through sphere $R$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r = np.linspace(0, 1.0, 100)
    ax.plot(r, r**3, color=BLUE, lw=2.2, label=r"$E \propto r^3$")
    ax.plot(r, r**2, color=RED, lw=2.0, ls="--", label=r"$\rho = 5\epsilon_0 k r^2$")
    ax.set_xlim(0, 1.05)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([])
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=10, loc="upper left")
    ax.set_title("Field & Charge Density", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-09")


def make_p2_10():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.1))

    def draw_cube(ax, ox, oy, a, ox3=0.45, oy3=0.35, highlight_front=False):
        # Back-bottom-left is (ox + ox3, oy + oy3)
        f = np.array([[ox, oy], [ox + a, oy], [ox + a, oy + a], [ox, oy + a]])
        b = f + np.array([ox3, oy3])
        if highlight_front:
            ax.add_patch(Polygon(f, closed=True, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.6, alpha=0.65, zorder=3))
        for i in range(4):
            ax.plot([f[i, 0], f[(i + 1) % 4, 0]], [f[i, 1], f[(i + 1) % 4, 1]], color=DARK, lw=1.4, zorder=4)
            ax.plot([b[i, 0], b[(i + 1) % 4, 0]], [b[i, 1], b[(i + 1) % 4, 1]], color=SLATE, lw=1.1, ls="--" if i in (0, 3) else "-", zorder=2)
            ax.plot([f[i, 0], b[i, 0]], [f[i, 1], b[i, 1]], color=SLATE if i == 0 else DARK, lw=1.1 if i == 0 else 1.4, ls="--" if i == 0 else "-", zorder=2)

    # Left: Single cube with corner q
    ax = axes[0]
    ax.set_xlim(-0.3, 2.0)
    ax.set_ylim(-0.45, 1.8)
    ax.set_aspect("equal")
    ax.axis("off")
    draw_cube(ax, 0.15, 0.10, 1.05, ox3=0.48, oy3=0.38, highlight_front=True)
    qx, qy = 0.15 + 0.48, 0.10 + 0.38
    charge_dot(ax, qx, qy, "+", r"$q$", offset=(-0.18, -0.22), radius=0.075)
    ax.text(0.74, 0.72, r"$\Phi = \frac{q}{24\epsilon_0}$", ha="center", fontsize=11, color=BLUE, zorder=6)
    ax.text(0.85, -0.30, "Single cube + target face", ha="center", fontsize=10.8, color=DARK)

    # Right: 2x2x2 super-cube (24 outer squares)
    ax = axes[1]
    ax.set_xlim(-0.3, 2.4)
    ax.set_ylim(-0.45, 2.0)
    ax.set_aspect("equal")
    ax.axis("off")
    a2 = 1.30
    ox3, oy3 = 0.56, 0.44
    draw_cube(ax, 0.15, 0.10, a2, ox3=ox3, oy3=oy3, highlight_front=False)
    # Subdivide front face, top face, right face into 2x2 squares
    x0, y0 = 0.15, 0.10
    ax.plot([x0 + a2 / 2, x0 + a2 / 2], [y0, y0 + a2], color=BLUE, lw=1.2)
    ax.plot([x0, x0 + a2], [y0 + a2 / 2, y0 + a2 / 2], color=BLUE, lw=1.2)
    # top face grid
    ax.plot([x0 + a2 / 2, x0 + a2 / 2 + ox3], [y0 + a2, y0 + a2 + oy3], color=BLUE, lw=1.1)
    ax.plot([x0 + ox3 / 2, x0 + a2 + ox3 / 2], [y0 + a2 + oy3 / 2, y0 + a2 + oy3 / 2], color=BLUE, lw=1.1)
    # right face grid
    ax.plot([x0 + a2 + ox3 / 2, x0 + a2 + ox3 / 2], [y0 + oy3 / 2, y0 + a2 + oy3 / 2], color=BLUE, lw=1.1)
    ax.plot([x0 + a2, x0 + a2 + ox3], [y0 + a2 / 2, y0 + a2 / 2 + oy3], color=BLUE, lw=1.1)

    # Central charge inside 2x2x2 cube
    cx = x0 + a2 / 2 + ox3 / 2
    cy = y0 + a2 / 2 + oy3 / 2
    charge_dot(ax, cx, cy, "+", r"$q$", offset=(0.10, 0.08), radius=0.07)
    ax.text(1.05, -0.30, "8-cube symmetry (24 outer faces)", ha="center", fontsize=10.8, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-10")


def make_p2_11():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.72, facecolor="none", edgecolor=RED, lw=2.4, zorder=3))
    ax.add_patch(Circle((0, 0), 0.40, facecolor="none", edgecolor=BLUE, lw=1.4, ls="--", zorder=2))
    ax.add_patch(Circle((0, 0), 1.08, facecolor="none", edgecolor=BLUE, lw=1.4, ls="--", zorder=2))
    arrow(ax, (0, 0), (0.51, 0.51), color=RED, lw=1.3, mutation_scale=9)
    ax.text(0.32, 0.16, r"$R,\sigma$", fontsize=11, color=RED)
    ax.text(-0.22, -0.22, r"$r<R$", fontsize=10, color=BLUE)
    ax.text(0.68, 0.88, r"$r>R$", fontsize=10.5, color=BLUE)
    ax.text(0, -1.32, "Inner & outer Gaussian spheres", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r1 = np.linspace(0, 1, 30)
    r2 = np.linspace(1, 2.5, 80)
    ax.plot(r1, np.zeros_like(r1), color=BLUE, lw=2.4)
    ax.plot([1, 1], [0, 1], color=BLUE, lw=1.4, ls=":")
    ax.plot(r2, 1.0 / r2**2, color=BLUE, lw=2.4)
    ax.scatter([1], [1], s=26, color=BLUE, zorder=5)
    ax.set_xlim(0, 2.55)
    ax.set_ylim(-0.08, 1.25)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", r"$\frac{\sigma}{\epsilon_0}$"], fontsize=11)
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$E(r)$", fontsize=11.5, color=BLUE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Discontinuity at Shell", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-11")


def make_p2_12():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.05, facecolor=RED_FILL, edgecolor=RED, lw=1.8, zorder=1))
    ax.add_patch(Circle((0, 0), 0.60, facecolor="none", edgecolor=BLUE, lw=1.6, ls="--", zorder=3))
    for ang in [0.4, 2.0, 3.6, 5.2]:
        arrow(ax, (0.60 * np.cos(ang), 0.60 * np.sin(ang)),
              (0.92 * np.cos(ang), 0.92 * np.sin(ang)), color=BLUE, lw=1.5, mutation_scale=9, zorder=4)
    arrow(ax, (0, 0), (0.60, 0), color=DARK, lw=1.4, mutation_scale=10, zorder=5)
    ax.text(0.30, 0.08, r"$r$", fontsize=11.5, color=DARK)
    ax.text(-0.78, 0.72, r"$R,\rho$", fontsize=11.5, color=RED)
    ax.text(0, -1.32, r"Gaussian sphere $r < R$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r1 = np.linspace(0, 1, 50)
    r2 = np.linspace(1, 2.5, 80)
    ax.plot(r1, r1, color=BLUE, lw=2.2)
    ax.plot(r2, 1.0 / r2**2, color=MUTED, lw=1.6, ls="--", label="outside")
    ax.axvline(1, color=RED, lw=1.1, ls=":")
    ax.set_xlim(0, 2.5)
    ax.set_ylim(0, 1.25)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", r"$\frac{\rho R}{3\epsilon_0}$"], fontsize=10.5)
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$E(r)$", fontsize=11.5, color=BLUE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(0.36, 0.58, r"$\frac{\rho r}{3\epsilon_0}$", fontsize=11.5, color=BLUE)
    ax.set_title("Linear Interior Field", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-12")


def make_p2_13():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-1.95, 1.95], [0, 0], color=RED, lw=3.0, zorder=3)
    ax.text(-1.85, 0.14, r"$+\lambda$", fontsize=12, color=RED)

    cx1, cx2, ry = -0.95, 0.95, 0.72
    rx = 0.22
    ax.add_patch(Ellipse((cx1, 0), 2 * rx, 2 * ry, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.5, ls="--", zorder=2))
    ax.add_patch(Ellipse((cx2, 0), 2 * rx, 2 * ry, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.5, ls="--", zorder=2))
    ax.plot([cx1, cx2], [ry, ry], color=BLUE, lw=1.5, ls="--")
    ax.plot([cx1, cx2], [-ry, -ry], color=BLUE, lw=1.5, ls="--")

    arrow(ax, (0, 0), (0, ry), color=DARK, lw=1.5, mutation_scale=10)
    ax.text(0.08, 0.34, r"$s$", fontsize=12, color=DARK)
    double_arrow(ax, (cx1, -ry - 0.22), (cx2, -ry - 0.22), color=SLATE, lw=1.2)
    ax.text(0, -ry - 0.42, r"$l$", ha="center", fontsize=12, color=SLATE)

    # E and da on wall and caps
    arrow(ax, (0.35, ry), (0.35, ry + 0.48), color=BLUE, lw=1.9, mutation_scale=11)
    ax.text(0.45, ry + 0.32, r"$\vec{E}\parallel d\vec{a}$", fontsize=11, color=BLUE)
    arrow(ax, (cx2 + rx, 0.28), (cx2 + rx + 0.45, 0.28), color=GREEN, lw=1.5, mutation_scale=10)
    arrow(ax, (cx2 + 0.32, 0.28), (cx2 + 0.32, 0.65), color=BLUE, lw=1.5, mutation_scale=10)
    ax.text(cx2 + rx + 0.10, 0.42, r"$d\vec{a}_{\mathrm{cap}}\perp\vec{E}$", fontsize=10.5, color=GREEN)

    save_fig(fig, "ch2-p2-13")


def make_p2_14():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    for rad, al in [(1.08, 0.45), (0.82, 0.30), (0.55, 0.18)]:
        ax.add_patch(Circle((0, 0), rad, facecolor=RED, edgecolor="none", alpha=al, zorder=1))
    ax.add_patch(Circle((0, 0), 1.08, facecolor="none", edgecolor=RED, lw=1.8, zorder=2))
    ax.add_patch(Circle((0, 0), 0.72, facecolor="none", edgecolor=BLUE, lw=1.6, ls="--", zorder=3))
    arrow(ax, (0, 0), (0.52, 0.50), color=BLUE, lw=1.5, mutation_scale=10, zorder=4)
    ax.text(0.32, 0.14, r"$r$", fontsize=11.5, color=BLUE)
    ax.text(-1.12, 1.02, r"$\rho=kr$", fontsize=11.5, color=RED)
    ax.text(0, -1.32, "Density grows outward", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r = np.linspace(0, 1, 80)
    ax.plot(r, r**2, color=BLUE, lw=2.3)
    ax.set_xlim(0, 1.1)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", r"$\frac{kR^2}{4\epsilon_0}$"], fontsize=10.5)
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$E(r)$", fontsize=11.5, color=BLUE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(0.45, 0.55, r"$E = \frac{k}{4\epsilon_0}r^2$", fontsize=11.5, color=BLUE)
    ax.set_title("Quadratic Interior Field", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-14")


def make_p2_15():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.92, facecolor=RED_FILL, edgecolor=RED, lw=1.8, zorder=1))
    ax.add_patch(Circle((0, 0), 0.44, facecolor="white", edgecolor=RED, lw=1.6, zorder=2))
    for rr in [0.26, 0.68, 1.15]:
        ax.add_patch(Circle((0, 0), rr, facecolor="none", edgecolor=BLUE, lw=1.3, ls="--", zorder=3))
    arrow(ax, (0, 0), (0.44, 0), color=DARK, lw=1.3, mutation_scale=9, zorder=4)
    arrow(ax, (0, 0), (-0.65, 0.65), color=DARK, lw=1.3, mutation_scale=9, zorder=4)
    ax.text(0.24, 0.08, r"$a$", fontsize=11, color=DARK)
    ax.text(-0.56, 0.34, r"$b$", fontsize=11, color=DARK)
    ax.text(0.75, 0.92, r"$\rho = k/r^2$", fontsize=11, color=RED)
    ax.text(0, -1.32, "3 Gaussian regions (i, ii, iii)", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    a, b = 0.5, 1.2
    r1 = np.linspace(0, a, 20)
    r2 = np.linspace(a, b, 60)
    r3 = np.linspace(b, 2.4, 80)
    ax.plot(r1, np.zeros_like(r1), color=BLUE, lw=2.3)
    ax.plot(r2, (r2 - a) / r2**2, color=BLUE, lw=2.3)
    ax.plot(r3, (b - a) / r3**2, color=BLUE, lw=2.3)
    ax.axvline(a, color=RED, lw=1.0, ls=":")
    ax.axvline(b, color=RED, lw=1.0, ls=":")
    ax.set_xlim(0, 2.45)
    ax.set_ylim(-0.05, 0.62)
    ax.set_xticks([0, a, b])
    ax.set_xticklabels(["0", r"$a$", r"$b$"], fontsize=11)
    ax.set_yticks([])
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$E(r)$", fontsize=11.5, color=BLUE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Field Across Thick Shell", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-15")


def make_p2_16():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.00, facecolor="none", edgecolor=BLUE, lw=2.6, zorder=2))
    ax.add_patch(Circle((0, 0), 0.48, facecolor=RED_FILL, edgecolor=RED, lw=1.8, zorder=2))
    for rr in [0.28, 0.74, 1.22]:
        ax.add_patch(Circle((0, 0), rr, facecolor="none", edgecolor=GREEN, lw=1.2, ls="--", zorder=3))
    arrow(ax, (0, 0), (0.48, 0), color=DARK, lw=1.3, mutation_scale=9, zorder=4)
    arrow(ax, (0, 0), (-0.70, 0.70), color=DARK, lw=1.3, mutation_scale=9, zorder=4)
    ax.text(0.24, 0.08, r"$a$", fontsize=11, color=DARK)
    ax.text(-0.56, 0.36, r"$b$", fontsize=11, color=DARK)
    ax.text(-0.18, -0.22, r"$+\rho$", fontsize=10.5, color=RED)
    ax.text(0.78, 0.72, r"$-\sigma$", fontsize=11, color=BLUE)
    ax.text(0, -1.32, "Coaxial cross-section", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    a, b = 0.6, 1.4
    s1 = np.linspace(0, a, 30)
    s2 = np.linspace(a, b, 50)
    s3 = np.linspace(b, 2.3, 30)
    ax.plot(s1, s1 / a, color=BLUE, lw=2.3)
    ax.plot(s2, a / s2, color=BLUE, lw=2.3)
    ax.plot([b, b], [a / b, 0], color=BLUE, lw=1.4, ls=":")
    ax.plot(s3, np.zeros_like(s3), color=BLUE, lw=2.3)
    ax.set_xlim(0, 2.35)
    ax.set_ylim(-0.08, 1.18)
    ax.set_xticks([0, a, b])
    ax.set_xticklabels(["0", r"$a$", r"$b$"], fontsize=11)
    ax.set_yticks([])
    ax.set_xlabel(r"$s$", fontsize=11.5)
    ax.set_ylabel(r"$E(s)$", fontsize=11.5, color=BLUE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(1.75, 0.14, r"$E=0$", fontsize=11, color=BLUE)
    ax.set_title("Field Drops to 0 Outside", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-16")


def make_p2_17():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    d = 0.62
    ax.add_patch(Rectangle((-1.45, -d), 2.90, 2 * d, facecolor=RED_FILL, edgecolor="none", alpha=0.8, zorder=1))
    ax.plot([-1.45, 1.45], [d, d], color=RED, lw=1.8)
    ax.plot([-1.45, 1.45], [-d, -d], color=RED, lw=1.8)
    ax.plot([-1.45, 1.45], [0, 0], color=MUTED, lw=1.1, ls="--")
    ax.text(-1.35, 0.10, r"$y=0\;(E=0)$", fontsize=9.8, color=SLATE)
    ax.text(1.12, d + 0.10, r"$+d$", fontsize=10.5, color=RED)
    ax.text(1.12, -d - 0.22, r"$-d$", fontsize=10.5, color=RED)

    # Pillbox from y=0 to y>d
    ax.add_patch(Rectangle((-0.38, 0), 0.76, 0.96, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.6, ls="--", alpha=0.6, zorder=3))
    arrow(ax, (0, 0.96), (0, 1.32), color=BLUE, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.12, 1.12, r"$\vec{E}$", fontsize=12, color=BLUE)
    ax.text(0.45, 0.42, r"$y$", fontsize=11, color=BLUE)
    ax.text(0, -1.30, r"Pillbox anchored at $y=0$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    y1 = np.linspace(-2.0, -1.0, 20)
    y2 = np.linspace(-1.0, 1.0, 40)
    y3 = np.linspace(1.0, 2.0, 20)
    ax.plot(y1, -np.ones_like(y1), color=BLUE, lw=2.2)
    ax.plot(y2, y2, color=BLUE, lw=2.2)
    ax.plot(y3, np.ones_like(y3), color=BLUE, lw=2.2)
    ax.axhline(0, color=MUTED, lw=0.9)
    ax.axvline(0, color=MUTED, lw=0.9)
    ax.set_xlim(-2.1, 2.1)
    ax.set_ylim(-1.35, 1.35)
    ax.set_xticks([-1, 0, 1])
    ax.set_xticklabels([r"$-d$", "0", r"$+d$"], fontsize=10.5)
    ax.set_yticks([-1, 1])
    ax.set_yticklabels([r"$-\frac{\rho d}{\epsilon_0}$", r"$+\frac{\rho d}{\epsilon_0}$"], fontsize=10)
    ax.set_xlabel(r"$y$", fontsize=11.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title(r"$E_y(y)$ Profile", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch2-p2-17")


def make_p2_18():
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    ax.set_xlim(-2.2, 2.3)
    ax.set_ylim(-1.72, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    c_plus = (-0.52, -0.15)
    c_minus = (0.58, -0.15)
    R = 1.15
    ax.add_patch(Circle(c_plus, R, facecolor=RED_FILL, edgecolor=RED, lw=1.7, alpha=0.55, zorder=1))
    ax.add_patch(Circle(c_minus, R, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.7, alpha=0.50, zorder=2))
    ax.scatter([c_plus[0], c_minus[0]], [c_plus[1], c_minus[1]], s=30, color=DARK, zorder=6)
    ax.text(c_plus[0] - 0.22, c_plus[1] - 0.22, r"$O_+$", fontsize=11.5, color=RED_DARK)
    ax.text(c_minus[0] + 0.08, c_minus[1] - 0.22, r"$O_-$", fontsize=11.5, color=BLUE)

    P = (0.08, 0.56)
    ax.scatter([P[0]], [P[1]], s=40, color=DARK, zorder=7)
    ax.text(P[0] - 0.04, P[1] + 0.14, r"$P$", ha="center", fontsize=12, color=DARK)

    # Triangle vectors d, r+, r-
    arrow(ax, c_plus, c_minus, color=DARK, lw=2.0, mutation_scale=12, zorder=6)
    arrow(ax, c_plus, P, color=RED, lw=1.8, mutation_scale=11, zorder=6)
    arrow(ax, c_minus, P, color=BLUE, lw=1.8, mutation_scale=11, zorder=6)
    ax.text(0.02, -0.36, r"$\vec{d}$", fontsize=12.5, color=DARK, fontweight="bold")
    ax.text(-0.42, 0.30, r"$\vec{r}_+$", fontsize=12, color=RED)
    ax.text(0.42, 0.30, r"$\vec{r}_-$", fontsize=12, color=BLUE)

    # Constant net field vector inside overlap
    arrow(ax, (-0.18, 0.12), (0.35, 0.12), color=GREEN, lw=2.2, mutation_scale=12, zorder=7)
    ax.text(0.08, 0.22, r"$\vec{E}$", ha="center", fontsize=11.5, color=GREEN, fontweight="bold")

    ax.text(-1.55, 0.92, r"$+\rho$", fontsize=13, color=RED)
    ax.text(1.38, 0.92, r"$-\rho$", fontsize=13, color=BLUE)
    ax.text(0.05, -1.56, r"$\vec{r}_+ - \vec{r}_- = \vec{d} \Rightarrow \vec{E} = \frac{\rho}{3\epsilon_0}\vec{d}$ (constant)", ha="center", fontsize=11, color=DARK)

    save_fig(fig, "ch2-p2-18")


def make_p2_19():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    ax.set_xlim(-0.2, 4.8)
    ax.set_ylim(-0.2, 2.7)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 180)
    bx = 1.10 + (0.65 + 0.08 * np.cos(2 * t)) * np.cos(t)
    by = 1.25 + (0.62 + 0.06 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([bx, by]), closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.6, alpha=0.7))
    ax.text(0.65, 1.55, r"$\rho(\vec{r}\,')$", fontsize=12, color=RED_DARK)

    src = (1.22, 1.18)
    ax.add_patch(Rectangle((src[0] - 0.08, src[1] - 0.08), 0.16, 0.16, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.4, zorder=4))
    ax.text(src[0] - 0.05, src[1] - 0.28, r"$d\tau'$", fontsize=10.5, color=AMBER)

    P = (3.55, 1.55)
    arrow(ax, src, P, color=BLUE, lw=2.0, mutation_scale=12, zorder=5)
    ax.text(2.35, 1.52, r"$\vec{\mathfrak{r}} = \vec{r} - \vec{r}\,'$", fontsize=12, color=BLUE)

    # Radial rays & curl-free loop around P
    for ang in [-0.35, 0.0, 0.35]:
        arrow(ax, P, (P[0] + 0.62 * np.cos(ang), P[1] + 0.62 * np.sin(ang)), color=BLUE, lw=1.3, mutation_scale=9, alpha=0.7)
    loop = Arc(P, 0.56, 0.56, angle=0, theta1=35, theta2=330, color=GREEN, lw=1.6, ls="--")
    ax.add_patch(loop)
    ax.text(P[0], P[1] - 0.52, r"$\vec{\nabla}\times\left(\frac{\hat{\mathfrak{r}}}{\mathfrak{r}^2}\right)=\mathbf{0}$", ha="center", fontsize=11.5, color=GREEN)

    save_fig(fig, "ch2-p2-19")


def make_p2_20():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: 3D integration path (0,0,0) -> (x0,0,0) -> (x0,y0,0) -> (x0,y0,z0)
    ax = axes[0]
    ax.set_xlim(-0.8, 2.3)
    ax.set_ylim(-0.7, 2.0)
    ax.set_aspect("equal")
    ax.axis("off")

    O = (0.0, 0.0)
    arrow(ax, O, (1.85, 0), color=MUTED, lw=1.2, mutation_scale=10)
    arrow(ax, O, (0, 1.75), color=MUTED, lw=1.2, mutation_scale=10)
    arrow(ax, O, (-0.55, -0.45), color=MUTED, lw=1.2, mutation_scale=10)
    ax.text(1.90, -0.05, r"$y$", fontsize=11.5, color=SLATE)
    ax.text(0.06, 1.70, r"$z$", fontsize=11.5, color=SLATE)
    ax.text(-0.68, -0.58, r"$x$", fontsize=11.5, color=SLATE)

    p1 = (-0.36, -0.30)
    p2 = (1.05, -0.30)
    p3 = (1.05, 1.15)
    arrow(ax, O, p1, color=BLUE, lw=2.0, mutation_scale=11)
    arrow(ax, p1, p2, color=RED, lw=2.0, mutation_scale=11)
    arrow(ax, p2, p3, color=GREEN, lw=2.0, mutation_scale=11)
    ax.scatter([p3[0]], [p3[1]], s=38, color=DARK, zorder=6)
    ax.text(-0.18, -0.45, "I", fontsize=10.5, color=BLUE, fontweight="bold")
    ax.text(0.45, -0.48, "II", fontsize=10.5, color=RED, fontweight="bold")
    ax.text(1.16, 0.45, "III", fontsize=10.5, color=GREEN, fontweight="bold")
    ax.text(p3[0] + 0.08, p3[1] + 0.06, r"$(x_0,y_0,z_0)$", fontsize=10.5, color=DARK)
    ax.text(0.70, 1.55, r"3-step path for $\vec{E}_2$", ha="center", fontsize=10.5, color=DARK)

    # Right: Curl check E1 (impossible) vs E2 (possible) in xy plane (z=0)
    ax = axes[1]
    X, Y = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(-1, 1, 5))
    # For E1 at z=0: (xy, 0), curl_z = -x -> nonzero!
    U1 = X * Y
    V1 = np.zeros_like(X)
    ax.quiver(X, Y, U1, V1, color=RED, scale=5.5, width=0.012, alpha=0.85)
    ax.add_patch(Circle((0.45, 0.0), 0.32, facecolor="none", edgecolor=DARK, lw=1.4, ls="--"))
    ax.text(0.45, -0.58, r"$\vec{\nabla}\times\vec{E}_1 \neq \mathbf{0}$", ha="center", fontsize=10.5, color=RED, bbox=dict(fc="white", ec="none", pad=1.5))
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(r"$\vec{E}_1$ (z=0): Impossible Field", fontsize=10.8, color=RED)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-p2-20")


# -------------------- SECTION 2.3 (2.21 - 2.30) --------------------

def make_p2_21():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.4, 1.9)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.88, facecolor=RED_FILL, edgecolor=RED, lw=1.8, zorder=2))
    arrow(ax, (0, 0), (-0.62, 0.62), color=RED, lw=1.3, mutation_scale=9)
    ax.text(-0.46, 0.24, r"$R$", fontsize=11.5, color=RED)
    arrow(ax, (1.80, 0), (0.88, 0), color=BLUE, lw=2.0, mutation_scale=11, zorder=4)
    arrow(ax, (0.88, 0), (0.36, 0), color=GREEN, lw=2.0, mutation_scale=11, zorder=5)
    ax.scatter([0.36], [0], s=32, color=DARK, zorder=6)
    ax.text(1.45, 0.14, r"from $\infty$", fontsize=10.5, color=BLUE)
    ax.text(0.42, -0.24, r"$r<R$", fontsize=10.5, color=GREEN)
    ax.text(0.15, -1.18, "Two-stage radial integral", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r1 = np.linspace(0, 1, 50)
    r2 = np.linspace(1, 2.5, 80)
    ax.plot(r1, 0.5 * (3 - r1**2), color=GREEN, lw=2.4)
    ax.plot(r2, 1.0 / r2, color=GREEN, lw=2.4)
    ax.axvline(1, color=RED, lw=1.0, ls=":")
    ax.set_xlim(0, 2.55)
    ax.set_ylim(0, 1.75)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([1.0, 1.5])
    ax.set_yticklabels([r"$\frac{q}{4\pi\epsilon_0 R}$", r"$\frac{3q}{8\pi\epsilon_0 R}$"], fontsize=9.5)
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$V(r)$", fontsize=11.5, color=GREEN)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Smooth Potential Profile", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.3)
    save_fig(fig, "ch2-p2-21")


def make_p2_22():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.scatter([0], [0], s=48, color=RED, zorder=6)
    ax.text(0.08, 0.08, r"$+\lambda$", fontsize=11.5, color=RED)
    ax.add_patch(Circle((0, 0), 0.52, facecolor="none", edgecolor=GREEN, lw=1.6, ls="--"))
    ax.add_patch(Circle((0, 0), 1.05, facecolor="none", edgecolor=BLUE, lw=1.5, ls=":"))
    arrow(ax, (0, 0), (0.52, 0), color=GREEN, lw=1.4, mutation_scale=9)
    arrow(ax, (0, 0), (-0.74, 0.74), color=BLUE, lw=1.4, mutation_scale=9)
    ax.text(0.28, -0.18, r"$a$ ($V=0$)", fontsize=10, color=GREEN)
    ax.text(-0.56, 0.34, r"$s$", fontsize=11.5, color=BLUE)
    ax.text(0, -1.28, "Finite reference $s=a$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    s = np.linspace(0.2, 2.5, 120)
    ax.plot(s, -np.log(s), color=GREEN, lw=2.3)
    ax.axhline(0, color=MUTED, lw=0.9)
    ax.scatter([1.0], [0], s=32, color=GREEN, zorder=5)
    ax.set_xlim(0, 2.55)
    ax.set_ylim(-1.1, 1.7)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$a$"], fontsize=11)
    ax.set_yticks([0])
    ax.set_yticklabels(["0"], fontsize=10.5)
    ax.set_xlabel(r"$s$", fontsize=11.5)
    ax.set_ylabel(r"$V(s)$", fontsize=11.5, color=GREEN)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(1.15, 0.95, r"$V = -\frac{\lambda}{2\pi\epsilon_0}\ln(s/a)$", fontsize=10.5, color=GREEN)
    ax.set_title("Logarithmic Potential", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.3)
    save_fig(fig, "ch2-p2-22")


def make_p2_23():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.4, 1.7)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.95, facecolor=RED_FILL, edgecolor=RED, lw=1.7))
    ax.add_patch(Circle((0, 0), 0.45, facecolor="white", edgecolor=RED, lw=1.5))
    ax.text(0.22, 0.10, r"$a$", fontsize=10.5, color=DARK)
    ax.text(-0.62, 0.46, r"$b$", fontsize=10.5, color=DARK)
    arrow(ax, (1.60, 0), (0.95, 0), color=BLUE, lw=1.8, mutation_scale=10)
    arrow(ax, (0.95, 0), (0.45, 0), color=GREEN, lw=1.8, mutation_scale=10)
    arrow(ax, (0.45, 0), (0.0, 0), color=MUTED, lw=1.5, ls="--", mutation_scale=9)
    ax.scatter([0], [0], s=32, color=DARK, zorder=6)
    ax.text(1.22, 0.14, r"$\infty$", fontsize=11, color=BLUE)
    ax.text(0.15, -1.22, r"Integrate $\infty \to b \to a \to 0$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    a, b = 0.5, 1.2
    r1 = np.linspace(0, a, 20)
    r2 = np.linspace(a, b, 60)
    r3 = np.linspace(b, 2.4, 80)
    V0 = np.log(b / a)
    v2 = (b - a) / b - np.log(r2 / b) - a * (1 / r2 - 1 / b)
    v3 = (b - a) / r3
    ax.plot(r1, np.full_like(r1, V0), color=GREEN, lw=2.3)
    ax.plot(r2, v2, color=GREEN, lw=2.3)
    ax.plot(r3, v3, color=GREEN, lw=2.3)
    ax.axvline(a, color=RED, lw=1.0, ls=":")
    ax.axvline(b, color=RED, lw=1.0, ls=":")
    ax.set_xlim(0, 2.45)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([0, a, b])
    ax.set_xticklabels(["0", r"$a$", r"$b$"], fontsize=11)
    ax.set_yticks([V0])
    ax.set_yticklabels([r"$\frac{k}{\epsilon_0}\ln\frac{b}{a}$"], fontsize=9.8)
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$V(r)$", fontsize=11.5, color=GREEN)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Flat Cavity Potential", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.3)
    save_fig(fig, "ch2-p2-23")


def make_p2_24():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.05, facecolor="none", edgecolor=BLUE, lw=2.4))
    ax.add_patch(Circle((0, 0), 0.50, facecolor=RED_FILL, edgecolor=RED, lw=1.8))
    arrow(ax, (0, 0), (0.50, 0), color=GREEN, lw=1.9, mutation_scale=10)
    arrow(ax, (0.50, 0), (1.05, 0), color=BLUE, lw=1.9, mutation_scale=10)
    ax.scatter([0, 1.05], [0, 0], s=28, color=DARK, zorder=6)
    ax.text(-0.14, -0.18, r"$0$", fontsize=11, color=DARK)
    ax.text(0.24, 0.12, r"$a$", fontsize=11, color=GREEN)
    ax.text(0.78, 0.12, r"$b$", fontsize=11, color=BLUE)
    ax.text(0, -1.28, r"Path $s: 0 \to a \to b$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    a, b = 0.6, 1.5
    s1 = np.linspace(0, a, 30)
    s2 = np.linspace(a, b, 60)
    s3 = np.linspace(b, 2.2, 20)
    v1 = -0.25 * (s1 / a)**2
    v2 = -0.25 - 0.5 * np.log(s2 / a)
    v3 = np.full_like(s3, v2[-1])
    ax.plot(s1, v1, color=GREEN, lw=2.3)
    ax.plot(s2, v2, color=GREEN, lw=2.3)
    ax.plot(s3, v3, color=GREEN, lw=2.3)
    ax.axvline(a, color=RED, lw=1.0, ls=":")
    ax.axvline(b, color=BLUE, lw=1.0, ls=":")
    ax.set_xlim(0, 2.25)
    ax.set_ylim(-0.90, 0.12)
    ax.set_xticks([0, a, b])
    ax.set_xticklabels(["0", r"$a$", r"$b$"], fontsize=11)
    ax.set_yticks([0, v2[-1]])
    ax.set_yticklabels(["0", r"$V(b)-V(0)$"], fontsize=9.2)
    ax.set_xlabel(r"$s$", fontsize=11.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Potential Drop in Coax", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.3)
    save_fig(fig, "ch2-p2-24")


def make_p2_25():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.8))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-0.75, 1.75)
        ax.set_aspect("equal")
        ax.axis("off")

    # (1) Two +q charges (and note about -q)
    ax = axes[0]
    ax.plot([-1.25, 1.25], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.plot([0, 0], [0, 1.35], color=MUTED, lw=1.1, ls="--")
    charge_dot(ax, -0.75, 0, "+", r"$+q$", offset=(-0.22, -0.28), radius=0.075)
    charge_dot(ax, 0.75, 0, "+", r"$+q\,(-q)$", offset=(-0.22, -0.28), radius=0.075)
    ax.scatter([0], [1.10], s=32, color=DARK, zorder=6)
    ax.plot([-0.75, 0], [0, 1.10], color=SLATE, lw=1.1, ls="--")
    ax.plot([0.75, 0], [0, 1.10], color=SLATE, lw=1.1, ls="--")
    ax.text(0.08, 1.08, r"$(0,0,z)$", fontsize=10, color=DARK)
    ax.text(0, -0.60, "(1) Two Point Charges", ha="center", fontsize=10.5, color=DARK)

    # (2) Line segment [-L, L]
    ax = axes[1]
    ax.plot([-0.95, 0.95], [0, 0], color=RED, lw=3.2)
    ax.plot([0, 0], [0, 1.35], color=MUTED, lw=1.1, ls="--")
    ax.scatter([0], [1.10], s=32, color=DARK, zorder=6)
    ax.plot([0.45, 0], [0, 1.10], color=SLATE, lw=1.1, ls="--")
    ax.text(-0.98, -0.24, r"$-L$", fontsize=10.5, color=DARK)
    ax.text(0.85, -0.24, r"$+L$", fontsize=10.5, color=DARK)
    ax.text(0.08, 1.08, r"$z$", fontsize=11, color=DARK)
    ax.text(0, -0.60, "(2) Line Charge ($2L$)", ha="center", fontsize=10.5, color=DARK)

    # (3) Disk radius R
    ax = axes[2]
    draw_ellipse_ring(ax, 0, 0, 1.05, 0.30, color=RED, lw=1.8, fill=RED_FILL)
    ax.plot([0, 0], [0, 1.35], color=MUTED, lw=1.1, ls="--")
    ax.scatter([0], [1.10], s=32, color=DARK, zorder=6)
    ax.plot([0, 1.05], [0, 0], color=DARK, lw=1.2)
    ax.plot([0.65, 0], [0, 1.10], color=SLATE, lw=1.1, ls="--")
    ax.text(0.55, -0.18, r"$R$", fontsize=11, color=RED)
    ax.text(0.08, 1.08, r"$z$", fontsize=11, color=DARK)
    ax.text(0, -0.60, "(3) Charged Disk ($R$)", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=0.9)
    save_fig(fig, "ch2-p2-25")


def make_p2_26():
    fig, ax = plt.subplots(figsize=(5.0, 3.3))
    ax.set_xlim(-1.85, 2.05)
    ax.set_ylim(-0.45, 2.15)
    ax.set_aspect("equal")
    ax.axis("off")

    h = 1.45
    # Inverted cone: vertex a at (0, 0), top rim at y = h, radius = h
    ax.add_patch(Polygon([(0, 0), (-h, h), (h, h)], closed=True, facecolor=RED_FILL, edgecolor="none", alpha=0.55, zorder=1))
    ax.plot([-h, 0, h], [h, 0, h], color=RED, lw=2.2, zorder=3)
    draw_ellipse_ring(ax, 0, h, h, 0.28, color=RED, lw=1.8, fill="#fee2e2", alpha=0.5, zorder=2)

    # Axis & labels
    ax.plot([0, 0], [0, h], color=MUTED, lw=1.2, ls="--")
    ax.scatter([0, 0], [0, h], s=36, color=DARK, zorder=6)
    ax.text(-0.16, -0.18, r"$a$", fontsize=12.5, color=DARK, fontweight="bold")
    ax.text(0.08, h + 0.04, r"$b$", fontsize=12.5, color=DARK, fontweight="bold")
    ax.text(-0.16, 0.72, r"$h$", fontsize=11.5, color=SLATE)
    ax.text(0.68, h + 0.08, r"$h$", fontsize=11.5, color=SLATE)

    # Horizontal ring slice at height y0 = 0.85
    y0 = 0.85
    draw_ellipse_ring(ax, 0, y0, y0, 0.16, color=AMBER, lw=2.2, zorder=4)
    ax.plot([y0, 0], [y0, h], color=BLUE, lw=1.5, ls="--", zorder=5)
    ax.text(0.62, 1.12, r"$\bar{\mathfrak{r}}$", fontsize=12, color=BLUE)
    ax.text(0.56, 0.34, r"$\mathfrak{r}$", fontsize=12, color=RED)
    ax.text(y0 + 0.10, y0 - 0.04, r"$d\mathfrak{r}$", fontsize=11, color=AMBER)
    angle_arc(ax, (0, 0), 0.32, 45, 90, label=r"$45^\circ$", label_pos=(0.24, 0.44), fontsize=9.8)

    save_fig(fig, "ch2-p2-26")


def make_p2_27():
    fig, ax = plt.subplots(figsize=(5.6, 3.0))
    ax.set_xlim(-2.2, 2.7)
    ax.set_ylim(-1.25, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")

    L2 = 1.15
    R = 0.72
    rx = 0.20
    # Horizontal cylinder from -L2 to +L2
    ax.add_patch(Rectangle((-L2, -R), 2 * L2, 2 * R, facecolor=RED_FILL, edgecolor="none", alpha=0.65, zorder=1))
    ax.plot([-L2, L2], [R, R], color=RED, lw=1.8, zorder=3)
    ax.plot([-L2, L2], [-R, -R], color=RED, lw=1.8, zorder=3)
    draw_ellipse_ring(ax, -L2, 0, rx, R, color=RED, lw=1.8, fill=RED_FILL, zorder=2)
    draw_ellipse_ring(ax, L2, 0, rx, R, color=RED, lw=1.8, fill="#fecaca", zorder=4)

    # Thin disk slice at x_disk
    xd = 0.35
    draw_ellipse_ring(ax, xd, 0, rx, R, color=AMBER, lw=1.8, fill=AMBER_FILL, alpha=0.75, zorder=3)
    ax.text(xd, R + 0.14, r"disk $dx$", ha="center", fontsize=10.5, color=AMBER)

    # Axis & field point P at z
    Pz = 2.15
    ax.plot([-1.8, 2.45], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.scatter([0, Pz], [0, 0], s=[22, 42], color=[DARK, BLUE], zorder=6)
    ax.text(-0.08, -0.22, r"$0$", fontsize=11, color=DARK)
    ax.text(Pz - 0.10, -0.26, r"$P\,(z)$", fontsize=11.5, color=BLUE)

    double_arrow(ax, (xd, -R - 0.25), (Pz, -R - 0.25), color=GREEN, lw=1.3)
    ax.text(0.5 * (xd + Pz), -R - 0.44, r"$x$", ha="center", fontsize=11.5, color=GREEN)
    double_arrow(ax, (-L2, R + 0.32), (L2, R + 0.32), color=SLATE, lw=1.2)
    ax.text(-0.55, R + 0.42, r"$L$", fontsize=11.5, color=SLATE)
    ax.text(L2 + 0.08, 0.36, r"$R$", fontsize=11.5, color=RED)

    save_fig(fig, "ch2-p2-27")


def make_p2_28():
    fig, ax = plt.subplots(figsize=(5.0, 3.2))
    ax.set_xlim(-1.45, 1.75)
    ax.set_ylim(-1.40, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.15
    z = 0.68
    ax.add_patch(Circle((0, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=1.8, alpha=0.55, zorder=1))
    ax.add_patch(Circle((0, 0), z, facecolor="#fecaca", edgecolor=BLUE, lw=1.4, ls="--", alpha=0.6, zorder=2))
    ax.plot([-1.3, 1.5], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.scatter([0, z], [0, 0], s=[24, 40], color=[DARK, BLUE], zorder=6)
    ax.text(-0.16, -0.18, r"$O$", fontsize=11, color=DARK)
    ax.text(z + 0.06, -0.20, r"$P(z)$", fontsize=11, color=BLUE)

    # Source element at (r', theta')
    rp, th = 0.92, np.deg2rad(58)
    sx, sy = rp * np.cos(th), rp * np.sin(th)
    ax.scatter([sx], [sy], s=32, color=AMBER, zorder=6)
    ax.plot([0, sx], [0, sy], color=DARK, lw=1.4)
    ax.plot([sx, z], [sy, 0], color=GREEN, lw=1.5, ls="--")
    ax.text(0.06, 0.56, r"$r'$", fontsize=12, color=DARK)
    ax.text(0.68, 0.44, r"$\mathfrak{r}$", fontsize=12, color=GREEN)
    angle_arc(ax, (0, 0), 0.25, 0, 58, label=r"$\theta'$", label_pos=(0.30, 0.16), fontsize=10.5)
    ax.text(-0.98, 0.82, r"$R$", fontsize=11.5, color=RED)
    ax.text(0.0, -1.30, r"Split integral at $r' = z$: ($r' < z$ and $r' > z$)", ha="center", fontsize=10.5, color=DARK)

    save_fig(fig, "ch2-p2-28")


def make_p2_29():
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    ax.set_xlim(-0.2, 4.6)
    ax.set_ylim(-0.2, 2.6)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 180)
    bx = 2.0 + (1.35 + 0.12 * np.cos(2 * t) - 0.08 * np.sin(3 * t)) * np.cos(t)
    by = 1.2 + (0.95 + 0.08 * np.sin(2 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([bx, by]), closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.7, alpha=0.65))
    ax.text(0.95, 1.75, r"$\rho(\vec{r}\,')$", fontsize=13, color=RED_DARK)

    P = (2.35, 1.15)
    ax.add_patch(Circle(P, 0.34, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.6, ls="--", zorder=4))
    ax.scatter([P[0]], [P[1]], s=46, color=BLUE, zorder=6)
    ax.text(P[0] + 0.42, P[1] + 0.28, r"$\nabla^2\!\left(\frac{1}{\mathfrak{r}}\right) = -4\pi\delta^3(\vec{r}-\vec{r}\,')$", fontsize=11.5, color=BLUE)
    ax.text(P[0] - 0.12, P[1] - 0.52, r"$\vec{r}\,' = \vec{r}$", fontsize=11, color=AMBER)

    save_fig(fig, "ch2-p2-29")


def make_p2_30():
    fig, axes = plt.subplots(1, 3, figsize=(8.5, 2.8))

    # (1) Sheet & parallel plates
    ax = axes[0]
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.3, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([-1.15, 1.15], [0, 0], color=RED, lw=3.0)
    ax.text(0.92, 0.08, r"$\sigma$", fontsize=11.5, color=RED)
    for xx in [-0.55, 0.0, 0.55]:
        arrow(ax, (xx, 0.06), (xx, 0.72), color=BLUE, lw=1.6, mutation_scale=10)
        arrow(ax, (xx, -0.06), (xx, -0.72), color=BLUE, lw=1.6, mutation_scale=10)
    ax.text(0, 0.85, r"$+\frac{\sigma}{2\epsilon_0}\hat{n}$", ha="center", fontsize=10.5, color=BLUE)
    ax.text(0, -0.95, r"$-\frac{\sigma}{2\epsilon_0}\hat{n}$", ha="center", fontsize=10.5, color=BLUE)
    ax.text(0, -1.22, r"(1) $\Delta E = \sigma/\epsilon_0$", ha="center", fontsize=10.5, color=DARK)

    # (2) Hollow cylinder
    ax = axes[1]
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.3, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Circle((0, 0), 0.65, facecolor="none", edgecolor=RED, lw=2.4))
    for ang in [0.4, 2.1, 3.8, 5.4]:
        arrow(ax, (0.65 * np.cos(ang), 0.65 * np.sin(ang)),
              (1.12 * np.cos(ang), 1.12 * np.sin(ang)), color=BLUE, lw=1.5, mutation_scale=10)
    ax.text(0, 0, r"$E_{\mathrm{in}}=0$", ha="center", va="center", fontsize=10.5, color=DARK)
    ax.text(0.45, -0.30, r"$R,\sigma$", fontsize=10, color=RED)
    ax.text(0, -1.22, r"(2) Hollow Tube", ha="center", fontsize=10.5, color=DARK)

    # (3) Potential kink at r=R
    ax = axes[2]
    r1 = np.linspace(0, 1, 20)
    r2 = np.linspace(1, 2.3, 60)
    ax.plot(r1, np.ones_like(r1), color=GREEN, lw=2.3)
    ax.plot(r2, 1.0 / r2, color=GREEN, lw=2.3)
    ax.axvline(1, color=RED, lw=1.0, ls=":")
    ax.set_xlim(0, 2.35)
    ax.set_ylim(0, 1.30)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=10.5)
    ax.set_yticks([])
    ax.set_xlabel(r"$r$", fontsize=11)
    ax.set_ylabel(r"$V(r)$", fontsize=11, color=GREEN)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(1.08, 1.04, r"kink $-\frac{\sigma}{\epsilon_0}$", fontsize=9.8, color=RED)
    ax.set_title("(3) Shell Potential", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-30")


if __name__ == "__main__":
    funcs = [
        ("ch2-p2-01", make_p2_01), ("ch2-p2-02", make_p2_02), ("ch2-p2-03", make_p2_03),
        ("ch2-p2-04", make_p2_04), ("ch2-p2-05", make_p2_05), ("ch2-p2-06", make_p2_06),
        ("ch2-p2-07", make_p2_07), ("ch2-p2-08", make_p2_08), ("ch2-p2-09", make_p2_09),
        ("ch2-p2-10", make_p2_10), ("ch2-p2-11", make_p2_11), ("ch2-p2-12", make_p2_12),
        ("ch2-p2-13", make_p2_13), ("ch2-p2-14", make_p2_14), ("ch2-p2-15", make_p2_15),
        ("ch2-p2-16", make_p2_16), ("ch2-p2-17", make_p2_17), ("ch2-p2-18", make_p2_18),
        ("ch2-p2-19", make_p2_19), ("ch2-p2-20", make_p2_20), ("ch2-p2-21", make_p2_21),
        ("ch2-p2-22", make_p2_22), ("ch2-p2-23", make_p2_23), ("ch2-p2-24", make_p2_24),
        ("ch2-p2-25", make_p2_25), ("ch2-p2-26", make_p2_26), ("ch2-p2-27", make_p2_27),
        ("ch2-p2-28", make_p2_28), ("ch2-p2-29", make_p2_29), ("ch2-p2-30", make_p2_30),
    ]
    for name, fn in funcs:
        fn()
    names = [n for n, _ in funcs]
    make_contact_sheet(names[:15], "sheet_sec1_2a", ncols=3)
    make_contact_sheet(names[15:], "sheet_sec2b_3", ncols=3)
    print("Generated Chapter 2 diagrams 2.1 - 2.30.")
