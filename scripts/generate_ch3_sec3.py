"""Generate Chapter 3 Section 3.3 problem diagrams (Prob. 3.13 - 3.26)."""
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


def make_p3_13():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-0.85, 3.4)
    ax.set_ylim(-0.45, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    a = 1.85
    ax.fill_between([0, 2.85], [0, 0], [a, a], color=BLUE_SOFT, alpha=0.55, zorder=1)
    # Grounded top & bottom plates
    ax.plot([0, 2.95], [0, 0], color=DARK, lw=2.5, zorder=3)
    ax.plot([0, 2.95], [a, a], color=DARK, lw=2.5, zorder=3)
    ground_symbol(ax, 2.4, 0.0, stem=0.22)
    ax.text(1.45, -0.26, r"$y = 0\;(V = 0)$", ha="center", fontsize=10.8, color=DARK)
    ax.text(1.45, a + 0.14, r"$y = a\;(V = 0)$", ha="center", fontsize=10.8, color=DARK)

    # Split strip at x=0: [0, a/2] at +V0 (red), [a/2, a] at -V0 (blue)
    ax.plot([0, 0], [0, 0.5 * a], color=RED, lw=4.5, zorder=4)
    ax.plot([0, 0], [0.5 * a, a], color=BLUE, lw=4.5, zorder=4)
    ax.scatter([0], [0.5 * a], s=28, color=DARK, zorder=5)

    ax.text(-0.14, 0.25 * a, r"$+V_0$", ha="right", va="center", fontsize=12, color=RED_DARK, fontweight="bold")
    ax.text(-0.14, 0.75 * a, r"$-V_0$", ha="right", va="center", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(-0.14, 0.5 * a, r"$a/2$", ha="right", va="center", fontsize=9.8, color=SLATE)
    ax.text(2.85, 0.5 * a, r"$\to \infty$" + "\n" + r"($V\to 0$)", ha="left", va="center", fontsize=10.5, color=SLATE)

    arrow(ax, (0, 0), (3.15, 0), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(3.20, -0.04, r"$x$", fontsize=11.5, color=SLATE)
    save_fig(fig, "ch3-p3-13")


def make_p3_14():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    y = np.linspace(0.065, 0.935, 300)
    sig = 1.0 / np.sin(np.pi * y)

    ax.plot(y, sig, color=RED, lw=2.2, label=r"$\sigma(y) = \frac{2\epsilon_0 V_0}{a\sin(\pi y/a)}$")
    ax.axvline(0.0, color=DARK, lw=1.8)
    ax.axvline(1.0, color=DARK, lw=1.8)
    ax.axhline(1.0, color=MUTED, lw=1.0, ls="--")
    ax.scatter([0.5], [1.0], s=36, color=BLUE, zorder=5)
    ax.text(0.50, 1.35, r"min $\frac{2\epsilon_0 V_0}{a}$", ha="center", fontsize=10.2, color=BLUE)
    ax.text(0.09, 4.3, r"$\sigma\to\infty$" + "\n(gap)", fontsize=9.8, color=RED_DARK)
    ax.text(0.91, 4.3, r"$\sigma\to\infty$" + "\n(gap)", ha="right", fontsize=9.8, color=RED_DARK)

    ax.set_xlim(-0.04, 1.04)
    ax.set_ylim(0, 5.2)
    ax.set_xticks([0, 0.5, 1.0])
    ax.set_xticklabels([r"$0$", r"$a/2$", r"$a$"], fontsize=10.5)
    ax.set_xlabel(r"$y$", fontsize=11.5, color=DARK)
    ax.set_ylabel(r"$\sigma(y)\,/\,(2\epsilon_0 V_0/a)$", fontsize=10.5, color=DARK)
    ax.set_title(r"Surface charge on $x=0$ strip ($V=V_0$)", fontsize=11.5, color=DARK)
    ax.tick_params(labelsize=9, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    save_fig(fig, "ch3-p3-14")


def make_p3_15():
    fig, ax = plt.subplots(figsize=(5.3, 3.1))
    ax.set_xlim(-0.65, 3.0)
    ax.set_ylim(-0.55, 2.25)
    ax.set_aspect("equal")
    ax.axis("off")

    b, a = 2.1, 1.65
    ax.add_patch(Rectangle((0, 0), b, a, facecolor=BLUE_SOFT, edgecolor="none", alpha=0.65, zorder=1))
    # 3 grounded walls: x=0, y=0, y=a
    ax.plot([b, 0, 0, b], [0, 0, a, a], color=DARK, lw=2.5, zorder=3)
    # 4th wall at x=b held at V0(y)
    ax.plot([b, b], [0, a], color=RED, lw=4.0, zorder=4)
    ground_symbol(ax, 0.25 * b, 0.0, stem=0.22)

    ax.text(-0.14, 0.5 * a, r"$x=0$" + "\n" + r"$V=0$", ha="right", va="center", fontsize=10.5, color=DARK)
    ax.text(0.5 * b, a + 0.14, r"$y=a\;(V=0)$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.68 * b, -0.24, r"$y=0\;(V=0)$", ha="center", fontsize=10.5, color=DARK)
    ax.text(b + 0.14, 0.5 * a, r"$x=b$" + "\n" + r"$V_0(y)$", ha="left", va="center", fontsize=11.5, color=RED_DARK, fontweight="bold")
    ax.text(0.5 * b, 0.5 * a, r"$\nabla^2 V(x,y) = 0$", ha="center", va="center", fontsize=11.5, color=BLUE)
    save_fig(fig, "ch3-p3-15")


def make_p3_16():
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    ax.set_xlim(-0.7, 2.65)
    ax.set_ylim(-0.55, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    s = 1.45
    dx, dy = 0.52, 0.44
    # Front face (x=0..s, z=0..s) and back offset
    f = [(0, 0), (s, 0), (s, s), (0, s)]
    b = [(x + dx, y + dy) for x, y in f]

    # Top face (z=a) shaded red for V=V0
    top_poly = Polygon([f[3], f[2], b[2], b[3]], closed=True, facecolor=RED_FILL, edgecolor=RED, lw=2.2, alpha=0.85, zorder=4)
    ax.add_patch(top_poly)
    # 5 grounded faces subtle gray
    front_poly = Polygon(f, closed=True, facecolor=BLUE_SOFT, edgecolor=DARK, lw=1.6, alpha=0.55, zorder=2)
    right_poly = Polygon([f[1], b[1], b[2], f[2]], closed=True, facecolor=METAL_FILL, edgecolor=DARK, lw=1.6, alpha=0.45, zorder=2)
    ax.add_patch(front_poly)
    ax.add_patch(right_poly)
    ax.plot([f[0][0], b[0][0], b[1][0]], [f[0][1], b[0][1], b[1][1]], color=LIGHT_SLATE, lw=1.1, ls="--", zorder=1)
    ax.plot([b[0][0], b[3][0]], [b[0][1], b[3][1]], color=LIGHT_SLATE, lw=1.1, ls="--", zorder=1)

    # Center point (a/2, a/2, a/2)
    cx, cy = 0.5 * (s + dx), 0.5 * (s + dy)
    ax.scatter([cx], [cy], s=40, color=GREEN, zorder=6)
    ax.text(cx - 0.14, cy - 0.24, r"center $(a/2,a/2,a/2)$", ha="center", fontsize=9.0, color=GREEN, fontweight="bold")

    ax.text(0.5 * s + 0.5 * dx, s + 0.5 * dy + 0.34, r"Top ($z=a$): $V = V_0$", ha="center", fontsize=11, color=RED_DARK, fontweight="bold")
    ax.text(0.5 * s, -0.25, "Other 5 faces grounded ($V=0$)", ha="center", fontsize=10.5, color=DARK)
    ground_symbol(ax, s + dx + 0.15, dy, stem=0.22)
    ax.plot([s + dx, s + dx + 0.15], [dy, dy], color=DARK, lw=1.3)
    ax.text(-0.18, 0.5 * s, r"$a$", fontsize=11.5, color=SLATE)
    save_fig(fig, "ch3-p3-16")


def make_p3_17():
    fig, ax = plt.subplots(figsize=(5.5, 3.0))
    x = np.linspace(-1, 1, 240)
    P1 = x
    P3 = 0.5 * (5 * x ** 3 - 3 * x)
    prod = P1 * P3

    ax.axhline(0, color=MUTED, lw=0.9)
    ax.axvline(0, color=MUTED, lw=0.9)
    ax.fill_between(x, 0, prod, where=(prod >= 0), color=GREEN_FILL, alpha=0.8)
    ax.fill_between(x, 0, prod, where=(prod < 0), color=RED_FILL, alpha=0.8)
    ax.plot(x, P1, color=BLUE, lw=1.6, ls="--", label=r"$P_1(x)=x$")
    ax.plot(x, P3, color=DARK, lw=2.0, label=r"$P_3(x)=\frac{1}{2}(5x^3-3x)$")
    ax.plot(x, prod, color=PURPLE, lw=1.8, label=r"$P_1(x)P_3(x)$ ($\int_{-1}^1=0$)")

    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-1.15, 1.25)
    ax.set_xlabel(r"$x$", fontsize=11, color=DARK)
    ax.set_title(r"Legendre $P_3(x)$ and Orthogonality with $P_1(x)$", fontsize=11, color=DARK)
    ax.legend(loc="lower right", fontsize=8.5, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    save_fig(fig, "ch3-p3-17")


def make_p3_18():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))
    r = np.linspace(0.01, 3.0, 200)
    R = 1.0
    V_curve = np.where(r <= R, 1.0, R / r)

    for idx, (ax, ttl, ylbl) in enumerate([
        (axes[0], r"(1) Constant $V(R)=V_0$ ($l=0$)", r"$V(r)/V_0$"),
        (axes[1], r"(2) Uniform $\sigma_0$ ($Q=4\pi R^2\sigma_0$)", r"$V(r)\,/\,(R\sigma_0/\epsilon_0)$"),
    ]):
        ax.plot(r, V_curve, color=BLUE if idx == 0 else RED, lw=2.2)
        ax.axvline(R, color=MUTED, lw=1.2, ls="--")
        ax.scatter([R], [1.0], s=32, color=DARK, zorder=5)
        ax.text(0.5, 0.55, r"$r \leq R$:" + "\nconst", ha="center", fontsize=10, color=DARK)
        ax.text(2.0, 0.65, r"$r \geq R \propto \frac{1}{r}$", ha="center", fontsize=10.5, color=BLUE if idx == 0 else RED)
        ax.set_xlim(0, 3.05)
        ax.set_ylim(0, 1.25)
        ax.set_xticks([0, 1, 2, 3])
        ax.set_xticklabels(["0", r"$R$", r"$2R$", r"$3R$"], fontsize=9.5)
        ax.set_xlabel(r"$r$", fontsize=10.5, color=DARK)
        ax.set_ylabel(ylbl, fontsize=10, color=DARK)
        ax.set_title(ttl, fontsize=10.8, color=DARK)
        ax.tick_params(labelsize=8.5, colors=SLATE)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.3)
    save_fig(fig, "ch3-p3-18")


def make_p3_19():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.0))

    # Left: Sphere surface V0(theta) = k cos(3 theta) sign zones
    ax = axes[0]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.95
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=DARK, lw=1.5, zorder=1))
    # Highlight alternating cos(3 theta) arcs along right & left
    zones = [(0, 30, RED), (30, 90, BLUE), (90, 150, RED), (150, 180, BLUE)]
    for th1, th2, col in zones:
        t = np.deg2rad(np.linspace(th1, th2, 40))
        ax.plot(R * np.sin(t), R * np.cos(t), color=col, lw=4.0, zorder=3)
        ax.plot(-R * np.sin(t), R * np.cos(t), color=col, lw=4.0, zorder=3)
    arrow(ax, (0, -1.25), (0, 1.35), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 1.28, r"$z$", fontsize=11.5, color=SLATE)
    ax.text(0.65, 0.96, r"$+$", fontsize=12, color=RED, fontweight="bold")
    ax.text(1.06, 0.28, r"$-$", fontsize=13, color=BLUE, fontweight="bold")
    ax.text(1.06, -0.35, r"$+$", fontsize=12, color=RED, fontweight="bold")
    ax.text(0.55, -1.04, r"$-$", fontsize=13, color=BLUE, fontweight="bold")
    ax.text(0, -1.36, r"$V_0(\theta) = k\cos 3\theta = \frac{k}{5}(8P_3 - 3P_1)$", ha="center", fontsize=10.5, color=DARK)

    # Right: Radial dependence of l=1 and l=3 modes
    ax = axes[1]
    u = np.linspace(0.01, 2.5, 200)
    f1 = np.where(u <= 1, u, 1 / u ** 2)
    f3 = np.where(u <= 1, u ** 3, 1 / u ** 4)
    ax.plot(u, f1, color=BLUE, lw=2.0, label=r"$l=1$: $r/R$ vs $(R/r)^2$")
    ax.plot(u, f3, color=RED, lw=2.0, label=r"$l=3$: $(r/R)^3$ vs $(R/r)^4$")
    ax.axvline(1.0, color=MUTED, lw=1.1, ls="--")
    ax.set_xlim(0, 2.55)
    ax.set_ylim(0, 1.18)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(["0", r"$R$", r"$2R$"], fontsize=9.5)
    ax.set_xlabel(r"$r$", fontsize=10.5, color=DARK)
    ax.set_title("Interior & Exterior Radial Modes", fontsize=10.8, color=DARK)
    ax.legend(loc="upper right", fontsize=8.5, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch3-p3-19")


def make_p3_20():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-1.85, 2.25)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=RED, lw=2.4, zorder=2))
    ax.text(0, 0.15, r"$V_{\mathrm{in}}(r,\theta)$" + "\n" + r"$\sum A_l r^l P_l$", ha="center", va="center", fontsize=10.5, color=DARK)
    ax.text(1.52, 0.55, r"$V_{\mathrm{out}}(r,\theta)$" + "\n" + r"$\sum \frac{B_l}{r^{l+1}} P_l$", ha="center", fontsize=10.5, color=BLUE)

    # Pillbox jump at r=R
    th = np.deg2rad(38)
    px, py = R * np.cos(th), R * np.sin(th)
    arrow(ax, (px, py), (px + 0.45 * np.cos(th), py + 0.45 * np.sin(th)), color=RED, lw=1.8, mutation_scale=10)
    ax.text(px + 0.25, py + 0.36, r"$V_0(\theta)$ at $r=R$", fontsize=10.5, color=RED_DARK, fontweight="bold")
    ax.text(0.25, -1.25, r"$-\epsilon_0\left(\frac{\partial V_{\mathrm{out}}}{\partial r} - \frac{\partial V_{\mathrm{in}}}{\partial r}\right)_{R} = \sigma(\theta) = \frac{\epsilon_0}{2R}\sum (2l+1)^2 C_l P_l$", ha="center", fontsize=10, color=DARK)
    save_fig(fig, "ch3-p3-20")


def make_p3_21():
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    ax.set_xlim(-2.4, 2.85)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.85
    # Equatorial reference plane z=0
    ax.plot([-2.2, 2.4], [0, 0], color=GREEN, lw=1.4, ls="--", zorder=1)
    ax.text(1.05, -0.22, r"$z=0\;(V\to 0\;\mathrm{as}\;r\to\infty)$", ha="left", fontsize=9.2, color=GREEN)

    # Uniform E0 field arrows along +z (upward)
    for xx in [-1.8, -1.3, 1.3, 1.8]:
        arrow(ax, (xx, -1.15), (xx, 1.20), color=BLUE, lw=1.5, mutation_scale=10, alpha=0.75)
    ax.text(-1.85, 1.25, r"$\vec{E}_0 = E_0\hat{z}$", fontsize=11.5, color=BLUE, fontweight="bold")

    # Charged metal sphere (Q, R)
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=3))
    ax.text(0, 0.10, r"Metal Sphere" + "\n" + r"($Q,\;R$)", ha="center", va="center", fontsize=10.2, color=DARK, fontweight="bold", zorder=4)

    # Angle theta and radius r to sample point
    th = np.deg2rad(42)
    P = (1.55 * np.sin(th), 1.55 * np.cos(th))
    arrow(ax, (0, -1.2), (0, 1.45), color=MUTED, lw=1.0, mutation_scale=8, zorder=2)
    ax.text(0.08, 1.40, r"$z$", fontsize=11, color=SLATE)
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.2, ls=":", zorder=4)
    ax.scatter([P[0]], [P[1]], s=30, color=DARK, zorder=5)
    ax.text(P[0] + 0.08, P[1] + 0.06, r"$(r,\theta)$", fontsize=10.5, color=DARK)
    angle_arc(ax, (0, 0), 0.38, 48, 90, label=r"$\theta$", fontsize=10.5)

    save_fig(fig, "ch3-p3-21")


def make_p3_22():
    fig, ax = plt.subplots(figsize=(5.6, 3.3))
    ax.set_xlim(-2.2, 2.3)
    ax.set_ylim(-1.65, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.15
    # Sphere r = R separating r < R and r > R
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.5, ls="--", alpha=0.65, zorder=1))
    # Charged disk along equatorial plane z=0 from -R to R
    ax.plot([-R, R], [0, 0], color=RED, lw=4.5, zorder=4)
    ax.text(0.55, 0.12, r"Disk ($R, \sigma$)", ha="center", fontsize=9.8, color=RED_DARK, fontweight="bold")
    arrow(ax, (0, -1.50), (0, 1.60), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 1.52, r"$z$", fontsize=12, color=SLATE)

    ax.text(0, 0.56, "North ($r<R$)\n$0\\leq\\theta<\\pi/2$ ($A_l$)", ha="center", fontsize=9.8, color=DARK)
    ax.text(0, -0.68, "South ($r<R$)\n$\\pi/2<\\theta\\leq\\pi$ ($\\bar{A}_l$)", ha="center", fontsize=9.8, color=DARK)
    ax.text(1.48, 1.05, r"Exterior ($r > R$):" + "\n" + r"$\sum \frac{B_l}{r^{l+1}}P_l(\cos\theta)$", ha="center", fontsize=10.2, color=BLUE)
    ax.text(-1.55, -1.35, r"Match on $z$-axis using $P_l(\pm 1) = (\pm 1)^l$", ha="left", fontsize=10.2, color=SLATE)
    save_fig(fig, "ch3-p3-22")


def make_p3_23():
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.set_xlim(-1.8, 2.1)
    ax.set_ylim(-1.45, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.02
    # Upper hemisphere +sigma0 (red), lower hemisphere -sigma0 (blue)
    ax.add_patch(Wedge((0, 0), R, 0, 180, facecolor=RED_FILL, edgecolor=RED, lw=2.0, zorder=2))
    ax.add_patch(Wedge((0, 0), R, 180, 360, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.0, zorder=2))
    t = np.linspace(0, 2 * np.pi, 120)
    ax.plot(R * np.cos(t), 0.22 * np.sin(t), color=DARK, lw=1.1, ls=":", zorder=3)

    arrow(ax, (0, -1.30), (0, 1.40), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.08, 1.32, r"$z$", fontsize=12, color=SLATE)
    ax.text(0, 0.55, r"$+\sigma_0$" + "\n" + r"($0<\theta<\pi/2$)", ha="center", va="center", fontsize=11, color=RED_DARK, fontweight="bold")
    ax.text(0, -0.55, r"$-\sigma_0$" + "\n" + r"($\pi/2<\theta<\pi$)", ha="center", va="center", fontsize=11, color=BLUE, fontweight="bold")
    ax.text(1.25, 0.72, r"$R$", fontsize=11.5, color=DARK)
    arrow(ax, (0, 0), (R * 0.707, R * 0.707), color=DARK, lw=1.2, mutation_scale=9, zorder=4)
    save_fig(fig, "ch3-p3-23")


def make_p3_24():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    # Left: Polar coordinates (s, phi) on z-independent cylinder
    ax = axes[0]
    ax.set_xlim(-1.55, 1.65)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.95, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.6, ls="--"))
    arrow(ax, (-1.35, 0), (1.45, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -1.2), (0, 1.30), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(1.48, -0.05, r"$x$", fontsize=11.5, color=SLATE)
    ax.text(0.08, 1.25, r"$y$", fontsize=11.5, color=SLATE)

    th = np.deg2rad(40)
    P = (1.15 * np.cos(th), 1.15 * np.sin(th))
    arrow(ax, (0, 0), P, color=RED, lw=1.7, mutation_scale=10)
    ax.text(0.45, 0.56, r"$s$", fontsize=12, color=RED)
    ax.text(P[0] + 0.08, P[1] + 0.06, r"$(s,\phi)$", fontsize=11, color=DARK)
    angle_arc(ax, (0, 0), 0.35, 0, 40, label=r"$\phi$", fontsize=11)
    ax.text(0, -1.24, r"$\partial V/\partial z = 0$, $\Phi(\phi+2\pi)=\Phi(\phi)$", ha="center", fontsize=10.5, color=DARK)

    # Right: Radial modes s^k, s^{-k}, ln s
    ax = axes[1]
    s = np.linspace(0.25, 2.2, 200)
    ax.plot(s, s, color=BLUE, lw=1.9, label=r"$k=1$: $s$")
    ax.plot(s, 0.5 / s, color=RED, lw=1.9, label=r"$k=1$: $s^{-1}$")
    ax.plot(s, np.log(s), color=GREEN, lw=1.9, ls="--", label=r"$k=0$: $\ln s$ (wire)")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlim(0.2, 2.25)
    ax.set_ylim(-1.6, 2.3)
    ax.set_xlabel(r"$s$", fontsize=10.5, color=DARK)
    ax.set_title(r"Cylindrical Radial Modes ($k=0$ & $k\geq 1$)", fontsize=10.8, color=DARK)
    ax.legend(loc="upper left", fontsize=8.5, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch3-p3-24")


def make_p3_25():
    fig, ax = plt.subplots(figsize=(5.8, 3.1))
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.85
    # Uniform E0 along +x
    for yy in [-1.15, -0.75, 0.75, 1.15]:
        arrow(ax, (-2.1, yy), (2.1, yy), color=BLUE, lw=1.3, mutation_scale=9, alpha=0.65)
    ax.text(-2.05, 1.26, r"$\vec{E}_0 = E_0\hat{x}$", fontsize=11.5, color=BLUE, fontweight="bold")

    # Metal cylinder cross-section
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=2.1, zorder=3))
    ax.plot([-2.1, 2.1], [0, 0], color=MUTED, lw=0.9, ls=":", zorder=2)
    ax.plot([0, 0], [-1.35, 1.35], color=GREEN, lw=1.2, ls="--", zorder=2)
    ax.text(0.08, 1.25, r"$V=0\;(x=0)$", fontsize=9.8, color=GREEN)

    # Induced charges: + on right (phi around 0), - on left (phi around pi)
    for ang_deg in [-32, 0, 32]:
        th = np.deg2rad(ang_deg)
        ax.text(0.72 * R * np.cos(th), 0.72 * R * np.sin(th), r"$+$", ha="center", va="center", fontsize=10, color=RED, fontweight="bold", zorder=5)
        ax.text(-0.72 * R * np.cos(th), 0.72 * R * np.sin(th), r"$-$", ha="center", va="center", fontsize=11, color=BLUE, fontweight="bold", zorder=5)

    ax.text(0, 0, r"$R$", ha="center", va="center", fontsize=11.5, color=DARK, zorder=5)
    ax.text(1.45, -1.26, r"$\sigma(\phi) = 2\epsilon_0 E_0\cos\phi$", ha="center", fontsize=10.8, color=RED_DARK)
    save_fig(fig, "ch3-p3-25")


def make_p3_26():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.75, 1.95)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=DARK, lw=1.5, zorder=1))
    # 10 alternating wedges around circumference for sin(5 phi)
    for k in range(10):
        th1 = k * 36.0
        th2 = (k + 1) * 36.0
        col = RED if k % 2 == 0 else BLUE
        sgn = "+" if k % 2 == 0 else "-"
        t = np.deg2rad(np.linspace(th1 + 2, th2 - 2, 30))
        ax.plot(R * np.cos(t), R * np.sin(t), color=col, lw=4.2, zorder=3)
        mid = np.deg2rad(0.5 * (th1 + th2))
        ax.text(1.22 * R * np.cos(mid), 1.22 * R * np.sin(mid), sgn, ha="center", va="center", fontsize=11, color=col, fontweight="bold")

    arrow(ax, (-1.45, 0), (1.55, 0), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(1.60, -0.04, r"$x$", fontsize=11, color=SLATE)
    ax.text(0, 0.20, r"$R$", fontsize=11, color=DARK)
    arrow(ax, (0, 0), (R * np.cos(np.deg2rad(18)), R * np.sin(np.deg2rad(18))), color=DARK, lw=1.2, mutation_scale=9)
    angle_arc(ax, (0, 0), 0.34, 0, 18, label=r"$\phi$", fontsize=10.5)
    ax.text(0, -1.36, r"$\sigma(\phi) = a\sin 5\phi$ (10 alternating lobes)", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch3-p3-26")


if __name__ == "__main__":
    names = [f"ch3-p3-{i:02d}" for i in range(13, 27)]
    make_p3_13()
    make_p3_14()
    make_p3_15()
    make_p3_16()
    make_p3_17()
    make_p3_18()
    make_p3_19()
    make_p3_20()
    make_p3_21()
    make_p3_22()
    make_p3_23()
    make_p3_24()
    make_p3_25()
    make_p3_26()
    make_contact_sheet(names, "sheet_ch3_sec3", ncols=4)
    print("Generated Chapter 3 Section 3.3 diagrams.")
