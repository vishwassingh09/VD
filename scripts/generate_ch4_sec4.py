"""Generate Chapter 4 Section 4.4 problem diagrams (Prob. 4.18 - 4.28)."""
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


def make_p4_18():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-2.1, 2.3)
    ax.set_ylim(-1.25, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    w, a = 1.45, 0.72
    # Slab 1 (top, 0 to a) and Slab 2 (bottom, -a to 0)
    ax.add_patch(Rectangle((-w, 0), 2 * w, a, facecolor=BLUE_FILL, edgecolor=DARK, lw=1.4, alpha=0.8))
    ax.add_patch(Rectangle((-w, -a), 2 * w, a, facecolor=PURPLE_FILL, edgecolor=DARK, lw=1.4, alpha=0.8))
    ax.plot([-w - 0.15, w + 0.15], [a, a], color=DARK, lw=3.0)
    ax.plot([-w - 0.15, w + 0.15], [-a, -a], color=DARK, lw=3.0)

    ax.text(0, 0.36, r"Slab 1: $\epsilon_{r1} = 2$", ha="center", va="center", fontsize=11, color=BLUE, fontweight="bold")
    ax.text(0, -0.36, r"Slab 2: $\epsilon_{r2} = 1.5$", ha="center", va="center", fontsize=11, color=PURPLE, fontweight="bold")
    ax.text(0, a + 0.18, r"$+\sigma$ (free)", ha="center", fontsize=10.5, color=RED_DARK, fontweight="bold")
    ax.text(0, -a - 0.25, r"$-\sigma$ (free)", ha="center", fontsize=10.5, color=BLUE, fontweight="bold")

    double_arrow(ax, (-w - 0.30, 0), (-w - 0.30, a), color=SLATE, lw=1.1, mutation_scale=8)
    ax.text(-w - 0.44, 0.36, r"$a$", ha="right", va="center", fontsize=10.5, color=SLATE)
    double_arrow(ax, (-w - 0.30, -a), (-w - 0.30, 0), color=SLATE, lw=1.1, mutation_scale=8)
    ax.text(-w - 0.44, -0.36, r"$a$", ha="right", va="center", fontsize=10.5, color=SLATE)

    arrow(ax, (w + 0.35, 0.55), (w + 0.35, -0.55), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(w + 0.46, 0.0, r"$\hat{n}$" + "\n" + r"($\vec{D}$)", va="center", fontsize=10.5, color=GREEN)
    save_fig(fig, "ch4-p4-18")


def make_p4_19():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.0))

    # (a) Series half-filled
    ax = axes[0]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.25, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    w, hd = 1.15, 0.52
    ax.add_patch(Rectangle((-w, 0), 2 * w, hd, facecolor="white", edgecolor="none"))
    ax.add_patch(Rectangle((-w, -hd), 2 * w, hd, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.4, alpha=0.85))
    ax.plot([-w - 0.1, w + 0.1], [hd, hd], color=DARK, lw=2.8)
    ax.plot([-w - 0.1, w + 0.1], [-hd, -hd], color=DARK, lw=2.8)
    ax.text(0, 0.26, "Air ($d/2$)", ha="center", va="center", fontsize=10, color=SLATE)
    ax.text(0, -0.26, r"Dielectric $\epsilon_r$ ($d/2$)", ha="center", va="center", fontsize=10, color=BLUE, fontweight="bold")
    ax.text(0, hd + 0.16, r"$V$", ha="center", fontsize=10.5, color=RED_DARK)
    ax.text(0, -hd - 0.22, r"$0$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0, 1.08, "(a) Series (Area $A$)", ha="center", fontsize=11, fontweight="bold", color=DARK)
    ax.text(0, -1.06, r"$C_a = \frac{2\epsilon_r}{1+\epsilon_r}C_0$", ha="center", fontsize=10.8, color=DARK)

    # (b) Parallel half-filled
    ax = axes[1]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.25, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((-w, -hd), w, 2 * hd, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.4, alpha=0.85))
    ax.add_patch(Rectangle((0, -hd), w, 2 * hd, facecolor="white", edgecolor="none"))
    ax.plot([-w - 0.1, w + 0.1], [hd, hd], color=DARK, lw=2.8)
    ax.plot([-w - 0.1, w + 0.1], [-hd, -hd], color=DARK, lw=2.8)
    ax.text(-0.5 * w, 0, r"Dielectric" + "\n" + r"$\epsilon_r$ ($A/2$)", ha="center", va="center", fontsize=9.8, color=BLUE, fontweight="bold")
    ax.text(0.5 * w, 0, r"Air" + "\n" + r"($A/2$)", ha="center", va="center", fontsize=9.8, color=SLATE)
    ax.text(0, hd + 0.16, r"$V$", ha="center", fontsize=10.5, color=RED_DARK)
    ax.text(0, -hd - 0.22, r"$0$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0, 1.08, "(b) Parallel (Gap $d$)", ha="center", fontsize=11, fontweight="bold", color=DARK)
    ax.text(0, -1.06, r"$C_b = \frac{1+\epsilon_r}{2}C_0$", ha="center", fontsize=10.8, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch4-p4-19")


def make_p4_20():
    fig, ax = plt.subplots(figsize=(5.3, 3.2))
    ax.set_xlim(-1.8, 2.0)
    ax.set_ylim(-1.68, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.0, alpha=0.75))
    ax.add_patch(Circle((0, 0), 1.32, facecolor="none", edgecolor=GREEN, lw=1.3, ls="--"))
    arrow(ax, (0, 0), (R * 0.707, R * 0.707), color=DARK, lw=1.3, mutation_scale=9)
    ax.text(0.45, 0.25, r"$R$", fontsize=11.5, color=DARK)
    ax.text(0, -0.18, r"Free $\rho$, $\epsilon_r$", ha="center", fontsize=11, color=BLUE, fontweight="bold")
    ax.text(1.42, 0.85, r"Gaussian" + "\n" + r"$\vec{D}(r)$", ha="center", fontsize=9.8, color=GREEN)
    ax.text(0, -1.52, r"$\oint \vec{D}\cdot d\vec{a} = Q_{f,\mathrm{enc}}$", ha="center", fontsize=10.8, color=DARK)
    save_fig(fig, "ch4-p4-20")


def make_p4_21():
    fig, ax = plt.subplots(figsize=(5.8, 3.2))
    ax.set_xlim(-1.5, 2.65)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    a, b, c = 0.26, 0.65, 1.15
    # Dielectric jacket b < s < c
    ax.add_patch(Circle((0, 0), c, facecolor=BLUE_FILL, edgecolor=DARK, lw=2.4, zorder=1))
    # Vacuum gap a < s < b
    ax.add_patch(Circle((0, 0), b, facecolor="white", edgecolor=BLUE, lw=1.6, zorder=2))
    # Inner copper wire s < a
    ax.add_patch(Circle((0, 0), a, facecolor=AMBER_FILL, edgecolor=DARK, lw=1.8, zorder=3))

    arrow(ax, (0, 0), (a * 0.9, 0.1), color=DARK, lw=1.1, mutation_scale=7, zorder=4)
    arrow(ax, (0, 0), (-b * 0.707, b * 0.707), color=BLUE, lw=1.2, mutation_scale=8, zorder=4)
    arrow(ax, (0, 0), (c * 0.707, -c * 0.707), color=DARK, lw=1.2, mutation_scale=8, zorder=4)
    ax.text(0.10, 0.14, r"$a$", fontsize=9.8, color=DARK, zorder=5)
    ax.text(-0.46, 0.28, r"$b$", fontsize=10.5, color=BLUE, zorder=5)
    ax.text(0.55, -0.72, r"$c$", fontsize=10.5, color=DARK, zorder=5)

    ax.text(1.92, 0.65, r"Copper ($a, c$)", ha="center", fontsize=9.8, color=DARK)
    ax.text(1.92, 0.10, r"Vacuum ($a<s<b$)", ha="center", fontsize=9.8, color=SLATE)
    ax.text(1.92, -0.45, r"Dielectric $\epsilon_r$" + "\n" + r"($b<s<c$)", ha="center", fontsize=9.8, color=BLUE, fontweight="bold")
    save_fig(fig, "ch4-p4-21")


def make_p4_22():
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    ax.set_xlim(-2.3, 2.3)
    ax.set_ylim(-1.40, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    a = 0.86
    for yy in [-1.05, -0.68, 0.68, 1.05]:
        arrow(ax, (-2.05, yy), (2.05, yy), color=BLUE, lw=1.3, mutation_scale=9, alpha=0.65)
    ax.text(-1.98, 1.20, r"$\vec{E}_0 = E_0\hat{x}$", fontsize=11.5, color=BLUE, fontweight="bold")

    ax.add_patch(Circle((0, 0), a, facecolor=BLUE_FILL, edgecolor=DARK, lw=2.0, alpha=0.85, zorder=2))
    arrow(ax, (0, 0), (a * 0.707, a * 0.707), color=DARK, lw=1.2, mutation_scale=9, zorder=3)
    ax.text(0.32, 0.42, r"$a$", fontsize=11, color=DARK)
    ax.text(0, -0.25, r"$\chi_e$", ha="center", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(0, -1.24, r"Uniform interior field: $\vec{E}_{\mathrm{in}} = \frac{2}{\epsilon_r+1}\vec{E}_0$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-22")


def make_p4_23():
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    ax.set_xlim(-2.2, 2.3)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.86
    ax.add_patch(Circle((0, 0), R, facecolor=PURPLE_FILL, edgecolor=PURPLE, lw=2.0, alpha=0.75, zorder=2))
    arrow(ax, (-1.95, 0.95), (1.95, 0.95), color=BLUE, lw=1.5, mutation_scale=10)
    ax.text(-1.85, 1.12, r"$\vec{E}_0$", fontsize=11.5, color=BLUE, fontweight="bold")

    # Alternating self-corrections inside sphere
    arrow(ax, (-0.45, 0.28), (0.45, 0.28), color=BLUE, lw=1.8, mutation_scale=9, zorder=4)
    ax.text(0.54, 0.28, r"$\vec{E}_0$", va="center", fontsize=9.8, color=BLUE)
    arrow(ax, (0.45, 0.0), (-0.25, 0.0), color=RED, lw=1.7, mutation_scale=9, zorder=4)
    ax.text(-0.34, 0.0, r"$\vec{E}_1$", ha="right", va="center", fontsize=9.8, color=RED)
    arrow(ax, (-0.25, -0.28), (0.18, -0.28), color=GREEN, lw=1.6, mutation_scale=9, zorder=4)
    ax.text(0.26, -0.28, r"$\vec{E}_2$", va="center", fontsize=9.8, color=GREEN)

    ax.text(0, -1.16, r"$\vec{E} = \sum_{n=0}^{\infty}\left(-\frac{\chi_e}{3}\right)^n\vec{E}_0 = \frac{3}{\epsilon_r+2}\vec{E}_0$", ha="center", fontsize=10.8, color=DARK)
    save_fig(fig, "ch4-p4-23")


def make_p4_24():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-2.0, 2.2)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    a, b = 0.52, 1.05
    for xx in [-1.65, -1.30, 1.30, 1.65]:
        arrow(ax, (xx, -1.15), (xx, 1.20), color=BLUE, lw=1.3, mutation_scale=9, alpha=0.65)
    ax.text(-1.68, 1.25, r"$\vec{E}_0 = E_0\hat{z}$", fontsize=11, color=BLUE, fontweight="bold")

    ax.add_patch(Circle((0, 0), b, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.9, alpha=0.8, zorder=2))
    ax.add_patch(Circle((0, 0), a, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=3))
    ax.text(0, 0, r"Metal" + "\n" + r"$a$", ha="center", va="center", fontsize=9.5, color=DARK, fontweight="bold", zorder=4)
    arrow(ax, (0, 0), (b * 0.707, -b * 0.707), color=DARK, lw=1.2, mutation_scale=9, zorder=4)
    ax.text(0.55, -0.45, r"$b$", fontsize=11, color=DARK)
    ax.text(0, 0.78, r"$\epsilon_r$", ha="center", fontsize=11.5, color=BLUE, fontweight="bold")
    save_fig(fig, "ch4-p4-24")


def make_p4_25():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-2.1, 2.4)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.fill_between([-1.9, 1.9], [0, 0], [1.25, 1.25], color=BLUE_SOFT, alpha=0.65, zorder=1)
    ax.fill_between([-1.9, 1.9], [-1.25, -1.25], [0, 0], color=PURPLE_FILL, alpha=0.65, zorder=1)
    ax.plot([-1.9, 1.9], [0, 0], color=DARK, lw=2.0, zorder=2)

    d = 0.75
    charge_dot(ax, 0, d, "+", r"$q_t = q/\epsilon_r'$ at $(0,0,d)$", offset=(0.14, 0.0), radius=0.085, color=RED, zorder=5)
    charge_dot(ax, 0, -d, "+", r"image $q_{\mathrm{surf}}$ at $(0,0,-d)$", offset=(0.14, -0.04), radius=0.08, color=GREEN, zorder=5)

    ax.text(-1.72, 0.92, r"$z > 0$: $\chi_e'\;(\epsilon_r')$", fontsize=10.5, color=BLUE, fontweight="bold")
    ax.text(-1.72, -0.98, r"$z < 0$: $\chi_e\;(\epsilon_r)$", fontsize=10.5, color=PURPLE, fontweight="bold")
    ax.text(-1.72, 0.12, r"$\sigma_t = \sigma_b + \sigma_b'$", fontsize=10, color=RED_DARK)
    save_fig(fig, "ch4-p4-25")


def make_p4_26():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-1.85, 2.25)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    a, b = 0.48, 1.05
    ax.add_patch(Circle((0, 0), b, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, alpha=0.75, zorder=1))
    ax.add_patch(Circle((0, 0), a, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=2))
    ax.text(0, 0, r"$Q, a$", ha="center", va="center", fontsize=10, color=DARK, fontweight="bold", zorder=3)
    arrow(ax, (0, 0), (b * 0.707, b * 0.707), color=DARK, lw=1.2, mutation_scale=9, zorder=3)
    ax.text(0.55, 0.35, r"$b$", fontsize=11, color=DARK)
    ax.text(0, -0.78, r"$\chi_e$", ha="center", fontsize=11.5, color=BLUE, fontweight="bold")
    ax.text(1.58, 0.15, r"$W = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d\tau$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-26")


def make_p4_27():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.0))

    for idx, (ax, ttl, ein_col, ein_lbl, eq_lbl) in enumerate([
        (axes[0], "Eq. 4.55: $\\frac{\\epsilon_0}{2}\\int E^2\\,d\\tau$", RED, r"$+\frac{2\pi R^3 P^2}{27\epsilon_0}$", r"$W = \frac{2\pi R^3 P^2}{9\epsilon_0}$"),
        (axes[1], "Eq. 4.58: $\\frac{1}{2}\\int \\vec{D}\\cdot\\vec{E}\\,d\\tau$", BLUE, r"$-\frac{4\pi R^3 P^2}{27\epsilon_0}$", r"$W' = 0$ (cancels!)"),
    ]):
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.45, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")

        ax.add_patch(Circle((0, 0), 1.15, facecolor=GREEN_FILL, edgecolor="none", alpha=0.45))
        ax.add_patch(Circle((0, 0), 0.62, facecolor=RED_FILL if idx == 0 else BLUE_FILL, edgecolor=DARK, lw=1.8))
        ax.text(0, 0.08, "Inside\n" + ein_lbl, ha="center", va="center", fontsize=9.5, color=ein_col, fontweight="bold")
        ax.text(0, 0.86, r"Outside: $+\frac{4\pi R^3 P^2}{27\epsilon_0}$", ha="center", fontsize=9.2, color=GREEN)
        ax.text(0, 1.28, ttl, ha="center", fontsize=10.5, fontweight="bold", color=DARK)
        ax.text(0, -1.28, eq_lbl, ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch4-p4-27")


def make_p4_28():
    fig, ax = plt.subplots(figsize=(5.5, 3.3))
    ax.set_xlim(-1.95, 2.25)
    ax.set_ylim(-1.40, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    # Tank of dielectric oil at y <= -0.35
    ax.fill_between([-1.75, 1.75], [-1.25, -1.25], [-0.35, -0.35], color=AMBER_FILL, alpha=0.65, zorder=1)
    ax.plot([-1.75, 1.75], [-0.35, -0.35], color=AMBER, lw=1.5, ls="--", zorder=2)
    ax.text(-1.35, -0.82, r"Oil ($\chi_e, \rho$)", ha="center", fontsize=10.2, color=AMBER, fontweight="bold")

    # Outer tube b grounded and inner tube a at V
    b, a = 0.62, 0.20
    # Raised oil column inside a < |x| < b up to y = 0.55
    ax.add_patch(Rectangle((-b, -0.35), b - a, 0.90, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.2, alpha=0.85, zorder=2))
    ax.add_patch(Rectangle((a, -0.35), b - a, 0.90, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.2, alpha=0.85, zorder=2))

    # Tube walls
    ax.plot([-b, -b], [-1.05, 1.15], color=DARK, lw=2.8, zorder=4)
    ax.plot([b, b], [-1.05, 1.15], color=DARK, lw=2.8, zorder=4)
    ax.add_patch(Rectangle((-a, -1.05), 2 * a, 2.20, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, zorder=4))
    ax.text(0, 1.28, r"Inner ($a$, $V$)", ha="center", fontsize=10, color=RED_DARK, fontweight="bold")
    ground_symbol(ax, -b - 0.16, 0.85, stem=0.20)
    ax.plot([-b, -b - 0.16], [0.85, 0.85], color=DARK, lw=1.2)
    ax.text(-b - 0.12, 1.12, r"Outer ($b$, $0$)", ha="right", fontsize=9.8, color=DARK)

    # Height h indicator
    double_arrow(ax, (b + 0.25, -0.35), (b + 0.25, 0.55), color=RED, lw=1.4, mutation_scale=9)
    ax.text(b + 0.36, 0.10, r"$h$", va="center", fontsize=12, color=RED, fontweight="bold")
    save_fig(fig, "ch4-p4-28")


if __name__ == "__main__":
    names = [f"ch4-p4-{i:02d}" for i in range(18, 29)]
    make_p4_18()
    make_p4_19()
    make_p4_20()
    make_p4_21()
    make_p4_22()
    make_p4_23()
    make_p4_24()
    make_p4_25()
    make_p4_26()
    make_p4_27()
    make_p4_28()
    make_contact_sheet(names, "sheet_ch4_sec4", ncols=4)
    print("Generated Chapter 4 Section 4.4 diagrams.")
