"""Generate Chapter 3 Section 3.5 review problem diagrams (Prob. 3.37 - 3.58)."""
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


def make_p3_37():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.85, 2.15)
    ax.set_ylim(-1.62, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.05, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, zorder=1))
    ax.add_patch(Circle((0, 0), 1.24, facecolor="none", edgecolor=GREEN, lw=1.3, ls="--", zorder=2))
    ax.scatter([0], [0], s=36, color=DARK, zorder=5)
    ax.text(-0.18, -0.18, r"$P$", fontsize=12, color=DARK, fontweight="bold")

    arrow(ax, (0, 0), (0.74, 0.74), color=DARK, lw=1.3, mutation_scale=9)
    ax.text(0.45, 0.25, r"$R$", fontsize=11.5, color=DARK)
    arrow(ax, (0.74, 0.74), (1.08, 1.08), color=BLUE, lw=1.7, mutation_scale=10)
    ax.text(1.12, 1.08, r"$\nabla V\cdot d\mathbf{a}$", fontsize=11, color=BLUE)

    ax.text(0, -0.55, r"$\nabla^2 V = 0$ in $\mathcal{V}(R)$", ha="center", fontsize=11, color=DARK)
    ax.text(0, -1.46, r"$\frac{dV_{\mathrm{ave}}}{dR} = \frac{1}{4\pi R^2}\int_{\mathcal{V}(R)}\nabla^2 V\,d\tau = 0$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-37")


def make_p3_38():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-2.2, 2.3)
    ax.set_ylim(-1.35, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.fill_between([-2.0, 2.0], [-0.14, -0.14], [0, 0], color=METAL_FILL, alpha=0.85, zorder=1)
    ax.plot([-2.0, 2.0], [0, 0], color=DARK, lw=2.0, zorder=2)
    ground_symbol(ax, -1.72, 0.0, stem=0.26)
    ax.text(1.98, 0.14, r"$z = 0\;(V=0)$", ha="right", fontsize=10.2, color=DARK)

    d = 1.05
    charge_dot(ax, 0, d, "+", r"$q\;(0,0,d)$", offset=(0.14, 0.02), radius=0.09)
    ax.plot([0, 0], [0, d], color=MUTED, lw=1.1, ls=":")
    ax.text(-0.18, 0.52, r"$d$", fontsize=11, color=SLATE)

    # Point (x, y, 0-) inside conductor just below surface
    px = 1.10
    ax.plot([0, px], [d, -0.10], color=RED, lw=1.3, ls="--")
    ax.text(0.68, 0.56, r"$\mathfrak{r}$", fontsize=11.5, color=RED)
    ax.scatter([px], [-0.10], s=30, color=DARK, zorder=6)
    ax.text(px + 0.10, -0.14, r"$(x,y,0^-)$", fontsize=10.2, color=DARK)

    # Canceling z-components E_q,z (down) and E_sigma,z (up)
    arrow(ax, (px, -0.16), (px, -0.82), color=RED, lw=1.9, mutation_scale=11)
    ax.text(px + 0.08, -0.68, r"$E_{q,z} < 0$", fontsize=10.5, color=RED)
    arrow(ax, (px - 0.14, -0.82), (px - 0.14, -0.16), color=BLUE, lw=1.9, mutation_scale=11)
    ax.text(px - 0.22, -0.58, r"$E_{\sigma,z} = -\frac{\sigma}{2\epsilon_0}$", ha="right", fontsize=10.5, color=BLUE)
    ax.text(-0.55, -1.18, r"Inside conductor ($z=0^-$): $E_{q,z} + E_{\sigma,z} = 0$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-38")


def make_p3_39():
    fig, ax = plt.subplots(figsize=(6.0, 2.7))
    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-0.85, 1.32)
    ax.set_aspect("equal")
    ax.axis("off")

    # Parallel grounded plates at x=0 and x=a (scale a=1.0)
    a = 1.0
    ax.plot([0, 0], [-0.55, 0.72], color=DARK, lw=2.8, zorder=3)
    ax.plot([a, a], [-0.55, 0.72], color=DARK, lw=2.8, zorder=3)
    ground_symbol(ax, 0, -0.55, stem=0.20)
    ground_symbol(ax, a, -0.55, stem=0.20)
    ax.text(0, 0.82, r"$0$", ha="center", fontsize=10.5, color=DARK)
    ax.text(a, 0.82, r"$a$", ha="center", fontsize=10.5, color=DARK)

    # Axis line
    ax.plot([-2.9, 2.9], [0.10, 0.10], color=MUTED, lw=1.0, ls=":")
    x = 0.36
    # Real charge +q
    charge_dot(ax, x, 0.10, "+", r"$+q$", offset=(-0.12, 0.22), radius=0.085, color=RED)

    # Image lattice
    images = [
        (-x, "-", r"$-q$"),
        (2 * a - x, "-", r"$-q$"),
        (-2 * a + x, "+", r"$+q$"),
        (2 * a + x, "+", r"$+q$"),
        (-2 * a - x, "-", r"$-q$"),
    ]
    for xi, sgn, lbl in images:
        if -2.7 <= xi <= 2.7:
            col = BLUE if sgn == "-" else GREEN
            charge_dot(ax, xi, 0.10, sgn, lbl, offset=(-0.12, 0.22), radius=0.075, color=col, fontsize=10)

    ax.text(-2.95, 0.10, r"$\cdots$", va="center", fontsize=14, color=SLATE)
    ax.text(2.82, 0.10, r"$\cdots$", va="center", fontsize=14, color=SLATE)
    ax.text(0.5 * a, -0.24, r"$x$", ha="center", fontsize=10.5, color=RED)
    ax.text(0.0, 1.15, "Infinite Lattice of Image Charges", ha="center", fontsize=11, fontweight="bold", color=DARK)
    save_fig(fig, "ch3-p3-39")


def make_p3_40():
    fig, ax = plt.subplots(figsize=(5.8, 3.1))
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.95
    a = 1.95
    b = R ** 2 / a
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, alpha=0.8, zorder=2))
    ax.plot([-2.4, 2.4], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.text(0, 0.35, r"Neutral cylinder ($R$)", ha="center", fontsize=9.8, color=DARK)

    # Real line charges +lambda at (a,0) and -lambda at (a, pi)
    charge_dot(ax, a, 0, "+", r"$+\lambda\;(a,0)$", offset=(-0.15, 0.18), radius=0.085, color=RED)
    charge_dot(ax, -a, 0, "-", r"$-\lambda\;(a,\pi)$", offset=(-0.45, 0.18), radius=0.085, color=BLUE)

    # Image line charges -lambda at (b,0) and +lambda at (b, pi)
    charge_dot(ax, b, 0, "-", r"$-\lambda$", offset=(-0.08, -0.32), radius=0.075, color=GREEN)
    charge_dot(ax, -b, 0, "+", r"$+\lambda$", offset=(-0.16, -0.32), radius=0.075, color=GREEN)
    ax.text(0, -1.16, r"Images inside at $b = R^2/a$ ($\Sigma\lambda_{\mathrm{img}} = 0$)", ha="center", fontsize=10.5, color=GREEN)
    save_fig(fig, "ch3-p3-40")


def make_p3_41():
    fig, ax = plt.subplots(figsize=(5.8, 3.2))
    ax.set_xlim(-1.6, 3.3)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.95
    r0 = 1.618 * R
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.0, alpha=0.85, zorder=2))
    ax.text(-0.22, 0.34, r"$\mathrm{C}_{60}^-$" + "\n" + r"$R=3.5\,\mathrm{\AA}$", ha="center", fontsize=9.8, color=BLUE, fontweight="bold")
    ax.plot([-1.35, 3.1], [0, 0], color=MUTED, lw=1.0, ls=":")

    # Images q'' at center, q' at b
    b = R ** 2 / r0
    charge_dot(ax, 0, 0, "-", r"$q''$", offset=(-0.34, -0.22), radius=0.075, color=GREEN)
    charge_dot(ax, b, 0, "+", r"$q'$", offset=(-0.05, 0.16), radius=0.07, color=RED)

    # Equilibrium point r0 and approaching 2nd electron
    ax.scatter([r0], [0], s=42, color=DARK, zorder=6)
    ax.text(r0, 0.18, r"$r_0 = \frac{1+\sqrt{5}}{2}R$" + "\n" + r"($F=0$)", ha="center", fontsize=9.8, color=DARK)
    charge_dot(ax, 2.65, 0, "-", r"$e^-$", offset=(0.10, 0.12), radius=0.09, color=BLUE)
    arrow(ax, (2.52, 0.0), (2.05, 0.0), color=BLUE, lw=1.8, mutation_scale=11)
    ax.text(2.30, -0.24, r"from $\infty$", ha="center", fontsize=9.8, color=BLUE)
    ax.text(0.85, -1.22, r"$W \approx 2.06\;\mathrm{eV}$ to reach $r_0 \approx 5.66\,\mathrm{\AA}$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-41")


def make_p3_42():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.7))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-0.45, 1.65)
        ax.set_aspect("equal")
        ax.axis("off")

    b, a = 1.0, 1.15
    # Panel 1: Full problem V
    ax = axes[0]
    ax.add_patch(Rectangle((-b, 0), 2 * b, a, facecolor=BLUE_SOFT, edgecolor="none", alpha=0.6))
    ax.plot([-b, b], [0, 0], color=DARK, lw=2.2)
    ax.plot([-b, b], [a, a], color=GREEN, lw=3.2)
    ax.plot([-b, -b], [0, a], color=RED, lw=3.2)
    ax.plot([b, b], [0, a], color=RED, lw=3.2)
    ax.text(0, a + 0.14, r"$V_1$", ha="center", fontsize=10.5, color=GREEN, fontweight="bold")
    ax.text(-b - 0.10, 0.5 * a, r"$V_0$", ha="right", va="center", fontsize=10.5, color=RED, fontweight="bold")
    ax.text(b + 0.10, 0.5 * a, r"$V_0$", ha="left", va="center", fontsize=10.5, color=RED, fontweight="bold")
    ax.text(0, -0.24, r"$0$", ha="center", fontsize=10, color=DARK)
    ax.text(0, 0.5 * a, r"$V$", ha="center", va="center", fontsize=12.5, color=DARK, fontweight="bold")
    ax.text(1.36, 0.5 * a, r"$=$", ha="center", va="center", fontsize=16, color=DARK)

    # Panel 2: V^(1)
    ax = axes[1]
    ax.add_patch(Rectangle((-b, 0), 2 * b, a, facecolor=RED_FILL, edgecolor="none", alpha=0.45))
    ax.plot([-b, b], [0, 0], color=DARK, lw=2.2)
    ax.plot([-b, b], [a, a], color=DARK, lw=2.2)
    ax.plot([-b, -b], [0, a], color=RED, lw=3.2)
    ax.plot([b, b], [0, a], color=RED, lw=3.2)
    ax.text(0, a + 0.14, r"$0$", ha="center", fontsize=10, color=DARK)
    ax.text(-b - 0.10, 0.5 * a, r"$V_0$", ha="right", va="center", fontsize=10.5, color=RED)
    ax.text(b + 0.10, 0.5 * a, r"$V_0$", ha="left", va="center", fontsize=10.5, color=RED)
    ax.text(0, -0.24, r"$0$", ha="center", fontsize=10, color=DARK)
    ax.text(0, 0.5 * a, r"$V^{(1)}$", ha="center", va="center", fontsize=11.5, color=RED_DARK)
    ax.text(1.36, 0.5 * a, r"$+$", ha="center", va="center", fontsize=16, color=DARK)

    # Panel 3: V^(2)
    ax = axes[2]
    ax.add_patch(Rectangle((-b, 0), 2 * b, a, facecolor=GREEN_FILL, edgecolor="none", alpha=0.5))
    ax.plot([-b, b], [0, 0], color=DARK, lw=2.2)
    ax.plot([-b, -b], [0, a], color=DARK, lw=2.2)
    ax.plot([b, b], [0, a], color=DARK, lw=2.2)
    ax.plot([-b, b], [a, a], color=GREEN, lw=3.2)
    ax.text(0, a + 0.14, r"$V_1$", ha="center", fontsize=10.5, color=GREEN, fontweight="bold")
    ax.text(-b - 0.10, 0.5 * a, r"$0$", ha="right", va="center", fontsize=10, color=DARK)
    ax.text(b + 0.10, 0.5 * a, r"$0$", ha="left", va="center", fontsize=10, color=DARK)
    ax.text(0, -0.24, r"$0$", ha="center", fontsize=10, color=DARK)
    ax.text(0, 0.5 * a, r"$V^{(2)}$", ha="center", va="center", fontsize=11.5, color=GREEN)

    fig.tight_layout(w_pad=0.6)
    save_fig(fig, "ch3-p3-42")


def make_p3_43():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.85, 2.05)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    a, b = 0.56, 1.12
    # Outer shell r=b with sigma = k cos theta
    ax.add_patch(Wedge((0, 0), b, 0, 180, facecolor=RED_FILL, edgecolor=RED, lw=2.0, alpha=0.55, zorder=1))
    ax.add_patch(Wedge((0, 0), b, 180, 360, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.0, alpha=0.55, zorder=1))
    # Inner conductor r=a at V0
    ax.add_patch(Circle((0, 0), a, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=3))
    ax.text(0, 0, r"$a$" + "\n" + r"$V_0$", ha="center", va="center", fontsize=10.5, color=DARK, fontweight="bold", zorder=4)

    arrow(ax, (0, -1.28), (0, 1.38), color=MUTED, lw=1.0, mutation_scale=8, zorder=2)
    ax.text(0.08, 1.32, r"$z$", fontsize=11.5, color=SLATE)
    arrow(ax, (0, 0), (b * 0.707, b * 0.707), color=DARK, lw=1.2, mutation_scale=9, zorder=4)
    ax.text(0.68, 0.56, r"$b$", fontsize=11.5, color=DARK)
    ax.text(-1.28, 1.05, r"$\sigma(\theta)=k\cos\theta$", ha="center", fontsize=10.5, color=RED_DARK)
    ax.text(1.42, -0.95, r"$a < r < b$" + "\n" + r"vs $r > b$", ha="center", fontsize=10.2, color=SLATE)
    save_fig(fig, "ch3-p3-43")


def make_p3_44():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.4, 2.5)
    ax.set_ylim(-1.35, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (0, -1.25), (0, 1.45), color=MUTED, lw=1.0, mutation_scale=8)
    arrow(ax, (-0.9, 0), (2.2, 0), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(0.08, 1.38, r"$z$", fontsize=11.5, color=SLATE)

    a = 0.85
    ax.plot([0, 0], [-a, a], color=RED, lw=4.2, zorder=3)
    ax.text(-0.16, a, r"$+a$", ha="right", fontsize=10.5, color=DARK)
    ax.text(-0.16, -a, r"$-a$", ha="right", fontsize=10.5, color=DARK)
    ax.text(-0.22, 0.14, r"$+Q$", ha="right", fontsize=11, color=RED_DARK, fontweight="bold")

    # Symmetric elements +z' and -z'
    zp = 0.52
    ax.scatter([0, 0], [zp, -zp], s=32, color=AMBER, zorder=5)
    ax.text(-0.16, zp, r"$+z'$", ha="right", fontsize=10, color=AMBER)
    ax.text(-0.16, -zp, r"$-z'$", ha="right", fontsize=10, color=AMBER)

    P = (1.65, 1.15)
    ax.scatter([P[0]], [P[1]], s=36, color=DARK, zorder=6)
    ax.text(P[0] + 0.08, P[1] + 0.04, r"$P(r,\theta)\;(r>a)$", fontsize=10.5, color=DARK)
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3)
    ax.plot([0, P[0]], [zp, P[1]], color=BLUE, lw=1.2, ls="--")
    ax.plot([0, P[0]], [-zp, P[1]], color=GREEN, lw=1.2, ls="--")
    angle_arc(ax, (0, 0), 0.30, 35, 90, label=r"$\theta$", fontsize=10.5)
    ax.text(0.85, -1.16, r"Odd-$n$ cancel, even-$n$ double: $n = 0, 2, 4, \dots$", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch3-p3-44")


def make_p3_45():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.85, 1.95)
    ax.set_ylim(-1.45, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Wedge((0, 0), R, 0, 180, facecolor=RED_FILL, edgecolor=RED, lw=2.2, zorder=2))
    ax.add_patch(Wedge((0, 0), R, 180, 360, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.2, zorder=2))
    arrow(ax, (-1.45, 0), (1.55, 0), color=MUTED, lw=1.0, mutation_scale=8)
    arrow(ax, (0, -1.30), (0, 1.40), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(1.58, -0.04, r"$x$", fontsize=11.5, color=SLATE)
    ax.text(0.08, 1.35, r"$y$", fontsize=11.5, color=SLATE)

    ax.text(0, 0.50, r"$+\sigma_0$" + "\n" + r"($0<\phi<\pi$)", ha="center", va="center", fontsize=11, color=RED_DARK, fontweight="bold")
    ax.text(0, -0.50, r"$-\sigma_0$" + "\n" + r"($\pi<\phi<2\pi$)", ha="center", va="center", fontsize=11, color=BLUE, fontweight="bold")
    arrow(ax, (0, 0), (R * np.cos(np.deg2rad(35)), R * np.sin(np.deg2rad(35))), color=DARK, lw=1.2, mutation_scale=9)
    ax.text(0.55, 0.25, r"$R$", fontsize=11, color=DARK)
    save_fig(fig, "ch3-p3-45")


def make_p3_46():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.6))
    z = np.linspace(-1, 1, 200)
    specs = [
        (np.cos(0.5 * np.pi * z), RED, r"(a) $\cos(\pi z/2a)$", r"Monopole ($1/r$)"),
        (np.sin(np.pi * z), BLUE, r"(b) $\sin(\pi z/a)$", r"Dipole ($1/r^2$)"),
        (np.cos(np.pi * z), GREEN, r"(c) $\cos(\pi z/a)$", r"Quadrupole ($1/r^3$)"),
    ]
    for ax, (y, col, ttl, sub) in zip(axes, specs):
        ax.axhline(0, color=MUTED, lw=0.9)
        ax.axvline(0, color=MUTED, lw=0.8, ls=":")
        ax.fill_between(z, 0, y, where=(y >= 0), color=RED_FILL, alpha=0.6)
        ax.fill_between(z, 0, y, where=(y < 0), color=BLUE_FILL, alpha=0.6)
        ax.plot(z, y, color=col, lw=2.2)
        ax.set_xlim(-1.08, 1.08)
        ax.set_ylim(-1.25, 1.30)
        ax.set_xticks([-1, 0, 1])
        ax.set_xticklabels([r"$-a$", "0", r"$+a$"], fontsize=9.5)
        ax.set_yticks([-1, 0, 1])
        ax.set_title(ttl + "\n" + sub, fontsize=10, color=DARK, pad=5)
        ax.tick_params(labelsize=8.5, colors=SLATE)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-p3-46")


def make_p3_47():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: point charge q at r inside sphere R
    ax = axes[0]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Circle((0, 0), 1.05, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8))
    ax.scatter([0], [0], s=26, color=DARK)
    ax.text(-0.16, -0.16, r"$O$", fontsize=10.5, color=DARK)
    rq = (0.44, 0.32)
    charge_dot(ax, *rq, "+", r"$q$ at $\mathbf{r}$", offset=(-0.55, 0.14), radius=0.085)
    arrow(ax, (0, 0), rq, color=DARK, lw=1.4, mutation_scale=9)
    # Volume element dtau'
    ax.scatter([-0.55], [-0.45], s=32, color=AMBER, zorder=5)
    ax.text(-0.78, -0.68, r"$d\tau'$", fontsize=11, color=AMBER, fontweight="bold")
    ax.plot([rq[0], -0.55], [rq[1], -0.45], color=GREEN, lw=1.3, ls="--")
    ax.text(-0.08, -0.25, r"$\boldsymbol{\mathfrak{r}}$", fontsize=11.5, color=GREEN)
    ax.text(0, -1.32, r"$\mathbf{E}_{\mathrm{ave}}$ of $q$ over sphere", ha="center", fontsize=10.5, color=DARK)

    # Right: uniform sphere rho = -q/(4/3 pi R^3) evaluated at r
    ax = axes[1]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Circle((0, 0), 1.05, facecolor=RED_FILL, edgecolor=RED, lw=1.8, alpha=0.65))
    ax.scatter([0], [0], s=26, color=DARK)
    ax.scatter([rq[0]], [rq[1]], s=38, color=DARK, zorder=5)
    ax.text(rq[0] + 0.08, rq[1] + 0.08, r"$\mathbf{r}$", fontsize=11.5, color=DARK)
    arrow(ax, rq, (0.08, 0.06), color=BLUE, lw=2.2, mutation_scale=12)
    ax.text(-0.02, 0.65, r"$\rho = -\frac{q}{\frac{4}{3}\pi R^3}$", ha="center", fontsize=10.5, color=RED_DARK)
    ax.text(0, -1.32, r"$\mathbf{E}_\rho(\mathbf{r}) = -\frac{\mathbf{p}}{4\pi\epsilon_0 R^3}$", ha="center", fontsize=10.8, color=BLUE)

    fig.tight_layout(w_pad=1.1)
    save_fig(fig, "ch3-p3-47")


def make_p3_48():
    fig, ax = plt.subplots(figsize=(5.7, 3.2))
    ax.set_xlim(-1.55, 2.55)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.12, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, zorder=1))
    ax.add_patch(Circle((0, 0), 0.34, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.8, ls="--", zorder=2))
    arrow(ax, (0, -0.14), (0, 0.24), color=RED, lw=2.4, mutation_scale=11, zorder=5)
    ax.text(0.10, 0.08, r"$\mathbf{p}$", fontsize=11.5, color=RED, fontweight="bold")

    ax.text(0, 0.68, r"$\epsilon \leq r \leq R$:" + "\n" + r"$\mathbf{E}_{\mathrm{ave}} = \mathbf{0}$", ha="center", fontsize=9.8, color=BLUE)
    ax.text(1.78, 0.45, r"Excised $\epsilon$-sphere" + "\n" + r"$\mathbf{E}_{\mathrm{contact}} = -\frac{\mathbf{p}}{3\epsilon_0}\delta^3(\mathbf{r})$", ha="center", fontsize=10.0, color=AMBER)
    arrow(ax, (1.16, 0.32), (0.35, 0.08), color=AMBER, lw=1.2, mutation_scale=9)
    ax.text(-0.98, 0.92, r"$R$", fontsize=11.5, color=BLUE)
    ax.text(0.35, -1.32, r"Total average $= -\mathbf{p}/(4\pi\epsilon_0 R^3)$ comes from $r=0$", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch3-p3-48")


def make_p3_49():
    fig, ax = plt.subplots(figsize=(5.8, 3.1))
    ax.set_xlim(-1.45, 2.75)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.88
    ax.add_patch(Wedge((0, 0), R, 0, 180, facecolor=RED_FILL, edgecolor=RED, lw=1.9, zorder=1))
    ax.add_patch(Wedge((0, 0), R, 180, 360, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.9, zorder=1))

    # Uniform downward E_in inside
    for xx in [-0.36, 0.0, 0.36]:
        arrow(ax, (xx, 0.44), (xx, -0.44), color=PURPLE, lw=1.9, mutation_scale=10, zorder=4)
    ax.text(1.78, 0.48, r"$\mathbf{E}_{\mathrm{in}} = -\frac{\mathbf{p}}{4\pi\epsilon_0 R^3}$", ha="center", fontsize=10.8, color=PURPLE, fontweight="bold")
    ax.text(1.78, -0.14, r"$\int_{r<R}\mathbf{E}_{\mathrm{in}}\,d\tau = -\frac{\mathbf{p}}{3\epsilon_0}$", ha="center", fontsize=10.5, color=DARK)
    ax.text(1.78, -0.78, r"$R\to 0:\; -\frac{\mathbf{p}}{3\epsilon_0}\delta^3(\mathbf{r})$", ha="center", fontsize=10.8, color=RED_DARK)
    ax.text(-0.95, 0.96, r"$\sigma(\theta)=k\cos\theta$", ha="center", fontsize=10.2, color=RED_DARK)
    save_fig(fig, "ch3-p3-49")


def make_p3_50():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8))

    for idx, (ax, ttl, qa, qb, va, vb) in enumerate([
        (axes[0], "Situation 1", r"$Q_a=Q$", r"$Q_b=0$", "", r"$V_{ab}$"),
        (axes[1], "Situation 2", r"$Q_a=0$", r"$Q_b=Q$", r"$V_{ba}$", ""),
    ]):
        ax.set_xlim(-1.7, 1.7)
        ax.set_ylim(-1.2, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")

        t = np.linspace(0, 2 * np.pi, 160)
        ax.add_patch(Polygon(np.column_stack([-0.75 + 0.46 * np.cos(t), 0.1 + 0.55 * np.sin(t)]),
                             closed=True, facecolor=RED_FILL if idx == 0 else METAL_FILL, edgecolor=RED if idx == 0 else DARK, lw=1.8))
        ax.add_patch(Polygon(np.column_stack([0.75 + 0.48 * np.cos(t), 0.1 + 0.52 * np.sin(t)]),
                             closed=True, facecolor=BLUE_FILL if idx == 1 else METAL_FILL, edgecolor=BLUE if idx == 1 else DARK, lw=1.8))
        ax.text(-0.75, 0.22, r"$a$", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
        ax.text(-0.75, -0.08, qa, ha="center", fontsize=10, color=DARK)
        ax.text(0.75, 0.22, r"$b$", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
        ax.text(0.75, -0.08, qb, ha="center", fontsize=10, color=DARK)
        if vb:
            ax.text(0.75, -0.68, vb, ha="center", fontsize=11, color=BLUE, fontweight="bold")
        if va:
            ax.text(-0.75, -0.68, va, ha="center", fontsize=11, color=RED_DARK, fontweight="bold")
        ax.text(0, 1.05, ttl, ha="center", fontsize=11, fontweight="bold", color=DARK)
        ax.text(0, -1.05, r"$V_{ab} = V_{ba}$ by reciprocity", ha="center", fontsize=10, color=SLATE)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-p3-50")


def make_p3_51():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.0))

    # (a) Parallel plates with q at x
    ax = axes[0]
    ax.set_xlim(-0.5, 2.7)
    ax.set_ylim(-0.5, 1.8)
    ax.set_aspect("equal")
    ax.axis("off")

    d = 2.0
    ax.plot([0, 0], [0, 1.3], color=DARK, lw=2.8)
    ax.plot([d, d], [0, 1.3], color=DARK, lw=2.8)
    ground_symbol(ax, 0, 0, stem=0.20)
    ground_symbol(ax, d, 0, stem=0.20)
    ax.text(0, 1.44, r"$Q_1$", ha="center", fontsize=11, color=BLUE)
    ax.text(d, 1.44, r"$Q_2$", ha="center", fontsize=11, color=BLUE)

    x_pos = 0.72
    charge_dot(ax, x_pos, 0.65, "+", r"$q$", offset=(0.06, 0.14), radius=0.085)
    double_arrow(ax, (0, 0.65), (x_pos - 0.10, 0.65), color=SLATE, lw=1.1, mutation_scale=8)
    ax.text(0.32, 0.78, r"$x$", ha="center", fontsize=10.5, color=SLATE)
    double_arrow(ax, (0, 0.18), (d, 0.18), color=MUTED, lw=1.1, mutation_scale=8)
    ax.text(0.5 * d, 0.30, r"$d$", ha="center", fontsize=10.5, color=SLATE)
    ax.text(0.5 * d, -0.38, "(a) Parallel grounded plates", ha="center", fontsize=10.5, color=DARK)

    # (b) Concentric spheres a < r < b with q at r
    ax = axes[1]
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.62, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    a_r, b_r = 0.42, 1.08
    ax.add_patch(Circle((0, 0), b_r, facecolor=BLUE_SOFT, edgecolor=DARK, lw=2.0, zorder=1))
    ax.add_patch(Circle((0, 0), a_r, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=2))
    ax.plot([-b_r, -b_r - 0.16], [0, 0], color=DARK, lw=1.4)
    ground_symbol(ax, -b_r - 0.16, 0, stem=0.22)
    rq = 0.76
    charge_dot(ax, rq, 0, "+", r"$q$", offset=(0.04, 0.14), radius=0.075, zorder=5)
    arrow(ax, (0, 0), (-a_r * 0.707, a_r * 0.707), color=DARK, lw=1.1, mutation_scale=8)
    ax.text(-0.34, 0.34, r"$a$", fontsize=10, color=DARK)
    arrow(ax, (0, 0), (-b_r * 0.707, -b_r * 0.707), color=DARK, lw=1.1, mutation_scale=8)
    ax.text(-0.62, -0.45, r"$b$", fontsize=10, color=DARK)
    ax.text(0.42, -0.18, r"$r$", fontsize=10.5, color=RED)
    ax.text(0, 1.24, r"$Q_a, Q_b$ ($V_a=V_b=0$)", ha="center", fontsize=10, color=BLUE)
    ax.text(0, -1.42, "(b) Concentric grounded shells", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-p3-51")


def make_p3_52():
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.set_xlim(-1.65, 1.75)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-1.45, 0), (1.55, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -1.30), (0, 1.35), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(1.58, -0.05, r"$x$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.30, r"$y$", fontsize=12, color=SLATE)

    h = 0.78
    ax.plot([-h, h, h, -h, -h], [-h, -h, h, h, -h], color=SLATE, lw=1.3, ls="--")
    charge_dot(ax, h, h, "+", r"$+q\;(a/2,a/2)$", offset=(0.12, 0.08), radius=0.085)
    charge_dot(ax, -h, -h, "+", r"$+q\;(-a/2,-a/2)$", offset=(-0.85, -0.24), radius=0.085)
    charge_dot(ax, -h, h, "-", r"$-q\;(-a/2,a/2)$", offset=(-0.82, 0.12), radius=0.085)
    charge_dot(ax, h, -h, "-", r"$-q\;(a/2,-a/2)$", offset=(0.12, -0.22), radius=0.085)
    ax.text(0, -1.32, r"Square quadrupole: $Q_{xy} = Q_{yx} = \frac{3}{2}qa^2$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-52")


def make_p3_53():
    fig, ax = plt.subplots(figsize=(6.0, 2.8))
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-1.25, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.85
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=2))
    ax.plot([-2.8, 2.8], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.text(2.84, -0.04, r"$z$", fontsize=12, color=SLATE)

    # Distant charges +/- q at +/- a
    a = 2.45
    b = R ** 2 / a
    charge_dot(ax, a, 0, "+", r"$+q\;(a\to\infty)$", offset=(-0.38, 0.18), radius=0.085, color=RED)
    charge_dot(ax, -a, 0, "-", r"$-q\;(-a)$", offset=(-0.28, 0.18), radius=0.085, color=BLUE)
    charge_dot(ax, b, 0, "-", r"$-q'$", offset=(0.04, -0.26), radius=0.07, color=GREEN)
    charge_dot(ax, -b, 0, "+", r"$+q'$", offset=(-0.26, -0.26), radius=0.07, color=GREEN)

    # Resulting uniform field E0 along +z (Wait: +q at +a and -q at -a -> E0 points in -z? Wait text says E0 = 2q/(4pi eps0 a^2) = -E0!)
    arrow(ax, (-1.8, 0.72), (-1.1, 0.72), color=BLUE, lw=1.8, mutation_scale=11)
    ax.text(-1.45, 0.88, r"$\mathbf{E}_0 = E_0\hat{\mathbf{z}}$", ha="center", fontsize=10.5, color=BLUE)
    ax.text(0, -1.12, r"Limit $a\to\infty$ with $\frac{1}{4\pi\epsilon_0}\frac{2q}{a^2}=-E_0$ reproduces Ex. 3.8", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch3-p3-53")


def make_p3_54():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.7))
    b, a = 0.95, 1.15
    for ax in axes:
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(-0.4, 1.55)
        ax.set_aspect("equal")
        ax.axis("off")

    # V = V0 y/a + Vbar
    ax = axes[0]
    ax.add_patch(Rectangle((-b, 0), 2 * b, a, facecolor=BLUE_SOFT, alpha=0.6))
    ax.plot([-b, -b, b, b], [a, 0, 0, a], color=DARK, lw=2.2)
    ax.plot([-b, b], [a, a], color=RED, lw=3.2)
    ax.text(0, a + 0.14, r"$V_0$", ha="center", fontsize=10.5, color=RED_DARK, fontweight="bold")
    ax.text(-b - 0.1, 0.5 * a, "0", ha="right", fontsize=10, color=DARK)
    ax.text(b + 0.1, 0.5 * a, "0", ha="left", fontsize=10, color=DARK)
    ax.text(0, -0.22, "0", ha="center", fontsize=10, color=DARK)
    ax.text(0, 0.5 * a, r"$V(x,y)$", ha="center", va="center", fontsize=11.5, color=DARK)
    ax.text(1.26, 0.5 * a, r"$=$", ha="center", va="center", fontsize=15, color=DARK)

    ax = axes[1]
    ax.add_patch(Rectangle((-b, 0), 2 * b, a, facecolor=AMBER_FILL, alpha=0.55))
    ax.plot([-b, b], [0, 0], color=DARK, lw=2.0)
    ax.plot([-b, b], [a, a], color=RED, lw=2.8)
    ax.plot([-b, -b], [0, a], color=AMBER, lw=2.2, ls="--")
    ax.plot([b, b], [0, a], color=AMBER, lw=2.2, ls="--")
    ax.text(0, 0.5 * a, r"$V_0 \frac{y}{a}$" + "\n" + r"($k=0$)", ha="center", va="center", fontsize=10.8, color=AMBER, fontweight="bold")
    ax.text(1.26, 0.5 * a, r"$+$", ha="center", va="center", fontsize=15, color=DARK)

    ax = axes[2]
    ax.add_patch(Rectangle((-b, 0), 2 * b, a, facecolor=PURPLE_FILL, alpha=0.55))
    ax.plot([-b, b], [0, 0], color=DARK, lw=2.2)
    ax.plot([-b, b], [a, a], color=DARK, lw=2.2)
    ax.plot([-b, -b], [0, a], color=PURPLE, lw=2.8)
    ax.plot([b, b], [0, a], color=PURPLE, lw=2.8)
    ax.text(-b - 0.08, 0.5 * a, r"$-V_0\frac{y}{a}$", ha="right", va="center", fontsize=9.2, color=PURPLE)
    ax.text(b + 0.08, 0.5 * a, r"$-V_0\frac{y}{a}$", ha="left", va="center", fontsize=9.2, color=PURPLE)
    ax.text(0, 0.5 * a, r"$\bar{V}(x,y)$", ha="center", va="center", fontsize=11.5, color=PURPLE)

    fig.tight_layout(w_pad=0.5)
    save_fig(fig, "ch3-p3-54")


def make_p3_55():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # (a) Square pipe: 3 grounded, x=a at V0, opposite wall x=0 highlighted
    ax = axes[0]
    ax.set_xlim(-0.55, 1.75)
    ax.set_ylim(-0.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")
    a = 1.1
    ax.add_patch(Rectangle((0, 0), a, a, facecolor=BLUE_SOFT, alpha=0.6))
    ax.plot([0, a], [0, 0], color=DARK, lw=2.2)
    ax.plot([0, a], [a, a], color=DARK, lw=2.2)
    ax.plot([0, 0], [0, a], color=BLUE, lw=3.8)
    ax.plot([a, a], [0, a], color=RED, lw=3.8)
    ax.text(a + 0.08, 0.5 * a, r"$V_0$", va="center", fontsize=11, color=RED_DARK, fontweight="bold")
    ax.text(-0.10, 0.5 * a, r"$\lambda$?" + "\n" + r"($V=0$)", ha="right", va="center", fontsize=10.5, color=BLUE, fontweight="bold")
    ax.text(0.5 * a, a + 0.12, r"$V=0$", ha="center", fontsize=10, color=DARK)
    ax.text(0.5 * a, -0.30, "(a) Square pipe ($a\\times a$)", ha="center", fontsize=10.5, color=DARK)

    # (b) Circular pipe split into 4 quadrants
    ax = axes[1]
    ax.set_xlim(-1.45, 1.55)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    R = 0.95
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor="none", alpha=0.6))
    for th1, th2, col, lw in [(-45, 45, RED, 4.0), (45, 135, DARK, 2.2), (135, 225, BLUE, 4.0), (225, 315, DARK, 2.2)]:
        t = np.deg2rad(np.linspace(th1 + 2, th2 - 2, 40))
        ax.plot(R * np.cos(t), R * np.sin(t), color=col, lw=lw)
    ax.text(1.18, 0, r"$V_0$", va="center", fontsize=11, color=RED_DARK, fontweight="bold")
    ax.text(-1.12, 0, r"$\lambda$?", ha="right", va="center", fontsize=11, color=BLUE, fontweight="bold")
    ax.text(0, 1.12, r"$V=0$", ha="center", fontsize=10, color=DARK)
    ax.text(0, -1.14, r"$V=0$", ha="center", fontsize=10, color=DARK)
    ax.text(0, -1.38, r"(b) 4-section circular pipe ($\lambda = -\frac{\epsilon_0 V_0}{\pi}\ln 2$)", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-p3-55")


def make_p3_56():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.6, 1.7)
    ax.set_ylim(-1.45, 0.95)
    ax.set_aspect("equal")
    ax.axis("off")

    l = 1.05
    # xy-plane horizontal, z-axis vertical
    ax.plot([-1.4, 1.5], [0, 0], color=MUTED, lw=1.1, ls="--")
    arrow(ax, (0, -1.35), (0, 0.85), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 0.80, r"$z$", fontsize=11.5, color=SLATE)
    ax.text(-1.38, 0.08, r"$xy$-plane", ha="left", fontsize=9.8, color=SLATE)

    # Ideal dipole at origin
    arrow(ax, (0, -0.18), (0, 0.32), color=RED, lw=2.5, mutation_scale=11, zorder=5)
    ax.text(-0.28, 0.14, r"$\mathbf{p}$", fontsize=12.5, color=RED, fontweight="bold")

    # Semicircular swing arc r = l in lower hemisphere
    th_arc = np.linspace(np.pi, 2 * np.pi, 120)
    ax.plot(l * np.cos(th_arc), l * np.sin(th_arc), color=BLUE, lw=2.0, ls="--", zorder=2)

    # Release point at (l, 0) and mid-swing charge at angle alpha from -z
    charge_dot(ax, l, 0, "+", r"$q$ (start)", offset=(-0.18, 0.16), radius=0.08, color=GREEN)
    alpha_deg = 38
    ang = np.deg2rad(270 + alpha_deg)
    P = (l * np.cos(ang), l * np.sin(ang))
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3, ls=":")
    charge_dot(ax, P[0], P[1], "+", r"$q$", offset=(0.12, -0.06), radius=0.085, color=RED)
    angle_arc(ax, (0, 0), 0.38, 270, 270 + alpha_deg, label=r"$\alpha$", fontsize=10.5)
    ax.text(-0.72, -1.25, r"Semicircular arc $r = l$", ha="center", fontsize=10.5, color=BLUE)
    save_fig(fig, "ch3-p3-56")


def make_p3_57():
    fig, ax = plt.subplots(figsize=(5.5, 3.3))
    ax.set_xlim(-1.65, 2.05)
    ax.set_ylim(-1.45, 1.15)
    ax.set_aspect("equal")
    ax.axis("off")

    # z-axis
    arrow(ax, (0, -1.30), (0, 1.05), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 0.98, r"$z$", fontsize=12, color=SLATE)
    arrow(ax, (0, -0.18), (0, 0.34), color=RED, lw=2.5, mutation_scale=11, zorder=5)
    ax.text(-0.28, 0.14, r"$\mathbf{p}$", fontsize=12.5, color=RED, fontweight="bold")

    # Orbit plane at z = -s/sqrt(2)
    s_orb = 1.08
    z_orb = -s_orb / np.sqrt(2)
    draw_ellipse_ring(ax, 0, z_orb, s_orb, 0.28, color=BLUE, lw=2.0, zorder=3)
    ax.plot([0, s_orb], [z_orb, z_orb], color=GREEN, lw=1.4, ls="--")
    ax.text(0.28, z_orb + 0.08, r"$s$", ha="center", fontsize=11, color=GREEN)

    # Radial line r from origin to q on orbit
    ax.plot([0, s_orb], [0, z_orb], color=DARK, lw=1.4)
    ax.text(0.60, 0.5 * z_orb + 0.12, r"$r$", fontsize=11, color=DARK)
    charge_dot(ax, s_orb, z_orb, "+", r"$q, m$", offset=(0.12, 0.06), radius=0.085, color=RED)

    # Centripetal force arrow inward along -s
    arrow(ax, (s_orb - 0.10, z_orb), (s_orb - 0.58, z_orb), color=PURPLE, lw=2.0, mutation_scale=11, zorder=6)
    ax.text(0.56, z_orb - 0.06, r"$F_s$", ha="center", va="top", fontsize=10.5, color=PURPLE, fontweight="bold")

    ax.text(1.42, 0.45, r"$\cos\theta = -\frac{1}{\sqrt{3}}$" + "\n" + r"$z = -\frac{s}{\sqrt{2}}$" + "\n" + r"$W = 0$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-57")


def make_p3_58():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.1))

    # Left: Interior point charge q at z=a < R
    ax = axes[0]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.62, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=MUTED, lw=1.4, ls="--"))
    arrow(ax, (0, -1.20), (0, 1.32), color=MUTED, lw=1.0, mutation_scale=8)
    charge_dot(ax, 0, 0.48, "+", r"$q\;(z=a<R)$", offset=(0.14, -0.02), radius=0.085)
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        if abs(ang - 1.5 * np.pi) > 0.1:
            arrow(ax, (R * np.cos(ang), R * np.sin(ang)), (1.30 * np.cos(ang), 1.30 * np.sin(ang)), color=BLUE, lw=1.1, mutation_scale=8, alpha=0.65)
    ax.text(0, -1.46, "Point charge $q$ inside $r=R$", ha="center", fontsize=10.5, color=DARK)

    # Right: Equivalent surface charge sigma(theta) on shell R
    ax = axes[1]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.62, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Circle((0, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=2.4, alpha=0.6))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        if abs(ang - 1.5 * np.pi) > 0.1:
            arrow(ax, (R * np.cos(ang), R * np.sin(ang)), (1.30 * np.cos(ang), 1.30 * np.sin(ang)), color=BLUE, lw=1.1, mutation_scale=8, alpha=0.65)
    ax.text(0, 0.10, r"$\sigma(\theta)$ on $R$" + "\n" + r"(empty inside)", ha="center", va="center", fontsize=9.8, color=RED_DARK)
    ax.text(0, -1.46, r"Identical $\mathbf{E}(r>R)$ to $q$ at $z=a$", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-p3-58")


if __name__ == "__main__":
    names = [f"ch3-p3-{i:02d}" for i in range(37, 59)]
    make_p3_37()
    make_p3_38()
    make_p3_39()
    make_p3_40()
    make_p3_41()
    make_p3_42()
    make_p3_43()
    make_p3_44()
    make_p3_45()
    make_p3_46()
    make_p3_47()
    make_p3_48()
    make_p3_49()
    make_p3_50()
    make_p3_51()
    make_p3_52()
    make_p3_53()
    make_p3_54()
    make_p3_55()
    make_p3_56()
    make_p3_57()
    make_p3_58()
    make_contact_sheet(names[:12], "sheet_ch3_sec5a", ncols=4)
    make_contact_sheet(names[12:], "sheet_ch3_sec5b", ncols=4)
    print("Generated Chapter 3 Section 3.5 diagrams.")
