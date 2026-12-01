"""Generate Chapter 3 Section 3.4 problem diagrams (Prob. 3.27 - 3.36)."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, Rectangle, Wedge
import ed_diag_utils
from ed_diag_utils import (
    DARK, SLATE, MUTED, LIGHT_SLATE, RED, RED_FILL, RED_DARK,
    BLUE, BLUE_FILL, BLUE_SOFT, GREEN, GREEN_FILL, AMBER, AMBER_FILL,
    PURPLE, PURPLE_FILL, METAL_FILL, save_fig, arrow, double_arrow,
    charge_dot, angle_arc, right_angle, ground_symbol, draw_ellipse_ring,
    make_contact_sheet,
)

ed_diag_utils.OUT_PNG = Path(
    r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview"
)
ed_diag_utils.OUT_PNG.mkdir(parents=True, exist_ok=True)


def make_p3_27():
    fig, ax = plt.subplots(figsize=(5.3, 3.3))
    ax.set_xlim(-1.85, 2.15)
    ax.set_ylim(-1.35, 1.85)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    # Outer shell R/2 < r < R (negative rho), Inner sphere r < R/2 (positive rho)
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, zorder=1))
    ax.add_patch(Circle((0, 0), 0.5 * R, facecolor=RED_FILL, edgecolor=RED, lw=1.6, ls="--", zorder=2))

    arrow(ax, (0, -1.25), (0, 1.72), color=MUTED, lw=1.1, mutation_scale=9, zorder=3)
    ax.text(0.08, 1.65, r"$z$", fontsize=12, color=SLATE)
    ax.scatter([0], [1.45], s=38, color=DARK, zorder=6)
    ax.text(0.10, 1.43, r"$P(0,0,z)\;\;(z\gg R)$", fontsize=10.5, color=DARK)

    ax.text(0, 0, r"$r<R/2$" + "\n" + r"($\rho>0$)", ha="center", va="center", fontsize=8.8, color=RED_DARK, zorder=4)
    ax.text(0, -0.75, r"$R/2<r<R$ ($\rho<0$)", ha="center", va="center", fontsize=9.2, color=BLUE, zorder=4)
    ax.text(1.38, -0.82, r"$\rho \propto \frac{R-2r}{r^2}\sin\theta$", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch3-p3-27")


def make_p3_28():
    fig, ax = plt.subplots(figsize=(5.5, 3.3))
    ax.set_xlim(-1.8, 2.4)
    ax.set_ylim(-1.15, 2.05)
    ax.set_aspect("equal")
    ax.axis("off")

    # 3D axes
    arrow(ax, (0, 0), (0, 1.85), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, 0), (1.95, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, 0), (-1.15, -0.85), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 1.80, r"$z$", fontsize=12, color=SLATE)
    ax.text(2.00, -0.05, r"$y$", fontsize=12, color=SLATE)
    ax.text(-1.26, -0.92, r"$x$", fontsize=12, color=SLATE)

    # Ring in xy-plane (tilted ellipse)
    draw_ellipse_ring(ax, 0, 0, 1.15, 0.42, color=RED, lw=2.8, zorder=3)
    ax.text(-1.55, 0.48, r"Ring ($R, \lambda$)", fontsize=10.5, color=RED_DARK, fontweight="bold")

    # Source point r' on ring and field point r
    rp = (0.85, -0.28)
    r_pt = (1.65, 1.48)
    arrow(ax, (0, 0), rp, color=RED_DARK, lw=1.8, mutation_scale=10, zorder=5)
    ax.text(0.42, -0.12, r"$\vec{r}'$", fontsize=11.5, color=RED_DARK)
    arrow(ax, (0, 0), r_pt, color=BLUE, lw=1.9, mutation_scale=11, zorder=5)
    ax.text(0.66, 0.88, r"$\vec{r}$", fontsize=12.5, color=BLUE)
    ax.plot([rp[0], r_pt[0]], [rp[1], r_pt[1]], color=GREEN, lw=1.4, ls="--", zorder=4)
    ax.text(1.36, 0.56, r"$\mathfrak{r}$", fontsize=12, color=GREEN)

    # Angles theta and alpha
    angle_arc(ax, (0, 0), 0.34, 42, 90, label=r"$\theta$", fontsize=10.5)
    angle_arc(ax, (0, 0), 0.46, -18, 42, label=r"$\alpha$", fontsize=10.5, color=GREEN)
    ax.scatter([r_pt[0]], [r_pt[1]], s=36, color=BLUE, zorder=6)
    ax.text(r_pt[0] + 0.08, r_pt[1] + 0.04, r"$P(r,\theta,\phi)$", fontsize=10.5, color=BLUE)

    save_fig(fig, "ch3-p3-28")


def make_p3_29():
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.set_xlim(-1.8, 1.9)
    ax.set_ylim(-1.45, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-1.6, 0), (1.7, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -1.35), (0, 1.40), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(1.74, -0.05, r"$y$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.35, r"$z$", fontsize=12, color=SLATE)
    ax.text(-0.20, -0.18, r"$O$", fontsize=10.5, color=SLATE)

    a = 0.85
    charge_dot(ax, 0, a, "+", r"$+3q\;(0,0,a)$", offset=(0.14, 0.02), radius=0.095)
    charge_dot(ax, 0, -a, "+", r"$+q\;(0,0,-a)$", offset=(0.14, -0.06), radius=0.085)
    charge_dot(ax, a, 0, "-", r"$-2q\;(0,a,0)$", offset=(-0.15, 0.16), radius=0.09)
    charge_dot(ax, -a, 0, "-", r"$-2q\;(0,-a,0)$", offset=(-0.45, 0.16), radius=0.09)
    save_fig(fig, "ch3-p3-29")


def make_p3_30():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-1.9, 2.55)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.92
    ax.add_patch(Wedge((0, 0), R, 0, 180, facecolor=RED_FILL, edgecolor=RED, lw=1.8, zorder=2))
    ax.add_patch(Wedge((0, 0), R, 180, 360, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, zorder=2))
    arrow(ax, (0, -0.55), (0, 0.65), color=DARK, lw=2.4, mutation_scale=12, zorder=5)
    ax.text(1.75, 0.45, r"$\vec{p} = \frac{4\pi R^3 k}{3}\hat{z}$", ha="center", fontsize=11.0, color=DARK, fontweight="bold")
    arrow(ax, (1.12, 0.42), (0.08, 0.35), color=DARK, lw=1.1, mutation_scale=8, zorder=6)
    ax.text(-0.55, 0.56, r"$+$", fontsize=11, color=RED, fontweight="bold")
    ax.text(-0.55, -0.56, r"$-$", fontsize=12, color=BLUE, fontweight="bold")

    # Pure dipole field lines outside
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.25, R + 0.06), (sgn * 0.25, -R - 0.06), color=BLUE, lw=1.4, mutation_scale=10, rad=sgn * 1.15)
    ax.text(0.25, -1.28, r"$\sigma(\theta)=k\cos\theta \;\Rightarrow\;$ Pure dipole outside ($r>R$)", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-30")


def make_p3_31():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-1.6, 2.6)
    ax.set_ylim(-1.4, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (0, -1.02), (0, 1.40), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (-1.1, 0), (2.2, 0), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(0.08, 1.35, r"$z$", fontsize=12, color=SLATE)

    hd = 0.55
    charge_dot(ax, 0, hd, "+", r"$+q\;(d/2)$", offset=(-0.92, 0.02), radius=0.085)
    charge_dot(ax, 0, -hd, "-", r"$-q\;(-d/2)$", offset=(-0.98, -0.10), radius=0.085)

    P = (1.72, 1.05)
    ax.scatter([P[0]], [P[1]], s=38, color=DARK, zorder=6)
    ax.text(P[0] + 0.08, P[1] + 0.05, r"$P(r,\theta)$", fontsize=11, color=DARK)
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3)
    ax.plot([0, P[0]], [hd, P[1]], color=RED, lw=1.4, ls="--")
    ax.plot([0, P[0]], [-hd, P[1]], color=BLUE, lw=1.4, ls="--")

    ax.text(0.85, 0.92, r"$\mathfrak{r}_+$", fontsize=11.5, color=RED)
    ax.text(0.75, 0.52, r"$r$", fontsize=11.5, color=DARK)
    ax.text(1.05, 0.16, r"$\mathfrak{r}_-$", fontsize=11.5, color=BLUE)
    angle_arc(ax, (0, 0), 0.30, 31, 90, label=r"$\theta$", fontsize=10.5)
    ax.text(0.55, -1.25, r"Expand $1/\mathfrak{r}_+ - 1/\mathfrak{r}_-$ to $(d/r)^3$", ha="center", fontsize=10.5, color=SLATE)
    save_fig(fig, "ch3-p3-31")


def make_p3_32():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.7))
    for ax in axes:
        ax.set_xlim(-1.1, 1.4)
        ax.set_ylim(-1.1, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")
        arrow(ax, (-0.85, 0), (1.15, 0), color=MUTED, lw=1.0, mutation_scale=8)
        arrow(ax, (0, -0.55), (0, 1.15), color=MUTED, lw=1.0, mutation_scale=8)
        ax.text(1.18, -0.04, r"$y$", fontsize=10.5, color=SLATE)
        ax.text(0.06, 1.10, r"$z$", fontsize=10.5, color=SLATE)

    a = 0.72
    # (a) 3q at (0,0,a), -q at O
    ax = axes[0]
    charge_dot(ax, 0, a, "+", r"$3q$", offset=(0.12, 0.0), radius=0.085)
    charge_dot(ax, 0, 0, "-", r"$-q$", offset=(0.12, -0.22), radius=0.08)
    ax.text(-0.22, 0.5 * a, r"$a$", fontsize=10.5, color=DARK)
    ax.text(0.15, -0.92, "(a) $3q$ at $z=a$", ha="center", fontsize=10.8, color=DARK)

    # (b) -q at (0,0,a), 3q at O
    ax = axes[1]
    charge_dot(ax, 0, a, "-", r"$-q$", offset=(0.12, 0.0), radius=0.08)
    charge_dot(ax, 0, 0, "+", r"$3q$", offset=(0.12, -0.22), radius=0.085)
    ax.text(-0.22, 0.5 * a, r"$a$", fontsize=10.5, color=DARK)
    ax.text(0.15, -0.92, "(b) $-q$ at $z=a$", ha="center", fontsize=10.8, color=DARK)

    # (c) 3q at (0,a,0), -q at O
    ax = axes[2]
    charge_dot(ax, a, 0, "+", r"$3q$", offset=(0.0, 0.14), radius=0.085)
    charge_dot(ax, 0, 0, "-", r"$-q$", offset=(-0.34, -0.24), radius=0.08)
    ax.text(0.5 * a, -0.20, r"$a$", fontsize=10.5, color=DARK)
    ax.text(0.15, -0.92, "(c) $3q$ at $y=a$", ha="center", fontsize=10.8, color=DARK)

    fig.tight_layout(w_pad=0.8)
    save_fig(fig, "ch3-p3-32")


def make_p3_33():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.15, 2.35)
    ax.set_ylim(-0.85, 1.85)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-0.85, 0), (2.15, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -0.72), (0, 1.72), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(2.18, -0.05, r"$x$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.65, r"$z$", fontsize=12, color=SLATE)

    # Ideal dipole p = p z-hat at origin
    arrow(ax, (0, -0.18), (0, 0.34), color=RED, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(-0.36, 0.10, r"$\vec{p}$", fontsize=13, color=RED, fontweight="bold")

    a = 1.25
    # Point 1: (a, 0, 0)
    charge_dot(ax, a, 0, "+", r"$q\;(a,0,0)$", offset=(0.12, 0.08), radius=0.08)
    arrow(ax, (a, 0), (a, -0.58), color=BLUE, lw=2.0, mutation_scale=11)
    ax.text(a + 0.10, -0.42, r"$\vec{F}_1 = -\frac{pq}{4\pi\epsilon_0 a^3}\hat{z}$", fontsize=10, color=BLUE)

    # Point 2: (0, 0, a)
    charge_dot(ax, 0, a, "+", r"$q\;(0,0,a)$", offset=(0.14, -0.05), radius=0.08)
    arrow(ax, (0, a), (0, a + 0.45), color=BLUE, lw=2.0, mutation_scale=11)
    ax.text(0.14, a + 0.25, r"$\vec{F}_2 = \frac{pq}{2\pi\epsilon_0 a^3}\hat{z}$", fontsize=10, color=BLUE)

    # Path from (a,0,0) to (0,0,a)
    arrow(ax, (a - 0.06, 0.08), (0.08, a - 0.06), color=GREEN, lw=1.6, ls="--", mutation_scale=10, rad=0.35)
    ax.text(0.92, 0.92, r"$W = \frac{pq}{4\pi\epsilon_0 a^2}$", fontsize=10.5, color=GREEN)
    save_fig(fig, "ch3-p3-33")


def make_p3_34():
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.set_xlim(-1.85, 1.95)
    ax.set_ylim(-1.15, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-1.65, 0), (1.75, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -0.75), (0, 1.45), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(1.78, -0.04, r"$y$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.38, r"$z$", fontsize=12, color=SLATE)
    ax.text(-0.20, -0.18, r"$O$", fontsize=10.5, color=SLATE)

    a = 0.88
    charge_dot(ax, 0, a, "+", r"$+q\;(0,0,a)$", offset=(0.14, 0.02), radius=0.09)
    charge_dot(ax, a, 0, "-", r"$-q\;(0,a,0)$", offset=(-0.15, 0.16), radius=0.09)
    charge_dot(ax, -a, 0, "-", r"$-q\;(0,-a,0)$", offset=(-0.48, 0.16), radius=0.09)
    ax.text(0, -0.95, r"$Q = -q,\qquad \vec{p} = qa\hat{z}$", ha="center", fontsize=11, color=DARK)
    save_fig(fig, "ch3-p3-34")


def make_p3_35():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.85, 2.2)
    ax.set_ylim(-1.40, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Wedge((0, 0), R, 0, 180, facecolor=RED_FILL, edgecolor=RED, lw=1.9, zorder=2))
    ax.add_patch(Wedge((0, 0), R, 180, 360, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.9, zorder=2))
    arrow(ax, (0, -1.25), (0, 1.40), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 1.34, r"$z$", fontsize=12, color=SLATE)

    ax.text(-0.18, 0.52, r"$+\rho_0$", ha="center", va="center", fontsize=12.0, color=RED_DARK, fontweight="bold")
    ax.text(0, -0.48, r"$-\rho_0$", ha="center", va="center", fontsize=12.5, color=BLUE, fontweight="bold")
    arrow(ax, (0, 0), (-R * np.cos(np.deg2rad(28)), R * np.sin(np.deg2rad(28))), color=DARK, lw=1.2, mutation_scale=9)
    ax.text(-0.62, 0.28, r"$R$", fontsize=11, color=DARK)

    # Far field point P(r, theta)
    P = (1.65, 1.10)
    ax.scatter([P[0]], [P[1]], s=36, color=DARK, zorder=6)
    ax.plot([0, P[0]], [0, P[1]], color=SLATE, lw=1.2, ls="--")
    ax.text(P[0] + 0.08, P[1] + 0.04, r"$P(r,\theta)$" + "\n" + r"($r \gg R$)", fontsize=10, color=DARK)
    angle_arc(ax, (0, 0), 0.34, 34, 90, label=r"$\theta$", fontsize=10.5)
    save_fig(fig, "ch3-p3-35")


def make_p3_36():
    fig, ax = plt.subplots(figsize=(5.5, 3.3))
    ax.set_xlim(-1.0, 2.75)
    ax.set_ylim(-0.95, 1.95)
    ax.set_aspect("equal")
    ax.axis("off")

    # Origin and z-axis
    arrow(ax, (0, -0.5), (0, 1.78), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(-0.18, 1.72, r"$z$", fontsize=12, color=SLATE)
    ax.scatter([0], [0], s=30, color=DARK, zorder=5)
    arrow(ax, (0, 0), (0, 0.65), color=RED, lw=2.5, mutation_scale=12, zorder=6)
    ax.text(-0.26, 0.34, r"$\vec{p}$", fontsize=13, color=RED, fontweight="bold")

    # Field point at (r, theta)
    th = np.deg2rad(52)
    P = (1.45 * np.sin(th), 1.45 * np.cos(th))
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3, ls="--")
    ax.scatter([P[0]], [P[1]], s=34, color=DARK, zorder=6)
    angle_arc(ax, (0, 0), 0.36, 38, 90, label=r"$\theta$", fontsize=11)

    # Basis vectors r-hat and theta-hat at P
    r_hat = np.array([np.sin(th), np.cos(th)])
    th_hat = np.array([np.cos(th), -np.sin(th)])
    arrow(ax, P, P + 0.72 * r_hat, color=BLUE, lw=2.0, mutation_scale=11)
    arrow(ax, P, P + 0.72 * th_hat, color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(P[0] + 0.76 * r_hat[0], P[1] + 0.76 * r_hat[1] + 0.04, r"$\hat{r}$", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(P[0] + 0.76 * th_hat[0] + 0.06, P[1] + 0.76 * th_hat[1] - 0.06, r"$\hat{\theta}$", fontsize=12, color=GREEN, fontweight="bold")

    # Translated p at P and its projections
    arrow(ax, P, (P[0], P[1] + 0.85), color=RED, lw=2.2, mutation_scale=11, zorder=6)
    ax.text(P[0] - 0.14, P[1] + 0.82, r"$\vec{p}$", fontsize=12.5, color=RED)
    angle_arc(ax, P, 0.30, 38, 90, label=r"$\theta$", fontsize=10, color=SLATE)
    ax.text(0.85, -0.78, r"$\vec{p} = (\vec{p}\cdot\hat{r})\hat{r} + (\vec{p}\cdot\hat{\theta})\hat{\theta} = p\cos\theta\,\hat{r} - p\sin\theta\,\hat{\theta}$", ha="center", fontsize=10.5, color=DARK)

    save_fig(fig, "ch3-p3-36")


if __name__ == "__main__":
    names = [f"ch3-p3-{i:02d}" for i in range(27, 37)]
    make_p3_27()
    make_p3_28()
    make_p3_29()
    make_p3_30()
    make_p3_31()
    make_p3_32()
    make_p3_33()
    make_p3_34()
    make_p3_35()
    make_p3_36()
    make_contact_sheet(names, "sheet_ch3_sec4", ncols=4)
    print("Generated Chapter 3 Section 3.4 diagrams.")
