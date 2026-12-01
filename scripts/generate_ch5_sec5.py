"""Generate Chapter 5 problems 5.39 - 5.62 diagrams (Review Problems)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def fig_p5_39():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.9, 1.9), ylim=(-1.45, 1.65))
    # Wire along z
    ax.plot([0, 0], [-1.3, 1.45], color=u.RED_DARK, lw=2.8, zorder=2)
    u.arrow(ax, (0, 0.8), (0, 1.38), color=u.RED, lw=2.6, mutation_scale=12, zorder=3)
    ax.text(-0.22, 1.18, r"$I$", color=u.RED, fontsize=11.5, fontweight="bold")

    # Helical path orbiting at constant radius s around wire
    t = np.linspace(0, 4.2 * np.pi, 350)
    s = 0.85
    hx = s * np.cos(t)
    hy = -0.95 + 0.16 * t + 0.18 * np.sin(t)
    ax.plot(hx, hy, color=u.BLUE, lw=2.1, zorder=4)

    t0 = 2.2 * np.pi
    px, py = s * np.cos(t0), -0.95 + 0.16 * t0 + 0.18 * np.sin(t0)
    ax.plot(px, py, "o", color=u.GREEN, ms=6, zorder=6)
    ax.text(px + 0.14, py, r"$q, m$", color=u.GREEN, fontsize=10.5)
    u.arrow(ax, (px, py), (0.08, py), color=u.DARK, lw=1.6, mutation_scale=10, zorder=5)
    ax.text(0.45, py - 0.18, r"$s=\mathrm{const}$", color=u.DARK, fontsize=9.6, ha="center")
    ax.text(0, -1.36, r"$\mathrm{Helix:}\ \dot{\phi}=\pm\frac{1}{s}\sqrt{\alpha\dot{z}}$",
            color=u.DARK, fontsize=9.6, ha="center")
    u.save_fig(fig, "ch5-p5-39")


def fig_p5_40():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Cross-section showing compressed negative core and thin positive outer shell
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.35, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{Pinch\ Cross\ Section}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, -0.05), 1.05, fc=u.RED_FILL, ec=u.RED, lw=1.6, zorder=2))
    ax1.add_patch(Circle((0, -0.05), 0.86, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6, ls="--", zorder=3))
    ax1.text(0, -0.05, r"$\rho_- = -\rho_+\gamma^2$", color=u.BLUE, fontsize=10, ha="center", zorder=5)
    ax1.text(0.75, 0.88, r"$+$", color=u.RED, fontsize=11, fontweight="bold")
    ax1.text(-0.75, -0.98, r"$+$", color=u.RED, fontsize=11, fontweight="bold")
    ax1.text(0, -1.25, r"$\mathrm{positive\ surface\ shell}$", color=u.RED_DARK, fontsize=9.2, ha="center")

    # Right: Force balance on negative carrier
    ax2.set_xlim(-1.6, 1.6)
    ax2.set_ylim(-1.35, 1.45)
    ax2.text(0, 1.28, r"$\mathrm{Radial\ Equilibrium}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.plot([-1.4, 1.4], [0.0, 0.0], ls=":", color=u.SLATE, lw=1.1)
    ax2.text(1.35, 0.10, r"$\mathrm{axis}$", color=u.SLATE, fontsize=9, ha="right")
    ax2.add_patch(Circle((0, 0.45), 0.11, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4, zorder=5))
    ax2.text(0, 0.45, r"$-$", color=u.BLUE, fontsize=11, fontweight="bold", ha="center", va="center", zorder=6)
    u.arrow(ax2, (0, 0.56), (0, 1.05), color=u.RED, lw=2.0, mutation_scale=11, zorder=5)
    ax2.text(0.14, 0.85, r"$q\vec{E}$", color=u.RED, fontsize=10.5)
    u.arrow(ax2, (0, 0.34), (0, -0.15), color=u.GREEN, lw=2.0, mutation_scale=11, zorder=5)
    ax2.text(0.14, 0.08, r"$q(\vec{v}\times\vec{B})$", color=u.GREEN, fontsize=10.5)
    ax2.text(0, -0.75, r"$\vec{E} = -(\vec{v}\times\vec{B})$", color=u.DARK, fontsize=10.5, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-40")


def fig_p5_41():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.7, 1.7)
        ax.set_ylim(-1.35, 1.45)

    for ax, title, bot_sign, top_sign, v_dir, vh_txt in [
        (ax1, r"$\mathrm{(a)}\ q>0\ \mathrm{Carriers}$", "+", "-", +1, r"$V_{\mathrm{bot}}>V_{\mathrm{top}}$"),
        (ax2, r"$\mathrm{(b)}\ q<0\ \mathrm{Carriers}$", "-", "+", -1, r"$V_{\mathrm{top}}>V_{\mathrm{bot}}$"),
    ]:
        ax.text(0, 1.28, title, fontsize=10, fontweight="bold", color=u.DARK, ha="center")
        ax.add_patch(Rectangle((-1.35, -0.55), 2.7, 1.10, fc=u.METAL_LIGHT, ec=u.DARK, lw=1.6, zorder=2))
        # B out of page
        ax.add_patch(Circle((-1.10, 0.82), 0.08, fc="white", ec=u.BLUE, lw=1.2))
        ax.plot(-1.10, 0.82, "o", color=u.BLUE, ms=2.5)
        ax.text(-0.92, 0.82, r"$\vec{B}$", color=u.BLUE, fontsize=10.5, va="center")
        # Current I right
        u.arrow(ax, (-0.25, 0.82), (0.55, 0.82), color=u.RED, lw=1.8, mutation_scale=10)
        ax.text(0.72, 0.82, r"$I$", color=u.RED, fontsize=10.5, va="center")

        # Thickness t
        u.double_arrow(ax, (1.50, -0.55), (1.50, 0.55), color=u.DARK, lw=1.1)
        ax.text(1.58, 0.0, r"$t$", color=u.DARK, fontsize=10.5, va="center")

        # Charge accumulation on top and bottom
        for xq in [-0.7, 0.0, 0.7]:
            ax.text(xq, 0.40, top_sign, color=u.BLUE if top_sign == "-" else u.RED, fontsize=12, fontweight="bold", ha="center", va="center")
            ax.text(xq, -0.40, bot_sign, color=u.RED if bot_sign == "+" else u.BLUE, fontsize=12, fontweight="bold", ha="center", va="center")

        # Carrier velocity and downward magnetic deflection
        u.arrow(ax, (-0.3 * v_dir, 0.0), (0.4 * v_dir, 0.0), color=u.GREEN, lw=1.8, mutation_scale=10, zorder=5)
        ax.text(0.45 * v_dir, 0.14, r"$\vec{v}$", color=u.GREEN, fontsize=10, ha="center")
        u.arrow(ax, (0.0, 0.0), (0.0, -0.28), color=u.PURPLE, lw=1.6, mutation_scale=9, zorder=5)
        ax.text(0.0, -1.02, r"$V_H=vBt,\ $" + vh_txt, color=u.DARK, fontsize=9.2, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-41")


def fig_p5_42():
    fig, ax = u.setup_ax(figsize=(5.5, 3.1), xlim=(-2.1, 2.2), ylim=(-1.35, 1.55))
    # Field region x > -0.1
    ax.add_patch(Rectangle((-0.1, -1.15), 2.1, 2.4, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.3, ls="--", alpha=0.45, zorder=1))
    for bx in [0.45, 1.35]:
        for by in [-0.65, 0.05, 0.75]:
            ax.add_patch(Circle((bx, by), 0.065, fc="white", ec=u.BLUE, lw=1.0, zorder=2))
            ax.plot(bx, by, "o", color=u.BLUE, ms=2.2, zorder=3)
    ax.text(1.75, 1.05, r"$\vec{B}$", color=u.BLUE, fontsize=11.5, fontweight="bold")

    # Irregular closed wire loop partly in field
    t = np.linspace(0, 2 * np.pi, 220)
    wx = -0.15 + 1.25 * np.cos(t) + 0.18 * np.sin(2 * t)
    wy = 0.05 + 0.85 * np.sin(t) + 0.14 * np.cos(3 * t)
    ax.plot(wx, wy, color=u.RED_DARK, lw=2.3, zorder=4)
    u.arrow(ax, (wx[15], wy[15]), (wx[25], wy[25]), color=u.RED, lw=2.3, mutation_scale=11, zorder=5)
    ax.text(-1.55, 0.72, r"$I$", color=u.RED, fontsize=11.5, fontweight="bold")

    # Entry & exit intersections at x = -0.1
    idx_in = np.where((wx[:-1] <= -0.1) & (wx[1:] >= -0.1))[0]
    idx_out = np.where((wx[:-1] >= -0.1) & (wx[1:] <= -0.1))[0]
    p_bot = (wx[idx_in[0]], wy[idx_in[0]]) if len(idx_in) else (-0.1, -0.78)
    p_top = (wx[idx_out[0]], wy[idx_out[0]]) if len(idx_out) else (-0.1, 0.88)
    ax.plot(*p_bot, "o", color=u.GREEN, ms=5.5, zorder=6)
    ax.plot(*p_top, "o", color=u.GREEN, ms=5.5, zorder=6)
    u.arrow(ax, p_bot, p_top, color=u.GREEN, lw=2.0, ls="-", mutation_scale=11, zorder=5)
    ax.text(-0.28, 0.05, r"$\vec{w}$", color=u.GREEN, fontsize=11.5, fontweight="bold", ha="right")
    ax.text(0.85, -0.95, r"$\vec{F}=I(\vec{w}\times\vec{B})$", color=u.DARK, fontsize=10, ha="center")

    u.save_fig(fig, "ch5-p5-42")


def fig_p5_43():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.9, 2.0), ylim=(-1.35, 1.45))
    R = 1.05
    ax.add_patch(Circle((0, 0), R, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6, ls="--", alpha=0.45, zorder=1))
    ax.add_patch(Circle((0, 0), 0.56, fc=u.RED_FILL, ec=u.RED, lw=1.0, ls=":", alpha=0.55, zorder=2))
    ax.text(0.0, 0.78, r"$\Phi=0$", color=u.BLUE, fontsize=10, ha="center")
    ax.text(-0.92, -0.82, r"$r=R$", color=u.BLUE, fontsize=10)

    # Curved spiral path inside (r < R) emerging along purely radial ray for r > R
    s = np.linspace(0, 1.0, 120)
    th = 0.9 * np.sin(np.pi * s) + 0.45 * s
    px = R * s * np.cos(th)
    py = R * s * np.sin(th)
    ax.plot(px, py, color=u.DARK, lw=2.2, zorder=4)
    # Purely radial continuation after exit at angle th[-1] = 0.45 rad
    ex, ey = px[-1], py[-1]
    u.arrow(ax, (ex, ey), (1.75 * np.cos(0.45), 1.75 * np.sin(0.45)), color=u.GREEN, lw=2.2, mutation_scale=12, zorder=5)
    ax.plot([0, ex], [0, ey], ls=":", color=u.GREEN, lw=1.2, zorder=3)
    ax.plot(0, 0, "o", color=u.RED, ms=5, zorder=6)
    ax.plot(ex, ey, "o", color=u.GREEN, ms=5, zorder=6)
    ax.text(1.42, 0.90, r"$\mathrm{radial\ exit}\ (L=0)$", color=u.GREEN, fontsize=9.8)

    u.save_fig(fig, "ch5-p5-43")


def fig_p5_44():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.75, 1.85), ylim=(-1.35, 1.45))
    R = 1.00
    # North & south hemispheres slightly visually separated or equatorial line
    th_n = np.linspace(0, np.pi, 100)
    ax.fill(R * np.cos(th_n), R * np.sin(th_n), color=u.RED_FILL, alpha=0.65, zorder=2)
    ax.plot(R * np.cos(th_n), R * np.sin(th_n), color=u.RED_DARK, lw=1.8, zorder=3)
    ax.fill(R * np.cos(th_n), -R * np.sin(th_n), color=u.BLUE_FILL, alpha=0.65, zorder=2)
    ax.plot(R * np.cos(th_n), -R * np.sin(th_n), color=u.BLUE, lw=1.8, zorder=3)
    ax.plot([-R, R], [0, 0], color=u.DARK, lw=1.4, ls="--", zorder=4)
    u.arrow(ax, (0, -1.2), (0, 1.3), color=u.SLATE, lw=1.1, mutation_scale=10, zorder=3)
    ax.text(0.10, 1.22, r"$\vec{\omega}$", color=u.SLATE, fontsize=11)

    # Attraction arrows
    u.arrow(ax, (0.42, 0.55), (0.42, 0.12), color=u.DARK, lw=2.2, mutation_scale=12, zorder=6)
    u.arrow(ax, (0.42, -0.55), (0.42, -0.12), color=u.DARK, lw=2.2, mutation_scale=12, zorder=6)
    ax.text(1.08, 0.45, r"$\vec{F}_N = -\frac{\pi}{4}\mu_0\sigma^2\omega^2 R^4\hat{z}$", color=u.RED_DARK, fontsize=9.2)
    ax.text(-1.12, -0.60, r"$\vec{B}_{\mathrm{ave}}$", color=u.GREEN, fontsize=10.5, ha="right")

    u.save_fig(fig, "ch5-p5-44")


def fig_p5_45():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.8, 2.0), ylim=(-1.35, 1.60))
    # Cone vertex at origin with q_m monopole
    # Axis +z along Q
    u.arrow(ax, (0, -0.25), (0, 1.48), color=u.SLATE, lw=1.3, mutation_scale=10, zorder=2)
    ax.text(0.08, 1.38, r"$\vec{Q}\ (\hat{z})$", color=u.BLUE, fontsize=11, fontweight="bold")
    u.arrow(ax, (0, 0), (0, 0.85), color=u.BLUE, lw=2.3, mutation_scale=12, zorder=5)

    # Cone sides
    th = np.radians(34)
    h = 1.25
    ax.plot([0, h * np.sin(th)], [0, h * np.cos(th)], color=u.DARK, lw=1.6, zorder=3)
    ax.plot([0, -h * np.sin(th)], [0, h * np.cos(th)], color=u.DARK, lw=1.6, zorder=3)
    u.draw_ellipse_ring(ax, 0, h * np.cos(th), h * np.sin(th), 0.16, color=u.DARK, fill=u.AMBER_FILL, lw=1.3, alpha=0.45, zorder=2)
    u.angle_arc(ax, (0, 0), 0.42, 56, 90, label=r"$\theta$", label_pos=(0.14, 0.62), color=u.DARK, fontsize=10.5)

    # Monopole q_m at apex
    ax.add_patch(Circle((0, 0), 0.11, fc=u.PURPLE_FILL, ec=u.PURPLE, lw=1.5, zorder=6))
    ax.text(0, -0.32, r"$q_m$", color=u.PURPLE, fontsize=11, fontweight="bold", ha="center")

    # Geodesic-like curved orbit on cone
    t = np.linspace(-0.85, 0.85, 120)
    r_orb = 0.75 / np.cos(0.75 * t)
    ox = r_orb * np.sin(th) * np.sin(t)
    oy = r_orb * np.cos(th) - 0.10 * np.cos(t)
    mask = (oy <= 1.20) & (np.abs(ox) <= 0.72)
    ax.plot(ox[mask], oy[mask], color=u.RED, lw=2.2, zorder=5)
    ax.text(0.88, 0.65, r"$\theta=\mathrm{const}$", color=u.RED, fontsize=10)
    ax.text(0, -1.15, r"$r(\phi)=\frac{A}{\cos[(\phi-\phi_0)\sin\theta]}$", color=u.DARK, fontsize=10, ha="center")

    u.save_fig(fig, "ch5-p5-45")


def fig_p5_46():
    fig, ax = u.setup_ax(figsize=(5.4, 3.1), xlim=(-1.9, 2.2), ylim=(-1.35, 1.45))
    # Cross-section of infinite solenoid in xy plane (radius R)
    R = 0.90
    ax.add_patch(Circle((0, 0), R, fc=u.BLUE_FILL, ec=u.RED_DARK, lw=2.4, alpha=0.5, zorder=2))
    # Azimuthal K arrows on rim
    u.arrow(ax, (0, R), (-0.28, R), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax.text(-0.35, R + 0.14, r"$\vec{K}=nI\hat{\phi}$", color=u.RED, fontsize=10)
    ax.plot([0, 0.90 * np.cos(2.3)], [0, 0.90 * np.sin(2.3)], color=u.DARK, lw=1.2)
    ax.text(-0.42, 0.40, r"$R$", color=u.DARK, fontsize=10.5)

    # Interior vs exterior field points
    ax.plot(0.45, 0, "o", color=u.GREEN, ms=5, zorder=6)
    ax.text(0.42, -0.22, r"$s<R$", color=u.GREEN, fontsize=9.5, ha="center")
    ax.plot(1.55, 0, "o", color=u.BLUE, ms=5, zorder=6)
    ax.text(1.62, -0.22, r"$s>R$", color=u.BLUE, fontsize=9.5, ha="center")
    # Source point on rim and vector r_vec
    sp = (R * np.cos(0.95), R * np.sin(0.95))
    ax.plot(*sp, "o", color=u.RED, ms=4.5, zorder=6)
    ax.plot([0, 1.85], [0, 0], ls="--", color=u.SLATE, lw=1.0)
    u.arrow(ax, sp, (1.55, 0), color=u.SLATE, lw=1.2, ls="--", mutation_scale=9)
    ax.text(1.12, 0.48, r"$d$", color=u.SLATE, fontsize=10)
    ax.text(0, -1.20, r"$B_z = \frac{\mu_0 K}{2}\left(1 + \frac{R^2-s^2}{|R^2-s^2|}\right)$", color=u.DARK, fontsize=9.8, ha="center")

    u.save_fig(fig, "ch5-p5-46")


def fig_p5_47():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.8), dpi=160)
    # Left: Two Helmholtz coils at z = -d/2 and +d/2
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(-1.6, 1.6)
    ax1.set_ylim(-1.35, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{Helmholtz\ Coils}\ (d=R)$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    u.draw_ellipse_ring(ax1, -0.55, 0, 0.28, 0.85, color=u.RED_DARK, fill=u.RED_FILL, lw=2.2, alpha=0.45)
    u.draw_ellipse_ring(ax1, 0.55, 0, 0.28, 0.85, color=u.RED_DARK, fill=u.RED_FILL, lw=2.2, alpha=0.45)
    ax1.plot([-1.35, 1.35], [0, 0], ls="--", color=u.SLATE, lw=1.1)
    u.double_arrow(ax1, (-0.55, -1.05), (0.55, -1.05), color=u.DARK, lw=1.2)
    ax1.text(0, -1.24, r"$d = R$", color=u.DARK, fontsize=10, ha="center")
    ax1.plot(0, 0, "o", color=u.BLUE, ms=5, zorder=6)
    ax1.text(0.06, 0.14, r"$0$", color=u.BLUE, fontsize=10)
    ax1.text(-0.55, 0.96, r"$R,\ I$", color=u.RED_DARK, fontsize=9.8, ha="center")
    ax1.text(0.55, 0.96, r"$R,\ I$", color=u.RED_DARK, fontsize=9.8, ha="center")

    # Right: Normalized B(z) comparison for d/R = 0.5, 1.0 (Helmholtz), 2.0
    z = np.linspace(-2.0, 2.0, 300)
    def bz_norm(d):
        raw = (1 + (z + d/2)**2)**(-1.5) + (1 + (z - d/2)**2)**(-1.5)
        b0 = 2 * (1 + (d/2)**2)**(-1.5)
        return raw / b0

    ax2.plot(z, bz_norm(0.5), color=u.AMBER, lw=1.8, ls="--", label=r"$d=0.5R$")
    ax2.plot(z, bz_norm(1.0), color=u.BLUE, lw=2.4, label=r"$d=R\ (\mathrm{flat})$")
    ax2.plot(z, bz_norm(2.0), color=u.RED, lw=1.8, ls=":", label=r"$d=2.0R$")
    ax2.set_title(r"$B(z)/B(0)$", fontsize=10, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$z/R$", fontsize=10)
    ax2.set_ylim(0.2, 1.25)
    ax2.legend(fontsize=8.5, frameon=True)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-47")


def fig_p5_48():
    fig, ax = u.setup_ax(figsize=(5.4, 3.1), xlim=(-1.8, 1.9), ylim=(-1.15, 1.75))
    u.draw_ellipse_ring(ax, 0, -0.35, 1.25, 0.42, color=u.DARK, fill=u.BLUE_FILL, lw=1.8, alpha=0.55)
    u.draw_ellipse_ring(ax, 0, -0.35, 0.72, 0.24, color=u.RED, fill="none", lw=2.6)
    ax.plot([0, 0], [-0.35, 1.55], ls="--", color=u.SLATE, lw=1.1)
    u.arrow(ax, (0, 1.2), (0, 1.58), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(0.12, 1.48, r"$z$", color=u.SLATE, fontsize=11)

    P = (0.0, 0.95)
    ax.plot(*P, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(0.12, 0.98, r"$P(0,0,z)$", color=u.BLUE, fontsize=10.5)
    ax.plot([0, 0.72], [-0.35, -0.35], color=u.RED, lw=1.3)
    ax.text(0.38, -0.26, r"$r'$", color=u.RED, fontsize=10.5)
    ax.plot([0.72, 0], [-0.35, 0.95], color=u.GREEN, lw=1.3)
    ax.text(0.55, 0.35, r"$\sqrt{r'^2+z^2}$", color=u.GREEN, fontsize=9.2)
    ax.text(-1.45, -0.82, r"$\sigma,\ \omega,\ R$", color=u.DARK, fontsize=10)

    u.save_fig(fig, "ch5-p5-48")


def fig_p5_49():
    fig, ax = u.setup_ax(figsize=(5.4, 3.1), xlim=(-1.9, 2.0), ylim=(-1.15, 1.75))
    u.draw_ellipse_ring(ax, 0, -0.35, 1.25, 0.42, color=u.RED_DARK, fill=u.RED_FILL, lw=2.2, alpha=0.45)
    u.arrow(ax, (0.15, -0.77), (0.48, -0.73), color=u.RED, lw=2.2, mutation_scale=11)
    ax.plot([0, 0], [-0.35, 1.55], ls="--", color=u.SLATE, lw=1.1)
    ax.text(-0.14, 1.48, r"$z$", color=u.SLATE, fontsize=11)
    u.arrow(ax, (0, -0.35), (1.75, -0.35), color=u.SLATE, lw=1.1, mutation_scale=10)
    ax.text(1.78, -0.35, r"$y$", color=u.SLATE, fontsize=11, va="center")

    # Off-axis field point (0, y, z)
    P = (1.15, 1.05)
    sp = (-0.75, -0.05)
    ax.plot(*P, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(P[0] + 0.10, P[1] + 0.06, r"$P(0,y,z)$", color=u.BLUE, fontsize=10.5)
    ax.plot(*sp, "o", color=u.RED, ms=5, zorder=6)
    ax.text(sp[0] - 0.12, sp[1] + 0.14, r"$\vec{r}'$", color=u.RED, fontsize=10.5, ha="right")
    u.arrow(ax, sp, P, color=u.GREEN, lw=1.7, mutation_scale=11, zorder=5)
    ax.text(0.05, 0.78, r"$\mathscr{r}=\vec{r}-\vec{r}'$", color=u.GREEN, fontsize=10.2)

    u.save_fig(fig, "ch5-p5-49")


def fig_p5_50():
    fig, ax = u.setup_ax(figsize=(5.8, 3.0), xlim=(-2.65, 2.65), ylim=(-1.35, 1.45))
    # Loop 1 left, Loop 2 right
    t = np.linspace(0, 2 * np.pi, 160)
    ax.plot(-1.25 + 0.58 * np.cos(t), 0.72 * np.sin(t) + 0.1 * np.sin(2 * t), color=u.RED_DARK, lw=2.2)
    u.arrow(ax, (-1.25, 0.72), (-1.45, 0.70), color=u.RED, lw=2.2, mutation_scale=11)
    ax.text(-1.25, -0.98, r"$\mathrm{Loop\ 1}\ (I_1)$", color=u.RED_DARK, fontsize=10, ha="center")

    ax.plot(1.25 + 0.58 * np.cos(t), 0.72 * np.sin(t) - 0.1 * np.cos(2 * t), color=u.BLUE, lw=2.2)
    u.arrow(ax, (1.25, 0.62), (1.05, 0.60), color=u.BLUE, lw=2.2, mutation_scale=11)
    ax.text(1.25, -0.98, r"$\mathrm{Loop\ 2}\ (I_2)$", color=u.BLUE, fontsize=10, ha="center")

    p1 = (-0.67, 0.12)
    p2 = (0.68, -0.10)
    u.arrow(ax, p1, p2, color=u.GREEN, lw=1.8, mutation_scale=11, zorder=5)
    ax.text(0.0, 0.16, r"$\vec{\mathscr{r}}=\vec{r}_2-\vec{r}_1$", color=u.GREEN, fontsize=10, ha="center")
    u.arrow(ax, (1.83, 0.0), (2.45, 0.0), color=u.DARK, lw=1.8, mutation_scale=10)
    ax.text(2.15, 0.18, r"$\vec{F}_2$", color=u.DARK, fontsize=10.5, ha="center")
    u.arrow(ax, (-1.83, 0.0), (-2.45, 0.0), color=u.DARK, lw=1.8, mutation_scale=10)
    ax.text(-2.15, 0.18, r"$\vec{F}_1=-\vec{F}_2$", color=u.DARK, fontsize=10.5, ha="center")

    u.save_fig(fig, "ch5-p5-50")


def fig_p5_51():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: (c) Lituus spiral r = a/sqrt(theta)
    ax1.set_xlim(-1.4, 2.0)
    ax1.set_ylim(-1.35, 1.45)
    ax1.text(0.3, 1.28, r"$\mathrm{(c)\ Lituus}\ r(\theta)=a/\sqrt{\theta}$", fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    th = np.linspace(0.28, 2 * np.pi, 220)
    r = 0.85 / np.sqrt(th)
    ax1.plot(r * np.cos(th), r * np.sin(th), color=u.RED_DARK, lw=2.2)
    ax1.plot([0.85 / np.sqrt(2 * np.pi), r[0] * np.cos(th[0])], [0, 0], color=u.RED_DARK, lw=2.2)
    ax1.plot(0, 0, "o", color=u.BLUE, ms=5)
    ax1.text(-0.18, -0.14, r"$O$", color=u.BLUE, fontsize=10.5)

    # Right: (d) Conic ellipse with focus at origin r(theta) = p/(1 + e cos theta)
    ax2.set_xlim(-1.8, 1.4)
    ax2.set_ylim(-1.35, 1.45)
    ax2.text(-0.2, 1.28, r"$\mathrm{(d)\ Conic}\ r=\frac{p}{1+e\cos\theta}$", fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    th2 = np.linspace(0, 2 * np.pi, 200)
    r2 = 0.65 / (1 + 0.52 * np.cos(th2))
    ax2.plot(r2 * np.cos(th2), r2 * np.sin(th2), color=u.GREEN, lw=2.2)
    ax2.plot(0, 0, "o", color=u.BLUE, ms=5)
    ax2.text(0.10, -0.15, r"$O\ (\mathrm{focus})$", color=u.BLUE, fontsize=9.8)
    ax2.text(-0.6, -1.18, r"$B=\frac{\mu_0 I}{2p}$", color=u.DARK, fontsize=10, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-51")


def fig_p5_52():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.25, 1.35))
    # Two analogy boxes side by side
    ax.add_patch(FancyBboxPatch((-3.0, -0.95), 2.75, 1.95, boxstyle="round,pad=0.06,rounding_size=0.14",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6))
    ax.text(-1.62, 0.68, r"$\mathrm{(a)\ Magnetostatic\ Duality}$", ha="center", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax.text(-1.62, 0.15, r"$(\nabla\cdot\vec{A}=0,\ \nabla\times\vec{A}=\vec{B})$", ha="center", fontsize=9.2, color=u.BLUE)
    ax.text(-1.62, -0.48, r"$\vec{A}=\frac{1}{4\pi}\int \frac{\vec{B}\times\hat{\mathscr{r}}}{\mathscr{r}^2}\,d\tau'$", ha="center", fontsize=9.8, color=u.DARK)

    ax.add_patch(FancyBboxPatch((0.25, -0.95), 2.75, 1.95, boxstyle="round,pad=0.06,rounding_size=0.14",
                                fc=u.RED_FILL, ec=u.RED, lw=1.6))
    ax.text(1.62, 0.68, r"$\mathrm{(b)\ Electrostatic\ Duality}$", ha="center", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax.text(1.62, 0.15, r"$\vec{P} \to -\varepsilon_0\vec{E}$", ha="center", fontsize=9.5, color=u.RED_DARK)
    ax.text(1.62, -0.48, r"$V=-\frac{1}{4\pi}\int \frac{\vec{E}\cdot\hat{\mathscr{r}}}{\mathscr{r}^2}\,d\tau'$", ha="center", fontsize=9.8, color=u.DARK)

    u.save_fig(fig, "ch5-p5-52")


def fig_p5_53():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # (b) Rectangular loop (a <= s <= b, height w) in plane containing wire
    ax1.set_xlim(-0.5, 2.2)
    ax1.set_ylim(-1.25, 1.45)
    ax1.text(0.85, 1.28, r"$\mathrm{(b)\ Path\ Dependence}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax1.plot([0, 0], [-1.05, 1.15], color=u.RED_DARK, lw=2.6)
    u.arrow(ax1, (0, 0.4), (0, 0.95), color=u.RED, lw=2.5, mutation_scale=11)
    ax1.text(-0.18, 0.75, r"$I$", color=u.RED, fontsize=11, fontweight="bold")
    a, b, w = 0.55, 1.45, 1.05
    ax1.add_patch(Rectangle((a, -w/2), b-a, w, fc=u.BLUE_FILL, ec=u.BLUE, lw=2.0, alpha=0.5))
    u.arrow(ax1, (a, -0.15), (a, 0.25), color=u.BLUE, lw=2.0, mutation_scale=11)
    u.arrow(ax1, (b, 0.25), (b, -0.15), color=u.BLUE, lw=2.0, mutation_scale=11)
    ax1.text(a, -w/2 - 0.22, r"$a$", color=u.DARK, fontsize=10, ha="center")
    ax1.text(b, -w/2 - 0.22, r"$b$", color=u.DARK, fontsize=10, ha="center")
    ax1.text(b + 0.14, 0, r"$w$", color=u.DARK, fontsize=10, va="center")

    # (c)-(d) Radial scaling path lambda r
    ax2.set_xlim(-0.5, 2.2)
    ax2.set_ylim(-1.25, 1.45)
    ax2.text(0.85, 1.28, r"$\mathrm{(c\mathrm{-}d)\ Radial\ Scaling}\ \lambda\vec{r}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.plot(0, -0.5, "o", color=u.DARK, ms=4.5)
    ax2.text(-0.14, -0.60, r"$O$", color=u.DARK, fontsize=10)
    u.arrow(ax2, (0, -0.5), (1.65, 0.65), color=u.GREEN, lw=2.0, mutation_scale=11)
    ax2.plot(1.65, 0.65, "o", color=u.BLUE, ms=5)
    ax2.text(1.72, 0.68, r"$\vec{r}$", color=u.BLUE, fontsize=10.5)
    ax2.plot(0.99, 0.19, "o", color=u.RED, ms=4.5)
    ax2.text(0.95, 0.35, r"$\lambda\vec{r}$", color=u.RED, fontsize=10.2)
    ax2.text(0.85, -1.05, r"$\vec{A}=-\vec{r}\times\int_0^1 \lambda\vec{B}(\lambda\vec{r})\,d\lambda$", color=u.DARK, fontsize=9.2, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-53")


def fig_p5_54():
    fig, ax = plt.subplots(figsize=(5.6, 2.8), dpi=160)
    # Magnetic scalar potential U(r, theta=0) across spinning spherical shell r=R
    r_in = np.linspace(0, 1.0, 80)
    r_out = np.linspace(1.0, 2.6, 120)
    # In units of mu0 sigma omega R^2 / 3: U_in = -2 r, U_out = +1/r^2
    ax.plot(r_in, -2.0 * r_in, color=u.BLUE, lw=2.4, label=r"$r<R:\ U_{\mathrm{in}}\propto -r\cos\theta$")
    ax.plot(r_out, 1.0 / (r_out**2), color=u.RED, lw=2.4, label=r"$r>R:\ U_{\mathrm{out}}\propto \cos\theta/r^2$")
    ax.plot([1.0, 1.0], [-2.0, 1.0], ls=":", color=u.GREEN, lw=1.6, label=r"$\Delta U\ \mathrm{at}\ r=R\ (\vec{K}\neq 0)$")
    ax.axhline(0, color=u.SLATE, lw=0.8)
    ax.set_xlabel(r"$r/R$", fontsize=10)
    ax.set_ylabel(r"$U / (\frac{1}{3}\mu_0\sigma\omega R^2\cos\theta)$", fontsize=9.0)
    ax.set_title(r"$\mathrm{Spinning\ Shell\ Scalar\ Potential\ Jump}$", fontsize=10, fontweight="bold", color=u.DARK)
    ax.legend(fontsize=8.3, loc="lower right", frameon=True)
    ax.grid(alpha=0.25)
    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-54")


def fig_p5_55():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.8), dpi=160)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(-1.8, 1.8)
    ax1.set_ylim(-1.25, 1.35)
    ax1.text(0, 1.15, r"$\mathrm{Potential\ Hierarchy}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax1.text(0, 0.55, r"$\vec{W} \to \vec{A}=\nabla\times\vec{W} \to \vec{B}=\nabla\times\vec{A}$",
             fontsize=9.6, color=u.BLUE, ha="center")
    ax1.text(0, -0.25, r"$\nabla\cdot\vec{W}=0,\quad \nabla^2\vec{W}=-\vec{B}$", fontsize=9.6, color=u.DARK, ha="center")
    ax1.text(0, -0.85, r"$\vec{W}(\vec{r})=\frac{1}{4\pi}\int\frac{\vec{B}(\vec{r}')}{\mathscr{r}}\,d\tau'$", fontsize=9.8, color=u.GREEN, ha="center")

    s_in = np.linspace(0, 1.0, 80)
    s_out = np.linspace(1.0, 2.5, 120)
    w_in = -0.25 * s_in**2
    w_out = -0.25 * (1.0 + 2.0 * np.log(s_out))
    ax2.plot(s_in, w_in, color=u.RED, lw=2.3, label=r"$s<R$")
    ax2.plot(s_out, w_out, color=u.BLUE, lw=2.3, label=r"$s>R$")
    ax2.axvline(1.0, ls="--", color=u.SLATE, lw=0.9)
    ax2.set_title(r"$W_z(s) / (\mu_0 n I R^2)\ \mathrm{for\ Solenoid}$", fontsize=9.5, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$s/R$", fontsize=10)
    ax2.legend(fontsize=8.8, frameon=True)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-55")


def fig_p5_56():
    fig, ax = u.setup_ax(figsize=(5.4, 3.0), xlim=(-2.0, 2.0), ylim=(-1.35, 1.45))
    t = np.linspace(0, 2 * np.pi, 180)
    vx = 1.45 * np.cos(t) + 0.14 * np.sin(2 * t)
    vy = 0.92 * np.sin(t) + 0.10 * np.cos(3 * t)
    ax.fill(vx, vy, color=u.GREEN_FILL, alpha=0.5, zorder=2)
    ax.plot(vx, vy, color=u.GREEN, lw=2.2, zorder=3)
    ax.text(0, 0.30, r"$\mathcal{V}:\ \vec{J}\ \mathrm{given}$", color=u.DARK, fontsize=10.5, ha="center")
    ax.text(0, -0.15, r"$\nabla\times\vec{B}_3=0 \Rightarrow \vec{B}_1=\vec{B}_2$", color=u.BLUE, fontsize=10, ha="center")
    ax.text(0, -1.18, r"$\mathcal{S}=\partial\mathcal{V}:\ \vec{A}\ \mathrm{or}\ \vec{B}\ \mathrm{specified}$", color=u.GREEN, fontsize=10, ha="center")
    u.save_fig(fig, "ch5-p5-56")


def fig_p5_57():
    fig, ax = u.setup_ax(figsize=(5.4, 3.4), xlim=(-2.1, 2.1), ylim=(-1.65, 1.65))
    # Streamplot for dipole m = -z_hat + uniform B0 = +z_hat (flux-free sphere r = R = 1.0)
    # In units where R^3 = mu0 m0 / (2 pi B0) = 1: psi = 0.5 * B0 * rho^2 * (1 - 1/r^3)
    # Actually let's compute exact B = B0 z_hat - (1/2)*(m/r^3 -> (2 cos th r_hat + sin th th_hat))
    x = np.linspace(-2.0, 2.0, 90)
    z = np.linspace(-1.55, 1.55, 90)
    X, Z = np.meshgrid(x, z)
    r = np.hypot(X, Z)
    r = np.where(r < 0.22, 0.22, r)
    # B_x = -(3 X Z)/(2 r^5), B_z = 1 - (3 Z^2 - r^2)/(2 r^5)
    Bx = -(3.0 * X * Z) / (2.0 * r**5)
    Bz = 1.0 - (3.0 * Z**2 - r**2) / (2.0 * r**5)
    ax.streamplot(X, Z, Bx, Bz, color=u.BLUE, density=1.25, linewidth=1.2, arrowsize=1.0, zorder=2)

    # Flux-free sphere r = 1.0
    ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=u.RED, lw=2.2, ls="--", zorder=5))
    # Central dipole -m0 z_hat
    u.arrow(ax, (0, 0.24), (0, -0.24), color=u.RED_DARK, lw=2.6, mutation_scale=12, zorder=6)
    bbox_w = dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88)
    ax.text(0.16, -0.10, r"$\vec{m}$", color=u.RED_DARK, fontsize=11, fontweight="bold", bbox=bbox_w, zorder=7)
    ax.text(-1.12, 0.92, r"$B_r=0\ \mathrm{on}\ r=R$", color=u.RED, fontsize=9.6, ha="right", bbox=bbox_w, zorder=7)
    ax.text(1.45, 1.32, r"$\vec{B}_0$", color=u.BLUE, fontsize=11, fontweight="bold", bbox=bbox_w, zorder=7)

    u.save_fig(fig, "ch5-p5-57")


def fig_p5_58():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.8), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.25, 1.45)

    # Ring (Q, M, R)
    ax1.text(0, 1.25, r"$\mathrm{(a)\ Ring}\ (Q,M,R)$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    u.draw_ellipse_ring(ax1, 0, -0.1, 1.0, 0.35, color=u.RED_DARK, fill="none", lw=3.2)
    u.arrow(ax1, (0, -0.1), (0, 0.95), color=u.BLUE, lw=2.0, mutation_scale=11)
    ax1.text(0.14, 0.65, r"$\vec{m},\ \vec{L}$", color=u.BLUE, fontsize=10.5)
    ax1.text(0, -1.05, r"$g = \frac{m}{L} = \frac{Q}{2M}$", color=u.DARK, fontsize=10, ha="center")

    # Uniform spinning sphere sliced into rings
    ax2.text(0, 1.25, r"$\mathrm{(b)\ Sphere\ of\ Rings}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, -0.05), 0.88, fc=u.BLUE_FILL, ec=u.DARK, lw=1.5, alpha=0.45))
    u.draw_ellipse_ring(ax2, 0, 0.25, 0.82, 0.14, color=u.RED, fill=u.RED_FILL, lw=1.8, alpha=0.75)
    u.draw_ellipse_ring(ax2, 0, -0.35, 0.82, 0.14, color=u.RED, fill=u.RED_FILL, lw=1.8, alpha=0.75)
    u.arrow(ax2, (0, -1.05), (0, 1.05), color=u.BLUE, lw=1.8, mutation_scale=10)
    ax2.text(0, -1.18, r"$d\vec{m}=\frac{Q}{2M}d\vec{L}$", color=u.DARK, fontsize=10, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-58")


def fig_p5_59():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.35, 1.45)

    # (a) Currents inside sphere
    ax1.text(0, 1.28, r"$\mathrm{(a)\ Internal\ Currents}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, -0.05), 0.92, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6, ls="--", alpha=0.45))
    u.draw_ellipse_ring(ax1, 0, -0.05, 0.48, 0.20, color=u.RED_DARK, fill="none", lw=2.2)
    u.arrow(ax1, (0, -0.05), (0, 0.62), color=u.RED, lw=2.2, mutation_scale=11)
    ax1.text(0.14, 0.42, r"$\vec{m}$", color=u.RED, fontsize=11, fontweight="bold")
    ax1.text(0, -1.22, r"$\vec{B}_{\mathrm{ave}}=\frac{\mu_0}{4\pi}\frac{2\vec{m}}{R^3}$", color=u.DARK, fontsize=9.8, ha="center")

    # (b) Currents outside sphere
    ax2.text(0, 1.28, r"$\mathrm{(b)\ External\ Currents}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, -0.05), 0.78, fc=u.GREEN_FILL, ec=u.GREEN, lw=1.6, ls="--", alpha=0.45))
    ax2.plot(0, -0.05, "o", color=u.DARK, ms=4.5)
    ax2.text(0.12, -0.18, r"$0$", color=u.DARK, fontsize=10)
    # External current loop
    u.draw_ellipse_ring(ax2, 1.05, 0.35, 0.35, 0.55, color=u.RED_DARK, fill="none", lw=2.2)
    u.arrow(ax2, (1.05, 0.90), (0.85, 0.85), color=u.RED, lw=2.0, mutation_scale=10)
    ax2.text(1.15, -0.35, r"$\vec{J}_{\mathrm{ext}}$", color=u.RED_DARK, fontsize=10)
    ax2.text(0, -1.22, r"$\vec{B}_{\mathrm{ave}}=\vec{B}(0)$", color=u.DARK, fontsize=10, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-59")


def fig_p5_60():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.9, 1.9), ylim=(-1.45, 1.55))
    R = 0.85
    ax.add_patch(Circle((0, 0), R, fc=u.AMBER_FILL, ec=u.DARK, lw=1.8, alpha=0.55, zorder=2))
    # Dipole lines outside + upward lines inside
    th = np.linspace(0.08, np.pi - 0.08, 180)
    for Req in [1.45, 2.25]:
        r = Req * np.sin(th) ** 2
        for sgn in (+1, -1):
            xs = sgn * r * np.sin(th)
            ys = r * np.cos(th)
            m = (r >= R) & (np.abs(xs) <= 1.75) & (np.abs(ys) <= 1.35)
            ax.plot(xs[m], ys[m], color=u.BLUE, lw=1.4, zorder=3)
    u.arrow(ax, (0, -1.25), (0, 1.38), color=u.BLUE, lw=1.8, mutation_scale=11, zorder=4)
    ax.text(0.14, 1.25, r"$\vec{B}_{\mathrm{ave}}=\frac{\mu_0 Q\omega}{10\pi R}\hat{z}$", color=u.BLUE, fontsize=9.8)
    ax.text(-1.20, 0.88, r"$r>R:\ \mathrm{pure\ dipole}$", color=u.DARK, fontsize=9.5, ha="right")
    ax.text(0.42, -0.25, r"$R$", color=u.DARK, fontsize=10)
    u.save_fig(fig, "ch5-p5-60")


def fig_p5_61():
    fig, ax = u.setup_ax(figsize=(5.4, 3.1), xlim=(-1.9, 2.1), ylim=(-1.35, 1.45))
    # Tiny current loop at origin showing strong upward flux inside + downward return around outside
    u.draw_ellipse_ring(ax, 0, 0, 0.38, 0.14, color=u.RED_DARK, fill=u.RED_FILL, lw=2.2, zorder=4)
    for x0 in [-0.14, 0.0, 0.14]:
        u.arrow(ax, (x0, -0.25), (x0, 0.35), color=u.RED, lw=2.0, mutation_scale=10, zorder=5)
    # Dashed sphere of radius R enclosing it
    ax.add_patch(Circle((0, 0), 1.05, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5, ls="--", alpha=0.35, zorder=1))
    ax.text(0.95, 0.78, r"$R$", color=u.BLUE, fontsize=10.5)
    # Dipole return arcs outside tiny loop
    th = np.linspace(0.25, np.pi - 0.25, 140)
    for Req in [0.95, 1.55]:
        r = Req * np.sin(th) ** 2
        for sgn in (+1, -1):
            ax.plot(sgn * r * np.sin(th), r * np.cos(th), color=u.BLUE, lw=1.3, alpha=0.75, zorder=2)
    ax.text(0, -1.20, r"$\mathrm{Contact\ term:}\ +\frac{2\mu_0}{3}\vec{m}\,\delta^3(\vec{r})$", color=u.RED_DARK, fontsize=10, ha="center")
    u.save_fig(fig, "ch5-p5-61")


def fig_p5_62():
    fig, ax = u.setup_ax(figsize=(5.5, 3.2), xlim=(-1.4, 2.4), ylim=(-1.35, 1.45))
    # Vertical spinning rod radius R (narrow), length L (-L/2 to L/2) on z axis
    ax.add_patch(Rectangle((-0.14, -0.95), 0.28, 1.90, fc=u.AMBER_FILL, ec=u.DARK, lw=1.6, zorder=3))
    ax.plot([0, 0], [-1.25, 1.35], ls="--", color=u.SLATE, lw=1.0, zorder=2)
    u.arrow(ax, (0, 1.0), (0, 1.38), color=u.SLATE, lw=1.2, mutation_scale=10, zorder=2)
    ax.text(-0.18, 1.28, r"$z$", color=u.SLATE, fontsize=11)
    # Slice dz' at z'
    ax.add_patch(Rectangle((-0.14, 0.35), 0.28, 0.14, fc=u.RED_FILL, ec=u.RED, lw=1.5, zorder=4))
    ax.text(-0.28, 0.42, r"$dz'$", color=u.RED, fontsize=10, ha="right", va="center")
    ax.text(-0.26, 0.92, r"$+L/2$", color=u.DARK, fontsize=9.5, ha="right")
    ax.text(-0.26, -0.95, r"$-L/2$", color=u.DARK, fontsize=9.5, ha="right")

    # Field point at (s, 0, 0)
    P = (1.75, 0.0)
    ax.plot(*P, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(1.85, -0.05, r"$P(s,0,0),\ s\gg R$", color=u.BLUE, fontsize=9.8)
    ax.plot([0, 1.75], [0, 0], ls="--", color=u.DARK, lw=1.2)
    ax.text(0.88, -0.20, r"$s$", color=u.DARK, fontsize=10.5, ha="center")
    ax.plot([0, 1.75], [0.42, 0.0], color=u.GREEN, lw=1.4)
    ax.text(0.95, 0.32, r"$\mathscr{r}$", color=u.GREEN, fontsize=10.5)
    u.save_fig(fig, "ch5-p5-62")


if __name__ == "__main__":
    funcs = [
        fig_p5_39, fig_p5_40, fig_p5_41, fig_p5_42, fig_p5_43, fig_p5_44,
        fig_p5_45, fig_p5_46, fig_p5_47, fig_p5_48, fig_p5_49, fig_p5_50,
        fig_p5_51, fig_p5_52, fig_p5_53, fig_p5_54, fig_p5_55, fig_p5_56,
        fig_p5_57, fig_p5_58, fig_p5_59, fig_p5_60, fig_p5_61, fig_p5_62,
    ]
    names = [f"ch5-p5-{i:02d}" for i in range(39, 63)]
    for fn in funcs:
        fn()
    u.make_contact_sheet(names[:12], "sheet_ch5_sec5_a", ncols=3)
    u.make_contact_sheet(names[12:], "sheet_ch5_sec5_b", ncols=3)
    print("Generated Chapter 5 problems 5.39 - 5.62.")
