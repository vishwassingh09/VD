"""Generate Chapter 5 Magnetostatics concept diagrams (§5.1–§5.4)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def fig_lorentz_helical():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.2), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Helical motion around B along z
    ax1.set_xlim(-2.1, 2.3)
    ax1.set_ylim(-1.6, 1.8)
    ax1.text(0.1, 1.62, r"$\mathrm{Helical\ Motion}\ (\vec{B}=B\hat{z})$", fontsize=11,
             fontweight="bold", color=u.DARK, ha="center")

    # Background vertical B arrows
    for bx in [-1.4, -0.7, 0.7, 1.4]:
        u.arrow(ax1, (bx, -1.2), (bx, 1.25), color=u.BLUE, lw=1.0, alpha=0.35, mutation_scale=9, zorder=1)
    ax1.text(1.52, 1.05, r"$\vec{B}$", color=u.BLUE, fontsize=11.5, fontweight="bold")

    # Helix curve
    t = np.linspace(0, 4.4 * np.pi, 400)
    R = 0.72
    hx = R * np.cos(t)
    hy = -1.05 + 0.16 * t + 0.22 * np.sin(t)
    # Draw back/front depth subtly
    ax1.plot(hx, hy, color=u.RED, lw=2.0, zorder=3)
    # Center axis
    ax1.plot([0, 0], [-1.3, 1.35], ls=":", color=u.SLATE, lw=1.0, zorder=2)

    # Particle and vectors at t0 = 2.15*pi
    t0 = 2.15 * np.pi
    px = R * np.cos(t0)
    py = -1.05 + 0.16 * t0 + 0.22 * np.sin(t0)
    ax1.add_patch(Circle((px, py), 0.075, fc=u.RED, ec=u.DARK, lw=1.0, zorder=6))
    ax1.text(px + 0.14, py - 0.15, r"$Q$", color=u.RED_DARK, fontsize=11, fontweight="bold")
    # Centripetal force F_mag inward
    u.arrow(ax1, (px, py), (0.05, py + 0.04), color=u.GREEN, lw=1.7, zorder=5)
    ax1.text(0.15, py + 0.14, r"$\vec{F}_{\mathrm{mag}}$", color=u.GREEN, fontsize=10.5)
    # Radius R label
    ax1.plot([0, R], [-1.05, -1.05], color=u.DARK, lw=1.1, ls="--")
    ax1.text(0.36, -1.24, r"$R = \frac{mv_\perp}{|Q|B}$", fontsize=10, color=u.DARK, ha="center")
    # Pitch bracket
    u.double_arrow(ax1, (-1.05, -0.35), (-1.05, -0.35 + 0.16 * 2 * np.pi), color=u.SLATE, lw=1.1)
    ax1.text(-1.22, 0.16, r"$\mathrm{pitch}$", color=u.SLATE, fontsize=9.5, ha="right")

    # Right: Cycloid drift in crossed E and B
    ax2.set_xlim(-0.3, 4.3)
    ax2.set_ylim(-1.6, 1.8)
    ax2.text(2.0, 1.62, r"$\mathrm{E}\times\mathrm{B\ Cycloid\ Drift}$", fontsize=11,
             fontweight="bold", color=u.DARK, ha="center")
    # Axes
    u.arrow(ax2, (0, -0.8), (4.0, -0.8), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax2.text(4.05, -0.8, r"$y$", fontsize=11, color=u.SLATE, va="center")
    u.arrow(ax2, (0, -0.8), (0, 1.25), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax2.text(-0.18, 1.25, r"$z$", fontsize=11, color=u.SLATE)

    # E vector (up) and B into page symbol
    u.arrow(ax2, (3.4, 0.55), (3.4, 1.25), color=u.RED, lw=1.6, mutation_scale=11)
    ax2.text(3.55, 0.9, r"$\vec{E}$", color=u.RED, fontsize=11, fontweight="bold")
    ax2.add_patch(Circle((2.7, 0.9), 0.13, fc="white", ec=u.BLUE, lw=1.3))
    ax2.plot([2.62, 2.78], [0.82, 0.98], color=u.BLUE, lw=1.2)
    ax2.plot([2.62, 2.78], [0.98, 0.82], color=u.BLUE, lw=1.2)
    ax2.text(2.90, 0.88, r"$\vec{B}$", color=u.BLUE, fontsize=11, fontweight="bold")

    # Cycloid curve
    th = np.linspace(0, 4.15 * np.pi, 350)
    Rc = 0.28
    cy = Rc * (th - np.sin(th))
    cz = -0.8 + 1.8 * Rc * (1 - np.cos(th))
    ax2.plot(cy, cz, color=u.BLUE, lw=2.0, zorder=4)
    # 2R line
    ax2.plot([0, 3.7], [-0.8 + 3.6 * Rc, -0.8 + 3.6 * Rc], ls="--", color=u.MUTED, lw=1.0)
    ax2.text(0.15, -0.8 + 3.6 * Rc + 0.12, r"$2R$", fontsize=10, color=u.MUTED)
    u.arrow(ax2, (1.2, -1.25), (2.7, -1.25), color=u.GREEN, lw=1.6, mutation_scale=10)
    ax2.text(1.95, -1.48, r"$v_{\mathrm{drift}} = E/B$", color=u.GREEN, fontsize=10, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-concept-lorentz-helical")


def fig_currents():
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(8.2, 2.7), dpi=160)
    for ax in (ax1, ax2, ax3):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.4, 1.4)
        ax.set_ylim(-1.2, 1.35)

    # Panel 1: Line current I
    ax1.text(0, 1.15, r"$\mathrm{Line\ Current}\ \vec{I}=\lambda\vec{v}$", fontsize=10.5,
             fontweight="bold", color=u.DARK, ha="center")
    # Wire curve
    xs = np.linspace(-1.1, 1.1, 100)
    ys = 0.18 * np.sin(1.8 * xs)
    ax1.plot(xs, ys, color=u.SLATE, lw=4.5, alpha=0.35, zorder=2)
    ax1.plot(xs, ys, color=u.DARK, lw=1.4, zorder=3)
    u.arrow(ax1, (-0.35, 0.18 * np.sin(-0.63)), (0.35, 0.18 * np.sin(0.63)), color=u.RED, lw=2.0, zorder=5)
    ax1.text(0.0, 0.35, r"$I\,d\vec{l}$", color=u.RED, fontsize=11, ha="center")
    ax1.text(0, -0.95, r"$\mathrm{Units:\ A}=\mathrm{C/s}$", fontsize=9.5, color=u.SLATE, ha="center")

    # Panel 2: Surface current K
    ax2.text(0, 1.15, r"$\mathrm{Surface}\ \vec{K}=\sigma\vec{v}$", fontsize=10.5,
             fontweight="bold", color=u.DARK, ha="center")
    sheet = Polygon([(-1.05, -0.45), (0.65, -0.45), (1.05, 0.45), (-0.65, 0.45)],
                    fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4, alpha=0.85)
    ax2.add_patch(sheet)
    for dy in [-0.20, 0.0, 0.20]:
        u.arrow(ax2, (-0.55 + dy * 0.45, dy), (0.55 + dy * 0.45, dy), color=u.RED, lw=1.6, mutation_scale=10)
    ax2.plot([-0.55, -0.35], [-0.28, 0.28], color=u.GREEN, lw=2.0, zorder=5)
    ax2.text(-0.72, 0.05, r"$dl_\perp$", color=u.GREEN, fontsize=10.5)
    ax2.text(0.35, 0.56, r"$\vec{K} = d\vec{I}/dl_\perp$", color=u.RED_DARK, fontsize=10, ha="center")
    ax2.text(0, -0.95, r"$\mathrm{Units:\ A/m}$", fontsize=9.5, color=u.SLATE, ha="center")

    # Panel 3: Volume current J
    ax3.text(0, 1.15, r"$\mathrm{Volume}\ \vec{J}=\rho\vec{v}$", fontsize=10.5,
             fontweight="bold", color=u.DARK, ha="center")
    # Cylinder tube
    tube = Polygon([(-0.9, -0.4), (0.7, -0.4), (0.7, 0.4), (-0.9, 0.4)],
                   fc=u.METAL_LIGHT, ec=u.SLATE, lw=1.3, alpha=0.8)
    ax3.add_patch(tube)
    u.draw_ellipse_ring(ax3, 0.7, 0.0, 0.18, 0.4, color=u.SLATE, fill=u.BLUE_FILL, lw=1.3)
    u.draw_ellipse_ring(ax3, -0.9, 0.0, 0.18, 0.4, color=u.SLATE, fill=u.METAL_LIGHT, lw=1.3)
    for yoff in [-0.22, 0.0, 0.22]:
        u.arrow(ax3, (-0.6, yoff), (0.35, yoff), color=u.RED, lw=1.5, mutation_scale=9)
    # da_perp patch
    u.draw_ellipse_ring(ax3, 0.7, 0.0, 0.09, 0.20, color=u.GREEN, fill=u.GREEN_FILL, lw=1.4, zorder=5)
    ax3.text(0.92, 0.25, r"$da_\perp$", color=u.GREEN, fontsize=10.5)
    ax3.text(-0.1, 0.56, r"$\vec{J} = d\vec{I}/da_\perp$", color=u.RED_DARK, fontsize=10, ha="center")
    ax3.text(0, -0.95, r"$\mathrm{Units:\ A/m}^2$", fontsize=9.5, color=u.SLATE, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-concept-currents")


def fig_biot_savart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.1), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: General Biot-Savart geometry
    ax1.set_xlim(-1.9, 2.3)
    ax1.set_ylim(-1.4, 1.7)
    ax1.text(0.2, 1.50, r"$\mathrm{Biot-Savart\ Geometry}$", fontsize=11,
             fontweight="bold", color=u.DARK, ha="center")

    # Origin O
    ax1.plot(-1.5, -1.0, "o", color=u.DARK, ms=4)
    ax1.text(-1.68, -1.15, r"$O$", fontsize=11, color=u.DARK)

    # Wire curve
    ts = np.linspace(-1.0, 1.1, 100)
    wx = -0.3 + 0.55 * ts
    wy = -0.6 + 0.65 * ts + 0.25 * np.sin(2.0 * ts)
    ax1.plot(wx, wy, color=u.RED_DARK, lw=2.3, zorder=3)
    # Current arrow along wire
    idx = 52
    dx = wx[idx + 5] - wx[idx]
    dy = wy[idx + 5] - wy[idx]
    u.arrow(ax1, (wx[idx], wy[idx]), (wx[idx] + 2.5 * dx, wy[idx] + 2.5 * dy), color=u.RED, lw=2.4, zorder=5)
    ax1.text(wx[idx] - 0.34, wy[idx] + 0.40, r"$I\,d\vec{l}'$", color=u.RED, fontsize=11, fontweight="bold")

    # Source r' and field point r
    r_p = (wx[idx], wy[idx])
    r_f = (1.45, 0.72)
    ax1.plot(*r_f, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax1.text(r_f[0] + 0.12, r_f[1] + 0.08, r"$P(\vec{r})$", color=u.BLUE, fontsize=11)

    u.arrow(ax1, (-1.5, -1.0), r_p, color=u.SLATE, lw=1.4, mutation_scale=10)
    ax1.text(-0.98, -0.95, r"$\vec{r}'$", color=u.SLATE, fontsize=11)
    u.arrow(ax1, (-1.5, -1.0), r_f, color=u.SLATE, lw=1.4, mutation_scale=10)
    ax1.text(0.10, 0.56, r"$\vec{r}$", color=u.SLATE, fontsize=11)
    u.arrow(ax1, r_p, r_f, color=u.GREEN, lw=1.8, mutation_scale=11, zorder=5)
    ax1.text(0.82, -0.05, r"$\vec{r} - \vec{r}'$", color=u.GREEN, fontsize=10.5, fontweight="bold")

    # Right: Straight wire segment theta_1, theta_2
    ax2.set_xlim(-2.1, 2.1)
    ax2.set_ylim(-1.4, 1.7)
    ax2.text(0, 1.50, r"$\mathrm{Straight\ Wire\ Segment}$", fontsize=11,
             fontweight="bold", color=u.DARK, ha="center")

    # Horizontal wire at y = -0.75 from x1=-1.45 to x2=1.15
    ax2.plot([-1.45, 1.15], [-0.75, -0.75], color=u.RED_DARK, lw=2.6, zorder=4)
    u.arrow(ax2, (-0.35, -0.75), (0.35, -0.75), color=u.RED, lw=2.4, zorder=5)
    ax2.text(0.45, -1.03, r"$I$", color=u.RED, fontsize=11.5, fontweight="bold")
    # Dashed extension
    ax2.plot([-1.85, -1.45], [-0.75, -0.75], ls=":", color=u.MUTED, lw=1.1)
    ax2.plot([1.15, 1.75], [-0.75, -0.75], ls=":", color=u.MUTED, lw=1.1)

    # Field point P at (0, 0.85)
    P = (0.0, 0.85)
    ax2.plot(*P, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax2.text(0.12, 0.92, r"$P$", color=u.BLUE, fontsize=11.5, fontweight="bold")
    # Perpendicular s
    ax2.plot([0, 0], [-0.75, 0.85], ls="--", color=u.DARK, lw=1.2)
    u.right_angle(ax2, (0, -0.75), 0.13, 0.13, color=u.DARK)
    ax2.text(0.08, 0.05, r"$s$", color=u.DARK, fontsize=11)

    # Rays to ends
    ax2.plot([0, -1.45], [0.85, -0.75], color=u.GREEN, lw=1.4)
    ax2.plot([0, 1.15], [0.85, -0.75], color=u.GREEN, lw=1.4)
    t1 = np.degrees(np.arctan2(-1.6, -1.45))  # from P to (-1.45,-0.75) -> ~ -132 deg
    t2 = np.degrees(np.arctan2(-1.6, 1.15))   # ~ -54 deg
    u.angle_arc(ax2, P, 0.44, t1, -90, label=r"$\theta_1$", label_pos=(-0.22, 0.28), color=u.GREEN, fontsize=10.5)
    u.angle_arc(ax2, P, 0.60, -90, t2, label=r"$\theta_2$", label_pos=(0.24, 0.14), color=u.GREEN, fontsize=10.5)
    ax2.text(0, -1.28, r"$B = \frac{\mu_0 I}{4\pi s}(\sin\theta_2 - \sin\theta_1)$", fontsize=10,
             color=u.DARK, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-concept-biot-savart")


def fig_ampere():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.1), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Arbitrary Amperian loop C and currents piercing S
    ax1.set_xlim(-2.0, 2.0)
    ax1.set_ylim(-1.5, 1.7)
    ax1.text(0, 1.50, r"$\mathrm{Amp\grave{e}re's\ Law:}\ \oint \vec{B}\cdot d\vec{l}=\mu_0 I_{\mathrm{enc}}$",
             fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")

    # Tilted loop C
    th = np.linspace(0, 2 * np.pi, 200)
    lx = 1.25 * np.cos(th) + 0.12 * np.sin(2 * th)
    ly = 0.55 * np.sin(th) + 0.08 * np.cos(th)
    ax1.fill(lx, ly, color=u.BLUE_FILL, alpha=0.55, zorder=2)
    ax1.plot(lx, ly, color=u.BLUE, lw=2.2, zorder=4)
    # Arrow on loop (CCW)
    u.arrow(ax1, (lx[35], ly[35]), (lx[42], ly[42]), color=u.BLUE, lw=2.2, mutation_scale=12, zorder=5)
    ax1.text(1.32, 0.18, r"$\mathcal{C}$", color=u.BLUE, fontsize=12, fontweight="bold")
    ax1.text(-1.25, 0.45, r"$d\vec{l}$", color=u.BLUE, fontsize=11)

    # Currents piercing surface (plus outside)
    for cx, dy, lbl in [(-0.4, 1.0, r"$I_1$"), (0.3, 0.9, r"$I_2$")]:
        ax1.plot([cx, cx], [-1.05, 0.0], color=u.RED_DARK, lw=1.6, ls="--", zorder=1)
        ax1.plot([cx, cx], [0.0, dy], color=u.RED_DARK, lw=2.2, zorder=5)
        u.arrow(ax1, (cx, 0.25), (cx, 0.78), color=u.RED, lw=2.2, mutation_scale=11, zorder=6)
        ax1.text(cx + 0.13, dy - 0.12, lbl, color=u.RED, fontsize=10.5)
    # Unenclosed wire
    ax1.plot([1.65, 1.65], [-1.05, 0.95], color=u.MUTED, lw=1.8, ls="-")
    u.arrow(ax1, (1.65, 0.2), (1.65, 0.75), color=u.MUTED, lw=1.8, mutation_scale=10)
    ax1.text(1.78, 0.45, r"$I_3$", color=u.MUTED, fontsize=10)
    ax1.text(0, -1.28, r"$I_{\mathrm{enc}} = I_1 + I_2$", fontsize=10, color=u.RED_DARK, ha="center")

    # Right: Infinite Solenoid cross-section & Amperian rectangle
    ax2.set_xlim(-2.0, 2.0)
    ax2.set_ylim(-1.5, 1.7)
    ax2.text(0, 1.50, r"$\mathrm{Solenoid\ Amperian\ Loop}$", fontsize=10.5,
             fontweight="bold", color=u.DARK, ha="center")

    # Top row dots (out), bottom row crosses (in)
    xs_coil = np.linspace(-1.4, 1.4, 9)
    for xw in xs_coil:
        ax2.add_patch(Circle((xw, 0.58), 0.085, fc="white", ec=u.RED, lw=1.2, zorder=4))
        ax2.plot(xw, 0.58, "o", color=u.RED, ms=2.5, zorder=5)
        ax2.add_patch(Circle((xw, -0.58), 0.085, fc="white", ec=u.RED, lw=1.2, zorder=4))
        ax2.plot([xw - 0.05, xw + 0.05], [-0.63, -0.53], color=u.RED, lw=1.2, zorder=5)
        ax2.plot([xw - 0.05, xw + 0.05], [-0.53, -0.63], color=u.RED, lw=1.2, zorder=5)

    # Interior uniform B lines
    for yb in [-0.24, 0.0, 0.24]:
        u.arrow(ax2, (-1.5, yb), (1.5, yb), color=u.GREEN, lw=1.4, mutation_scale=10, zorder=2)
    ax2.text(1.55, 0.0, r"$\vec{B}=\mu_0 nI\hat{z}$", color=u.GREEN, fontsize=10, va="center")

    # Amperian rectangle
    rect = Rectangle((-0.75, 0.08), 1.5, 1.0, fc="none", ec=u.BLUE, lw=2.0, ls="--", zorder=6)
    ax2.add_patch(rect)
    u.arrow(ax2, (-0.15, 0.08), (0.35, 0.08), color=u.BLUE, lw=2.0, mutation_scale=11, zorder=7)
    ax2.text(0.0, 1.20, r"$B_{\mathrm{out}} = 0$", color=u.BLUE, fontsize=10, ha="center")
    ax2.text(0.0, -1.25, r"$BL = \mu_0(nL)I$", color=u.DARK, fontsize=10, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-concept-ampere")


def fig_vector_potential():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.1), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Magnetostatic boundary conditions across K sheet
    ax1.set_xlim(-2.0, 2.0)
    ax1.set_ylim(-1.45, 1.7)
    ax1.text(0, 1.50, r"$\mathrm{Magnetostatic\ Boundary\ Conditions}$", fontsize=10.5,
             fontweight="bold", color=u.DARK, ha="center")

    # Surface current sheet
    ax1.fill_between([-1.75, 1.75], -0.10, 0.10, color=u.BLUE_FILL, alpha=0.85, zorder=2)
    ax1.plot([-1.75, 1.75], [0.10, 0.10], color=u.BLUE, lw=1.2)
    ax1.plot([-1.75, 1.75], [-0.10, -0.10], color=u.BLUE, lw=1.2)
    for xk in np.linspace(-1.2, 1.2, 5):
        ax1.add_patch(Circle((xk, 0.0), 0.075, fc="white", ec=u.RED, lw=1.2, zorder=4))
        ax1.plot(xk, 0.0, "o", color=u.RED, ms=2.4, zorder=5)
    ax1.text(1.42, 0.22, r"$\vec{K}$", color=u.RED, fontsize=11, fontweight="bold")

    # Normal n_hat
    u.arrow(ax1, (-1.4, 0.10), (-1.4, 0.72), color=u.DARK, lw=1.4, mutation_scale=10, zorder=5)
    ax1.text(-1.26, 0.62, r"$\hat{n}$", color=u.DARK, fontsize=11)

    # B_below and B_above showing jump in parallel component
    u.arrow(ax1, (-0.1, -0.95), (0.85, -0.30), color=u.GREEN, lw=2.0, mutation_scale=11, zorder=5)
    ax1.text(0.55, -0.82, r"$\vec{B}_{\mathrm{below}}$", color=u.GREEN, fontsize=10.5)
    u.arrow(ax1, (-0.1, 0.22), (-0.75, 0.95), color=u.GREEN, lw=2.0, mutation_scale=11, zorder=5)
    ax1.text(-0.65, 0.98, r"$\vec{B}_{\mathrm{above}}$", color=u.GREEN, fontsize=10.5)

    ax1.text(0, -1.28, r"$\Delta B_\perp = 0,\ \Delta \vec{B}_\parallel = \mu_0(\vec{K}\times\hat{n})$",
             fontsize=9.5, color=u.DARK, ha="center")

    # Right: Pure Magnetic Dipole field lines
    ax2.set_xlim(-2.0, 2.0)
    ax2.set_ylim(-1.45, 1.7)
    ax2.text(0, 1.50, r"$\mathrm{Pure\ Magnetic\ Dipole}\ \vec{m}$", fontsize=10.5,
             fontweight="bold", color=u.DARK, ha="center")

    # Field lines r = R_eq sin^2(theta)
    th = np.linspace(0.08, np.pi - 0.08, 220)
    for Req in [0.95, 1.65, 2.45]:
        r = Req * np.sin(th) ** 2
        for sgn in (+1, -1):
            xs = sgn * r * np.sin(th)
            ys = r * np.cos(th)
            mask = (np.abs(xs) <= 1.85) & (np.abs(ys) <= 1.25)
            ax2.plot(xs[mask], ys[mask], color=u.BLUE, lw=1.4, alpha=0.85, zorder=2)
        # Arrow at equator (theta = pi/2, field points down outside when m points up)
        if Req <= 1.7:
            u.arrow(ax2, (Req, 0.08), (Req, -0.10), color=u.BLUE, lw=1.4, mutation_scale=10, zorder=4)
            u.arrow(ax2, (-Req, 0.08), (-Req, -0.10), color=u.BLUE, lw=1.4, mutation_scale=10, zorder=4)

    # Central axis field line
    u.arrow(ax2, (0, -1.15), (0, 1.2), color=u.BLUE, lw=1.4, mutation_scale=10, zorder=2)
    # Dipole arrow m at origin
    u.arrow(ax2, (0, -0.22), (0, 0.30), color=u.RED, lw=2.8, mutation_scale=14, zorder=6)
    ax2.text(0.18, 0.08, r"$\vec{m}$", color=u.RED, fontsize=12, fontweight="bold")
    ax2.text(0, -1.32, r"$\vec{A}_{\mathrm{dip}} = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\hat{r}}{r^2}$",
             fontsize=9.8, color=u.DARK, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-concept-vector-potential")


if __name__ == "__main__":
    fig_lorentz_helical()
    fig_currents()
    fig_biot_savart()
    fig_ampere()
    fig_vector_potential()
    u.make_contact_sheet(
        [
            "ch5-concept-lorentz-helical",
            "ch5-concept-currents",
            "ch5-concept-biot-savart",
            "ch5-concept-ampere",
            "ch5-concept-vector-potential",
        ],
        "sheet_ch5_concepts",
        ncols=3,
    )
    print("Generated Chapter 5 concept diagrams.")
