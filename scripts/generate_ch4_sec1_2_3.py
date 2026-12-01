"""Generate Chapter 4 Sections 4.1, 4.2 & 4.3 problem diagrams (Prob. 4.1 - 4.17)."""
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


# -------------------- SECTION 4.1 (4.1 - 4.9) --------------------

def make_p4_01():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-2.1, 2.2)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Parallel plates 1 mm apart connected to 500 V battery
    ax.plot([-1.35, -1.35], [-0.95, 0.95], color=DARK, lw=3.0)
    ax.plot([1.35, 1.35], [-0.95, 0.95], color=DARK, lw=3.0)
    ax.text(-1.52, 0.0, r"$+$" + "\n" + r"500 V", ha="right", va="center", fontsize=10.5, color=RED_DARK, fontweight="bold")
    ax.text(1.52, 0.0, r"$-$" + "\n" + r"0 V", ha="left", va="center", fontsize=10.5, color=BLUE, fontweight="bold")
    double_arrow(ax, (-1.30, -1.12), (1.30, -1.12), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(0, -1.30, r"$x = 1\;\mathrm{mm}$", ha="center", fontsize=10.5, color=SLATE)

    # E field arrows
    for yy in [0.72, -0.72]:
        arrow(ax, (-1.15, yy), (1.15, yy), color=BLUE, lw=1.3, mutation_scale=9, alpha=0.65)
    ax.text(0.85, 0.85, r"$\vec{E}$", fontsize=11.5, color=BLUE, fontweight="bold")

    # Shifted H atom inside
    ax.add_patch(Circle((-0.14, 0.02), 0.48, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.6, alpha=0.8, zorder=2))
    charge_dot(ax, 0.14, 0.02, "+", r"$+e$", offset=(-0.06, 0.16), radius=0.075, color=RED, zorder=5)
    ax.scatter([-0.14], [0.02], s=18, color=BLUE, zorder=4)
    ax.text(0, -0.62, r"H atom ($R = 0.5\,\mathrm{\AA}$, shift $d$)", ha="center", fontsize=9.8, color=DARK)
    save_fig(fig, "ch4-p4-01")


def make_p4_02():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-1.7, 2.3)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Exponentially decaying concentric cloud shells
    for rad, alp in [(1.12, 0.16), (0.78, 0.28), (0.46, 0.45)]:
        ax.add_patch(Circle((0, 0.05), rad, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.0, ls=":", alpha=alp + 0.25, zorder=1))
    ax.scatter([0], [0.05], s=22, color=BLUE, zorder=4)
    charge_dot(ax, 0.34, 0.05, "+", r"proton ($r=d\ll a$)", offset=(0.12, 0.14), radius=0.08, color=RED, zorder=5)

    arrow(ax, (0.34, 0.05), (1.35, 0.05), color=RED, lw=1.6, mutation_scale=10)
    ax.text(1.42, 0.05, r"$\vec{E}_{\mathrm{ext}}$", va="center", fontsize=11.5, color=RED, fontweight="bold")
    arrow(ax, (0.34, -0.08), (-0.15, -0.08), color=BLUE, lw=1.6, mutation_scale=10)
    ax.text(0.10, -0.30, r"$\vec{E}_e(d)$", ha="center", fontsize=10.5, color=BLUE)
    ax.text(-0.85, 0.92, r"$\rho(r)=\frac{q}{\pi a^3}e^{-2r/a}$", fontsize=10.8, color=BLUE)
    ax.text(0.2, -1.22, r"Equilibrium $E_e(d) = E \;\Rightarrow\; \alpha = 3\pi\epsilon_0 a^3$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-02")


def make_p4_03():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    # Left: Cloud rho(r) = Ar
    ax = axes[0]
    ax.set_xlim(-1.5, 1.6)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 1.0, facecolor=PURPLE_FILL, edgecolor=PURPLE, lw=1.8, alpha=0.65))
    ax.add_patch(Circle((0, 0.05), 0.38, facecolor="white", edgecolor=MUTED, lw=1.0, ls=":", alpha=0.8))
    charge_dot(ax, 0.25, 0.05, "+", r"$d$", offset=(0.08, 0.10), radius=0.075, color=RED)
    ax.text(0, 0.65, r"$\rho(r) = Ar$", ha="center", fontsize=11, color=PURPLE, fontweight="bold")
    ax.text(0, -1.24, r"$\rho(0)=0 \;\Rightarrow\; E_e(d) = \frac{Ad^2}{4\epsilon_0}$", ha="center", fontsize=10.2, color=DARK)

    # Right: p vs E comparison
    ax = axes[1]
    E = np.linspace(0, 2.0, 200)
    ax.plot(E, 0.7 * E, color=BLUE, lw=2.0, ls="--", label=r"Linear: $\rho(0)\neq 0$ ($p \propto E$)")
    ax.plot(E, np.sqrt(E), color=RED, lw=2.2, label=r"$\rho(r)=Ar$: $p \propto E^{1/2}$")
    ax.set_xlim(0, 2.05)
    ax.set_ylim(0, 1.65)
    ax.set_xlabel(r"$E$", fontsize=10.5, color=DARK)
    ax.set_ylabel(r"$p$", fontsize=10.5, color=DARK)
    ax.set_title("Weak-Field Polarizability Law", fontsize=10.8, color=DARK)
    ax.legend(loc="lower right", fontsize=8.5, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.1)
    save_fig(fig, "ch4-p4-03")


def make_p4_04():
    fig, ax = plt.subplots(figsize=(5.6, 2.8))
    ax.set_xlim(-1.0, 3.6)
    ax.set_ylim(-1.05, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")

    charge_dot(ax, 0, 0.1, "+", r"$q$", offset=(-0.12, 0.22), radius=0.10, color=RED)
    # Neutral atom at r = 2.4
    ax.add_patch(Circle((2.4, 0.1), 0.36, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.7, zorder=2))
    arrow(ax, (2.15, 0.1), (2.68, 0.1), color=GREEN, lw=2.2, mutation_scale=11, zorder=4)
    ax.text(2.4, 0.58, r"$\vec{p} = \alpha\vec{E}_q$", ha="center", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(2.4, -0.45, r"atom ($\alpha$)", ha="center", fontsize=10, color=BLUE)

    # Attractive force back on q
    arrow(ax, (0.14, 0.1), (0.92, 0.1), color=RED, lw=2.0, mutation_scale=12, zorder=5)
    ax.text(0.55, 0.28, r"$\vec{F}$", ha="center", fontsize=12, color=RED, fontweight="bold")

    double_arrow(ax, (0, -0.72), (2.4, -0.72), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(1.2, -0.94, r"$r$", ha="center", fontsize=11.5, color=SLATE)
    ax.text(1.2, 1.00, r"$F = 2\alpha\left(\frac{q}{4\pi\epsilon_0}\right)^2\frac{1}{r^5}$ (attractive)", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-04")


def make_p4_05():
    fig, ax = plt.subplots(figsize=(5.5, 3.0))
    ax.set_xlim(-0.85, 2.85)
    ax.set_ylim(-0.95, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-0.5, 0), (2.6, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -0.65), (0, 1.25), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(2.64, -0.05, r"$y$", fontsize=11.5, color=SLATE)
    ax.text(0.08, 1.20, r"$z$", fontsize=11.5, color=SLATE)

    # p1 along +z at origin
    arrow(ax, (0, -0.20), (0, 0.45), color=RED, lw=2.8, mutation_scale=13, zorder=5)
    ax.text(-0.28, 0.25, r"$\vec{p}_1$", fontsize=12.5, color=RED, fontweight="bold")

    # p2 along +y at (r, 0)
    r = 1.75
    arrow(ax, (r - 0.25, 0), (r + 0.40, 0), color=BLUE, lw=2.8, mutation_scale=13, zorder=5)
    ax.text(r + 0.08, 0.22, r"$\vec{p}_2$", ha="center", fontsize=12.5, color=BLUE, fontweight="bold")

    double_arrow(ax, (0, -0.46), (r, -0.46), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(0.5 * r, -0.68, r"$r$", ha="center", fontsize=11.5, color=SLATE)
    save_fig(fig, "ch4-p4-05")


def make_p4_06():
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    ax.set_xlim(-1.85, 2.15)
    ax.set_ylim(-1.55, 1.65)
    ax.set_aspect("equal")
    ax.axis("off")

    # Grounded conducting plane z=0
    ax.fill_between([-1.65, 1.65], [-0.10, -0.10], [0, 0], color=METAL_FILL, alpha=0.85, zorder=1)
    ax.plot([-1.65, 1.65], [0, 0], color=DARK, lw=2.0, zorder=2)
    ground_symbol(ax, -1.40, 0, stem=0.24)
    ax.text(1.70, 0.02, r"$z = 0\;(V=0)$", fontsize=10.2, color=DARK)

    arrow(ax, (0, -1.45), (0, 1.55), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(0.08, 1.48, r"$z$", fontsize=11.5, color=SLATE)

    z_d = 0.85
    th = np.deg2rad(35)
    L = 0.42
    # Real dipole p at (0, z_d) tilted right by theta
    p_tail = (-0.5 * L * np.sin(th), z_d - 0.5 * L * np.cos(th))
    p_head = (0.5 * L * np.sin(th), z_d + 0.5 * L * np.cos(th))
    arrow(ax, p_tail, p_head, color=RED, lw=2.6, mutation_scale=12, zorder=5)
    ax.plot([0, 0], [z_d - 0.3, z_d + 0.45], color=SLATE, lw=1.0, ls=":")
    angle_arc(ax, (0, z_d), 0.28, 90 - 35, 90, label=r"$\theta$", fontsize=10.5)
    ax.text(0.32, z_d + 0.18, r"$\vec{p}$", fontsize=12.5, color=RED, fontweight="bold")
    ax.text(-0.22, 0.42, r"$z$", fontsize=11, color=SLATE)

    # Image dipole p_i at (0, -z_d) tilted left by theta
    pi_tail = (0.5 * L * np.sin(th), -z_d - 0.5 * L * np.cos(th))
    pi_head = (-0.5 * L * np.sin(th), -z_d + 0.5 * L * np.cos(th))
    arrow(ax, pi_tail, pi_head, color=GREEN, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(-0.46, -z_d + 0.10, r"$\vec{p}_i$ (image)", ha="right", fontsize=10.5, color=GREEN, fontweight="bold")
    ax.text(-0.22, -0.45, r"$z$", fontsize=11, color=SLATE)
    ax.text(0.25, -1.38, r"Rest orientation: $\theta = 0$ ($\uparrow$) or $\theta = \pi$ ($\downarrow$)", ha="center", fontsize=10, color=DARK)
    save_fig(fig, "ch4-p4-06")


def make_p4_07():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    ax.set_xlim(-1.4, 2.6)
    ax.set_ylim(-1.15, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    for yy in [-0.75, 0.10, 0.95]:
        arrow(ax, (-1.1, yy), (2.2, yy), color=BLUE_SOFT, lw=1.6, mutation_scale=10)
    arrow(ax, (-1.1, 0.95), (2.2, 0.95), color=BLUE, lw=1.4, mutation_scale=10, alpha=0.65)
    ax.text(2.26, 0.95, r"$\vec{E}$", va="center", fontsize=12, color=BLUE, fontweight="bold")

    # Physical dipole: -q at r, +q at r + d
    r1 = (-0.25, -0.20)
    r2 = (1.05, 0.48)
    charge_dot(ax, *r1, "-", r"$-q$ at $\vec{r}$", offset=(-0.78, -0.25), radius=0.085, color=BLUE)
    charge_dot(ax, *r2, "+", r"$+q$ at $\vec{r}+\vec{d}$", offset=(0.12, 0.08), radius=0.085, color=RED)
    arrow(ax, r1, r2, color=GREEN, lw=2.2, mutation_scale=12, zorder=4)
    ax.text(0.18, 0.40, r"$\vec{d}$ ($\vec{p}=q\vec{d}$)", fontsize=10.8, color=GREEN, fontweight="bold")
    ax.text(0.6, -0.95, r"$U = q\,[V(\vec{r}+\vec{d})-V(\vec{r})] = -\vec{p}\cdot\vec{E}$", ha="center", fontsize=10.8, color=DARK)
    save_fig(fig, "ch4-p4-07")


def make_p4_08():
    fig, ax = plt.subplots(figsize=(5.5, 2.9))
    ax.set_xlim(-1.2, 2.8)
    ax.set_ylim(-1.05, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    p1 = (0, 0)
    p2 = (1.75, 0.25)
    arrow(ax, p1, p2, color=SLATE, lw=1.5, ls="--", mutation_scale=10)
    ax.text(0.88, -0.10, r"$\vec{r}$", ha="center", fontsize=12, color=SLATE)

    arrow(ax, (-0.15, -0.25), (0.25, 0.55), color=RED, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(-0.22, 0.45, r"$\vec{p}_1$", fontsize=12.5, color=RED, fontweight="bold")
    arrow(ax, (1.60, 0.05), (2.15, 0.72), color=BLUE, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(2.12, 0.78, r"$\vec{p}_2$", fontsize=12.5, color=BLUE, fontweight="bold")

    ax.text(0.85, -0.82, r"$U = \frac{1}{4\pi\epsilon_0 r^3}\left[\vec{p}_1\cdot\vec{p}_2 - 3(\vec{p}_1\cdot\hat{r})(\vec{p}_2\cdot\hat{r})\right]$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-08")


def make_p4_09():
    fig, ax = plt.subplots(figsize=(5.6, 3.0))
    ax.set_xlim(-1.1, 2.9)
    ax.set_ylim(-1.05, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    charge_dot(ax, 0, 0, "+", r"$q$", offset=(-0.22, 0.16), radius=0.095, color=RED)
    p_pos = (1.85, 0)
    arrow(ax, (0.12, 0), p_pos, color=SLATE, lw=1.4, ls="--", mutation_scale=10)
    ax.plot([1.85, 2.65], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.text(0.95, -0.22, r"$\vec{r}$", ha="center", fontsize=12, color=SLATE)

    # Dipole p tilted at angle theta
    th = np.deg2rad(42)
    arrow(ax, (p_pos[0] - 0.15 * np.cos(th), -0.15 * np.sin(th)),
          (p_pos[0] + 0.55 * np.cos(th), 0.55 * np.sin(th)), color=BLUE, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(p_pos[0] + 0.45, 0.52, r"$\vec{p}$", fontsize=12.5, color=BLUE, fontweight="bold")
    angle_arc(ax, p_pos, 0.34, 0, 42, label=r"$\theta$", fontsize=10.5)
    ax.text(1.0, -0.82, r"$\vec{F}_p = -\vec{F}_q = \frac{q}{4\pi\epsilon_0 r^3}\left[\vec{p} - 3(\vec{p}\cdot\hat{r})\hat{r}\right]$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-09")


# -------------------- SECTION 4.2 (4.10 - 4.14) --------------------

def make_p4_10():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.85, 2.25)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    ax.add_patch(Circle((0, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=2.2, alpha=0.65, zorder=1))
    # Radial polarization arrows P = k r outward, and opposing E = -(k/eps0) r inward
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.32 * np.cos(ang), 0.32 * np.sin(ang)), (0.92 * np.cos(ang), 0.92 * np.sin(ang)), color=RED, lw=1.4, mutation_scale=9, zorder=3)
    # Show one inward E arrow
    arrow(ax, (0.78, 0.42), (0.28, 0.15), color=BLUE, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.58, 0.05, r"$\vec{E}_{\mathrm{in}}$", fontsize=11, color=BLUE, fontweight="bold")

    ax.text(0, 0, r"$\rho_b = -3k$", ha="center", va="center", fontsize=10.5, color=RED_DARK, fontweight="bold", zorder=6)
    ax.text(1.38, 0.78, r"$\sigma_b = +kR$", fontsize=10.8, color=RED_DARK)
    ax.text(1.52, -0.55, r"$r > R$: $\vec{E} = \vec{0}$" + "\n" + r"($Q_{\mathrm{enc}} = 0$)", ha="center", fontsize=10.2, color=DARK)
    ax.text(-1.25, 0.95, r"$\vec{P} = k\vec{r}$", fontsize=11.5, color=RED)
    save_fig(fig, "ch4-p4-10")


def make_p4_11():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.9))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")

    # (i) Long rod L >> a
    ax = axes[0]
    ax.add_patch(Rectangle((-0.18, -0.82), 0.36, 1.64, facecolor=METAL_FILL, edgecolor=DARK, lw=1.6, zorder=2))
    ax.plot([-0.18, 0.18], [0.82, 0.82], color=RED, lw=3.2, zorder=3)
    ax.plot([-0.18, 0.18], [-0.82, -0.82], color=BLUE, lw=3.2, zorder=3)
    arrow(ax, (0, -0.45), (0, 0.45), color=GREEN, lw=2.0, mutation_scale=10, zorder=4)
    ax.text(0.08, 0.0, r"$\vec{P}$", fontsize=10.5, color=GREEN, fontweight="bold")
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.12, 0.85), (sgn * 0.12, -0.85), color=BLUE, lw=1.3, mutation_scale=9, rad=sgn * 0.85)
        arrow(ax, (sgn * 0.20, 0.80), (sgn * 0.20, -0.80), color=BLUE, lw=1.1, mutation_scale=8, rad=sgn * 1.20, alpha=0.7)
    ax.text(0, 1.24, r"(i) $L \gg a$ (Dipole)", ha="center", fontsize=10.5, fontweight="bold", color=DARK)

    # (ii) Thin wafer L << a
    ax = axes[1]
    ax.add_patch(Rectangle((-0.92, -0.14), 1.84, 0.28, facecolor=METAL_FILL, edgecolor=DARK, lw=1.5, zorder=2))
    ax.plot([-0.92, 0.92], [0.14, 0.14], color=RED, lw=3.0, zorder=3)
    ax.plot([-0.92, 0.92], [-0.14, -0.14], color=BLUE, lw=3.0, zorder=3)
    for xx in [-0.55, 0.0, 0.55]:
        arrow(ax, (xx, 0.12), (xx, -0.12), color=BLUE, lw=1.4, mutation_scale=7, zorder=4)
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.90, 0.16), (sgn * 0.90, -0.16), color=BLUE, lw=1.2, mutation_scale=8, rad=sgn * 1.1)
    ax.text(0, 0.45, r"$+P$", ha="center", fontsize=10, color=RED_DARK)
    ax.text(0, -0.50, r"$-P$", ha="center", fontsize=10, color=BLUE)
    ax.text(0, -0.92, r"$\vec{E}_{\mathrm{in}} \approx -\vec{P}/\epsilon_0$", ha="center", fontsize=10, color=DARK)
    ax.text(0, 1.24, r"(ii) $L \ll a$ (Wafer)", ha="center", fontsize=10.5, fontweight="bold", color=DARK)

    # (iii) Intermediate L ~ a
    ax = axes[2]
    ax.add_patch(Rectangle((-0.48, -0.45), 0.96, 0.90, facecolor=METAL_FILL, edgecolor=DARK, lw=1.6, zorder=2))
    ax.plot([-0.48, 0.48], [0.45, 0.45], color=RED, lw=3.2, zorder=3)
    ax.plot([-0.48, 0.48], [-0.45, -0.45], color=BLUE, lw=3.2, zorder=3)
    for xx in [-0.22, 0.0, 0.22]:
        arrow(ax, (xx, 0.42), (xx, -0.42), color=BLUE, lw=1.3, mutation_scale=8, zorder=4)
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.44, 0.48), (sgn * 0.44, -0.48), color=BLUE, lw=1.3, mutation_scale=9, rad=sgn * 0.95)
        arrow(ax, (sgn * 0.25, 0.48), (sgn * 0.25, -0.48), color=BLUE, lw=1.1, mutation_scale=8, rad=sgn * 1.15, alpha=0.75)
    ax.text(0, 1.24, r"(iii) $L \approx a$ (Transitional)", ha="center", fontsize=10.5, fontweight="bold", color=DARK)

    fig.tight_layout(w_pad=0.8)
    save_fig(fig, "ch4-p4-11")


def make_p4_12():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.6, 2.3)
    ax.set_ylim(-1.35, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.02
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=DARK, lw=1.8, zorder=1))
    # Uniform P arrows upward
    for xx in [-0.55, 0.0, 0.55]:
        arrow(ax, (xx, -0.45), (xx, 0.45), color=RED, lw=1.5, mutation_scale=9, alpha=0.6, zorder=2)
    ax.text(-0.68, 0.52, r"$\vec{P}$", fontsize=12, color=RED, fontweight="bold")

    # Source element r' and field point P(r, theta)
    rp = (0.42, -0.28)
    rf = (1.68, 1.10)
    ax.scatter([rp[0]], [rp[1]], s=34, color=AMBER, zorder=5)
    ax.text(rp[0] - 0.10, rp[1] - 0.22, r"$d\tau'$", fontsize=10.8, color=AMBER, fontweight="bold")
    arrow(ax, (0, 0), rp, color=DARK, lw=1.2, mutation_scale=8, zorder=4)
    ax.plot([rp[0], rf[0]], [rp[1], rf[1]], color=GREEN, lw=1.5, ls="--", zorder=4)
    ax.text(1.18, 0.36, r"$\vec{\mathcal{R}}$", fontsize=12, color=GREEN)
    ax.scatter([rf[0]], [rf[1]], s=36, color=BLUE, zorder=6)
    ax.text(rf[0] + 0.08, rf[1] + 0.04, r"$\vec{r}$", fontsize=12, color=BLUE)
    ax.text(0.25, -1.25, r"$V(\vec{r}) = \vec{P}\cdot\left(\frac{1}{4\pi\epsilon_0}\int \frac{\hat{\mathcal{R}}}{\mathcal{R}^2}\,d\tau'\right)$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-12")


def make_p4_13():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.9, 2.0)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    a = 0.92
    d = 0.22
    # Two shifted overlapping cylinders (-rho left, +rho right)
    ax.add_patch(Circle((-d, 0), a, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, alpha=0.55, zorder=1))
    ax.add_patch(Circle((d, 0), a, facecolor=RED_FILL, edgecolor=RED, lw=1.8, alpha=0.55, zorder=2))
    arrow(ax, (-d, 0), (d, 0), color=GREEN, lw=2.4, mutation_scale=11, zorder=5)
    ax.text(0, 0.16, r"$\vec{d}$ ($\vec{P}=\rho\vec{d}$)", ha="center", fontsize=10.5, color=GREEN, fontweight="bold")
    arrow(ax, (0.35, -0.35), (-0.35, -0.35), color=DARK, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0, -0.58, r"$\vec{E}_{\mathrm{in}} = -\frac{\vec{P}}{2\epsilon_0}$", ha="center", fontsize=10.8, color=DARK)
    ax.text(-1.25, 0.92, r"$-\rho$", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(1.15, 0.92, r"$+\rho$", fontsize=12, color=RED, fontweight="bold")
    ax.text(0, -1.30, r"Outside: $\vec{E}_{\mathrm{out}} = \frac{a^2}{2\epsilon_0 s^2}[2(\vec{P}\cdot\hat{s})\hat{s}-\vec{P}]$", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch4-p4-13")


def make_p4_14():
    fig, ax = plt.subplots(figsize=(5.4, 3.1))
    ax.set_xlim(-2.0, 2.1)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 200)
    vx = (1.35 + 0.12 * np.cos(2 * t) + 0.06 * np.sin(3 * t)) * np.cos(t)
    vy = 0.05 + (0.90 + 0.08 * np.sin(2 * t) - 0.05 * np.cos(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([vx, vy]), closed=True, facecolor=BLUE_SOFT, edgecolor=DARK, lw=1.9, zorder=1))

    # P arrows inside and n-hat on surface
    for px, py in [(-0.45, 0.25), (0.25, -0.15), (-0.10, -0.35)]:
        arrow(ax, (px, py), (px + 0.42, py + 0.18), color=RED, lw=1.6, mutation_scale=10, zorder=3)
    ax.text(0.05, 0.45, r"$\rho_b = -\nabla\cdot\vec{P}$ in $\mathcal{V}$", ha="center", fontsize=10.8, color=RED_DARK)
    arrow(ax, (1.15, 0.52), (1.58, 0.78), color=GREEN, lw=1.8, mutation_scale=11, zorder=4)
    ax.text(1.62, 0.78, r"$\hat{n}$", fontsize=11.5, color=GREEN, fontweight="bold")
    ax.text(-1.42, 1.06, r"$\sigma_b = \vec{P}\cdot\hat{n}$ on $\mathcal{S}$", fontsize=10.8, color=BLUE)
    ax.text(0.0, -1.20, r"$Q_{\mathrm{tot}} = \oint_{\mathcal{S}}\vec{P}\cdot d\vec{a} - \int_{\mathcal{V}}(\nabla\cdot\vec{P})\,d\tau = 0$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-14")


# -------------------- SECTION 4.3 (4.15 - 4.17) --------------------

def make_p4_15():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.8, 2.4)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    a, b = 0.52, 1.10
    ax.add_patch(Circle((0, 0), b, facecolor=BLUE_FILL, edgecolor=RED, lw=2.0, alpha=0.65, zorder=1))
    ax.add_patch(Circle((0, 0), a, facecolor="white", edgecolor=BLUE, lw=2.0, zorder=2))

    # Radial P = (k/r) r-hat in shell
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.58 * np.cos(ang), 0.58 * np.sin(ang)), (1.02 * np.cos(ang), 1.02 * np.sin(ang)), color=RED, lw=1.4, mutation_scale=8, zorder=3)

    ax.text(0, 0, r"$E=0$" + "\n" + r"($r<a$)", ha="center", va="center", fontsize=9.2, color=DARK)
    ax.text(1.75, 0.75, r"$r > b$: $\vec{E}=\vec{0}$", ha="center", fontsize=10.2, color=DARK)
    ax.text(1.75, 0.15, r"$\vec{D} = \vec{0}$ everywhere", ha="center", fontsize=10.2, color=GREEN, fontweight="bold")
    ax.text(1.75, -0.45, r"$a<r<b$: $\vec{E} = -\frac{k}{\epsilon_0 r}\hat{r}$", ha="center", fontsize=10.2, color=BLUE)
    ax.text(-1.48, 1.08, r"$\vec{P}=\frac{k}{r}\hat{r}$", fontsize=11, color=RED_DARK)
    save_fig(fig, "ch4-p4-15")


def make_p4_16():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.9))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.add_patch(Rectangle((-1.25, -0.88), 2.50, 1.76, facecolor=BLUE_SOFT, edgecolor=MUTED, lw=1.2, zorder=1))
        arrow(ax, (-1.10, 0.65), (-0.45, 0.65), color=RED, lw=1.8, mutation_scale=10, zorder=3)
        ax.text(-0.78, 0.78, r"$\vec{P}$", ha="center", fontsize=11, color=RED, fontweight="bold")

    # (a) Spherical cavity
    ax = axes[0]
    ax.add_patch(Circle((0, -0.05), 0.45, facecolor="white", edgecolor=DARK, lw=1.8, zorder=4))
    ax.text(0, 1.18, "(a) Spherical Cavity", ha="center", fontsize=10.5, fontweight="bold", color=DARK)
    ax.text(0, -1.22, r"$\vec{E} = \vec{E}_0 + \frac{\vec{P}}{3\epsilon_0}$", ha="center", fontsize=10.2, color=DARK)

    # (b) Needle cavity parallel to P
    ax = axes[1]
    ax.add_patch(Rectangle((-0.85, -0.18), 1.70, 0.26, facecolor="white", edgecolor=DARK, lw=1.8, zorder=4))
    ax.text(0, 1.18, r"(b) Needle ($\parallel \vec{P}$)", ha="center", fontsize=10.5, fontweight="bold", color=DARK)
    ax.text(0, -1.22, r"$\vec{E} = \vec{E}_0$ ($\vec{D}=\vec{D}_0-\vec{P}$)", ha="center", fontsize=10, color=DARK)

    # (c) Wafer cavity perpendicular to P
    ax = axes[2]
    ax.add_patch(Rectangle((-0.14, -0.68), 0.28, 1.26, facecolor="white", edgecolor=DARK, lw=1.8, zorder=4))
    ax.text(0, 1.18, r"(c) Wafer ($\perp \vec{P}$)", ha="center", fontsize=10.5, fontweight="bold", color=DARK)
    ax.text(0, -1.22, r"$\vec{D} = \vec{D}_0$ ($\vec{E}=\vec{E}_0+\frac{\vec{P}}{\epsilon_0}$)", ha="center", fontsize=10, color=DARK)

    fig.tight_layout(w_pad=0.8)
    save_fig(fig, "ch4-p4-16")


def make_p4_17():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 3.0))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")

    w, h = 0.46, 0.56
    # 1. P: strictly inside upward
    ax = axes[0]
    ax.add_patch(Rectangle((-w, -h), 2 * w, 2 * h, facecolor=RED_FILL, edgecolor=DARK, lw=1.6, alpha=0.5, zorder=1))
    for xx in [-0.26, 0.0, 0.26]:
        arrow(ax, (xx, -h), (xx, h), color=RED, lw=1.8, mutation_scale=9, zorder=3)
    ax.text(0, 1.18, r"1. Polarization $\vec{P}$", ha="center", fontsize=10.8, fontweight="bold", color=RED_DARK)
    ax.text(0, -1.18, r"Confined inside ($\vec{P}=0$ out)", ha="center", fontsize=9.8, color=DARK)

    # 2. E: starts at +P (top) and ends at -P (bottom)
    ax = axes[1]
    ax.add_patch(Rectangle((-w, -h), 2 * w, 2 * h, facecolor=METAL_FILL, edgecolor=DARK, lw=1.4, alpha=0.5, zorder=1))
    ax.plot([-w, w], [h, h], color=RED, lw=3.0, zorder=2)
    ax.plot([-w, w], [-h, -h], color=BLUE, lw=3.0, zorder=2)
    for xx in [-0.24, 0.0, 0.24]:
        arrow(ax, (xx, h - 0.04), (xx, -h + 0.04), color=BLUE, lw=1.5, mutation_scale=8, zorder=3)
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.42, h + 0.04), (sgn * 0.42, -h - 0.04), color=BLUE, lw=1.3, mutation_scale=9, rad=sgn * 0.95)
        arrow(ax, (sgn * 0.22, h + 0.04), (sgn * 0.22, -h - 0.04), color=BLUE, lw=1.1, mutation_scale=8, rad=sgn * 1.25, alpha=0.75)
    ax.text(0, 1.18, r"2. Electric Field $\vec{E}$", ha="center", fontsize=10.8, fontweight="bold", color=BLUE)
    ax.text(0, -1.18, r"Down inside, down outside", ha="center", fontsize=9.8, color=DARK)

    # 3. D: closed loops (up inside, down outside)
    ax = axes[2]
    ax.add_patch(Rectangle((-w, -h), 2 * w, 2 * h, facecolor=GREEN_FILL, edgecolor=DARK, lw=1.4, alpha=0.45, zorder=1))
    for xx in [-0.22, 0.0, 0.22]:
        arrow(ax, (xx, -h + 0.04), (xx, h - 0.04), color=GREEN, lw=1.7, mutation_scale=9, zorder=3)
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.35, h + 0.02), (sgn * 0.35, -h - 0.02), color=GREEN, lw=1.5, mutation_scale=9, rad=sgn * 1.0)
        arrow(ax, (sgn * 0.18, h + 0.02), (sgn * 0.18, -h - 0.02), color=GREEN, lw=1.2, mutation_scale=8, rad=sgn * 1.3, alpha=0.75)
    ax.text(0, 1.18, r"3. Displacement $\vec{D}$", ha="center", fontsize=10.8, fontweight="bold", color=GREEN)
    ax.text(0, -1.18, r"Closed loops ($\nabla\cdot\vec{D}=0$)", ha="center", fontsize=9.8, color=DARK)

    fig.tight_layout(w_pad=0.8)
    save_fig(fig, "ch4-p4-17")


if __name__ == "__main__":
    names = [f"ch4-p4-{i:02d}" for i in range(1, 18)]
    make_p4_01()
    make_p4_02()
    make_p4_03()
    make_p4_04()
    make_p4_05()
    make_p4_06()
    make_p4_07()
    make_p4_08()
    make_p4_09()
    make_p4_10()
    make_p4_11()
    make_p4_12()
    make_p4_13()
    make_p4_14()
    make_p4_15()
    make_p4_16()
    make_p4_17()
    make_contact_sheet(names[:9], "sheet_ch4_sec1", ncols=3)
    make_contact_sheet(names[9:], "sheet_ch4_sec2_3", ncols=4)
    print("Generated Chapter 4 Sections 4.1-4.3 diagrams.")
