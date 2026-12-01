"""Generate Chapter 1 problems 1.1 - 1.28 diagrams (§1.1 - §1.2)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def fig_p1_01():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Coplanar triangle projection
    ax1.set_xlim(-0.4, 2.9)
    ax1.set_ylim(-0.6, 1.75)
    ax1.text(1.25, 1.56, r"$\mathrm{(1)\ Coplanar\ Projections}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    u.arrow(ax1, (0, 0), (2.6, 0), color=u.SLATE, lw=1.4, mutation_scale=10)
    ax1.text(2.65, -0.05, r"$\vec{A}$", color=u.SLATE, fontsize=11)
    P1 = (1.15, 0.72)
    P2 = (2.15, 1.22)
    u.arrow(ax1, (0, 0), P1, color=u.BLUE, lw=2.0, mutation_scale=11)
    u.arrow(ax1, P1, P2, color=u.GREEN, lw=2.0, mutation_scale=11)
    u.arrow(ax1, (0, 0), P2, color=u.RED, lw=2.2, mutation_scale=11)
    ax1.plot([P1[0], P1[0]], [0, P1[1]], ls="--", color=u.MUTED, lw=1.0)
    ax1.plot([P2[0], P2[0]], [0, P2[1]], ls="--", color=u.MUTED, lw=1.0)
    ax1.text(0.45, 0.52, r"$\vec{B}$", color=u.BLUE, fontsize=10.5)
    ax1.text(1.55, 1.12, r"$\vec{C}$", color=u.GREEN, fontsize=10.5)
    ax1.text(1.25, 0.42, r"$\vec{B}+\vec{C}$", color=u.RED, fontsize=10.5)
    ax1.text(1.10, -0.35, r"$\mathrm{proj}_{\vec{A}}(\vec{B}+\vec{C})=\mathrm{proj}_{\vec{A}}\vec{B}+\mathrm{proj}_{\vec{A}}\vec{C}$",
             color=u.DARK, fontsize=8.8, ha="center")

    # Right: General 3D rigid 90-deg rotation in plane perp to A
    ax2.set_xlim(-1.6, 1.7)
    ax2.set_ylim(-0.6, 1.75)
    ax2.text(0.05, 1.56, r"$\mathrm{(2)\ Rotation\ in\ Plane}\ \perp\vec{A}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, 0.15), 0.10, fc="white", ec=u.DARK, lw=1.2))
    ax2.plot(0, 0.15, "o", color=u.DARK, ms=2.5)
    ax2.text(-0.22, 0.0, r"$\vec{A}$", color=u.DARK, fontsize=10.5)
    bperp = (0.85, 0.25)
    cperp = (0.35, 0.85)
    sperp = (bperp[0] + cperp[0], bperp[1] + cperp[1])
    u.arrow(ax2, (0, 0.15), (bperp[0], 0.15 + bperp[1]), color=u.BLUE, lw=1.8, mutation_scale=10)
    u.arrow(ax2, (0, 0.15), (sperp[0], 0.15 + sperp[1]), color=u.RED, lw=1.8, mutation_scale=10)
    # 90 deg rotated
    u.arrow(ax2, (0, 0.15), (-bperp[1], 0.15 + bperp[0]), color=u.BLUE, lw=1.8, ls="--", mutation_scale=10)
    u.arrow(ax2, (0, 0.15), (-sperp[1], 0.15 + sperp[0]), color=u.RED, lw=1.8, ls="--", mutation_scale=10)
    ax2.text(-0.85, 1.15, r"$90^\circ\ \mathrm{CCW}$", color=u.SLATE, fontsize=9.2)
    ax2.text(0.05, -0.35, r"$\mathrm{rot}_{90^\circ}(\vec{B}_\perp+\vec{C}_\perp)=\vec{A}\times\vec{B}+\vec{A}\times\vec{C}$",
             color=u.DARK, fontsize=8.8, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-01")


def fig_p1_02():
    fig, ax = u.setup_ax(figsize=(5.6, 2.9), xlim=(-2.3, 2.3), ylim=(-1.35, 1.45))
    ax.add_patch(FancyBboxPatch((-2.1, 0.15), 1.9, 1.05, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5))
    ax.text(-1.15, 0.86, r"$(\vec{A}\times\vec{B})\times\vec{C}$", ha="center", fontsize=10.5, fontweight="bold", color=u.BLUE)
    ax.text(-1.15, 0.42, r"$(\hat{x}\times\hat{x})\times\hat{y} = \mathbf{0}$", ha="center", fontsize=10, color=u.DARK)

    ax.add_patch(FancyBboxPatch((0.2, 0.15), 1.9, 1.05, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.RED_FILL, ec=u.RED, lw=1.5))
    ax.text(1.15, 0.86, r"$\vec{A}\times(\vec{B}\times\vec{C})$", ha="center", fontsize=10.5, fontweight="bold", color=u.RED_DARK)
    ax.text(1.15, 0.42, r"$\hat{x}\times(\hat{x}\times\hat{y}) = -\hat{y}$", ha="center", fontsize=10, color=u.DARK)

    ax.text(0, -0.55, r"$\mathbf{0} \neq -\hat{y}\ \Rightarrow\ \mathrm{Non\mathrm{-}Associative!}$",
            fontsize=11, fontweight="bold", color=u.DARK, ha="center")
    u.save_fig(fig, "ch1-p1-02")


def fig_p1_03():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.4, 2.1), ylim=(-1.0, 1.95))
    # Isometric projection of unit cube [0,1]^3
    def proj(x, y, z):
        return (y - 0.55 * x, z - 0.35 * x)

    pts = { (x, y, z): proj(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1) }
    edges = [
        ((0,0,0),(1,0,0)), ((0,0,0),(0,1,0)), ((0,0,0),(0,0,1)),
        ((1,0,0),(1,1,0)), ((1,0,0),(1,0,1)),
        ((0,1,0),(1,1,0)), ((0,1,0),(0,1,1)),
        ((0,0,1),(1,0,1)), ((0,0,1),(0,1,1)),
        ((1,1,0),(1,1,1)), ((1,0,1),(1,1,1)), ((0,1,1),(1,1,1)),
    ]
    for p1, p2 in edges:
        ls = "--" if p1 == (0,0,0) else "-"
        ax.plot([pts[p1][0], pts[p2][0]], [pts[p1][1], pts[p2][1]], color=u.SLATE, lw=1.3, ls=ls, zorder=2)

    # Diagonal B: (0,0,0) -> (1,1,1) and Diagonal A: (0,0,1) -> (1,1,0)
    u.arrow(ax, pts[(0,0,0)], pts[(1,1,1)], color=u.BLUE, lw=2.3, mutation_scale=12, zorder=5)
    u.arrow(ax, pts[(0,0,1)], pts[(1,1,0)], color=u.RED, lw=2.3, mutation_scale=12, zorder=5)
    mid = proj(0.5, 0.5, 0.5)
    ax.plot(*mid, "o", color=u.DARK, ms=4.5, zorder=6)
    ax.text(pts[(1,1,1)][0] + 0.12, pts[(1,1,1)][1] + 0.12, r"$\vec{B}=(1,1,1)$", color=u.BLUE, fontsize=10)
    ax.text(pts[(1,1,0)][0] + 0.08, pts[(1,1,0)][1] - 0.14, r"$\vec{A}=(1,1,-1)$", color=u.RED, fontsize=10)
    ax.text(mid[0] - 0.35, mid[1] + 0.25, r"$\theta=70.5^\circ$", color=u.DARK, fontsize=10, fontweight="bold", ha="right")
    u.save_fig(fig, "ch1-p1-03")


def fig_p1_04():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.4, 2.3), ylim=(-1.1, 2.2))
    # Axes
    O = (0, 0)
    ax.plot([0, 0], [0, 1.9], color=u.SLATE, lw=1.2)
    ax.plot([0, 1.9], [0, 0], color=u.SLATE, lw=1.2)
    ax.plot([0, -0.95], [0, -0.75], color=u.SLATE, lw=1.2)
    ax.text(-0.14, 1.85, r"$z$", color=u.SLATE, fontsize=11)
    ax.text(1.95, 0, r"$y$", color=u.SLATE, fontsize=11, va="center")
    ax.text(-1.10, -0.82, r"$x$", color=u.SLATE, fontsize=11)

    p1 = (-0.52, -0.41)   # (1,0,0)
    p2 = (1.15, 0.0)      # (0,2,0)
    p3 = (0.0, 1.55)      # (0,0,3)
    tri = Polygon([p1, p2, p3], fc=u.BLUE_FILL, ec=u.BLUE, lw=1.8, alpha=0.55, zorder=3)
    ax.add_patch(tri)
    u.arrow(ax, p1, p2, color=u.RED, lw=2.0, mutation_scale=11, zorder=5)
    u.arrow(ax, p1, p3, color=u.GREEN, lw=2.0, mutation_scale=11, zorder=5)
    c = ((p1[0]+p2[0]+p3[0])/3, (p1[1]+p2[1]+p3[1])/3)
    u.arrow(ax, c, (c[0] + 0.65, c[1] + 0.45), color=u.DARK, lw=2.2, mutation_scale=12, zorder=6)
    ax.text(c[0] + 0.72, c[1] + 0.48, r"$\hat{n}$", color=u.DARK, fontsize=11.5, fontweight="bold")
    ax.text(p1[0] - 0.14, p1[1] - 0.20, r"$(1,0,0)$", color=u.DARK, fontsize=9.5, ha="right")
    ax.text(p2[0] + 0.08, p2[1] - 0.22, r"$(0,2,0)$", color=u.DARK, fontsize=9.5)
    ax.text(p3[0] + 0.10, p3[1] + 0.06, r"$(0,0,3)$", color=u.DARK, fontsize=9.5)
    ax.text(0.45, -0.38, r"$\vec{A}$", color=u.RED, fontsize=10.5)
    ax.text(-0.45, 0.65, r"$\vec{B}$", color=u.GREEN, fontsize=10.5)
    u.save_fig(fig, "ch1-p1-04")


def fig_p1_05():
    fig, ax = u.setup_ax(figsize=(5.5, 3.0), xlim=(-2.1, 2.2), ylim=(-1.35, 1.55))
    # Tilted plane spanned by B and C
    plane = Polygon([(-1.7, -0.55), (0.85, -0.55), (1.75, 0.45), (-0.80, 0.45)],
                    fc=u.BLUE_FILL, ec=u.BLUE, lw=1.2, alpha=0.45, zorder=1)
    ax.add_patch(plane)
    u.arrow(ax, (-0.1, -0.1), (1.05, -0.20), color=u.BLUE, lw=2.2, mutation_scale=11, zorder=4)
    u.arrow(ax, (-0.1, -0.1), (0.35, 0.35), color=u.GREEN, lw=2.2, mutation_scale=11, zorder=4)
    ax.text(1.12, -0.25, r"$\vec{B}$", color=u.BLUE, fontsize=11)
    ax.text(0.40, 0.40, r"$\vec{C}$", color=u.GREEN, fontsize=11)
    # B x C upward normal
    u.arrow(ax, (-0.1, -0.1), (-0.1, 1.05), color=u.SLATE, lw=1.8, mutation_scale=10, zorder=5)
    ax.text(-0.02, 1.05, r"$\vec{B}\times\vec{C}$", color=u.SLATE, fontsize=10.5)
    # Resultant A x (B x C) lies back in the plane!
    u.arrow(ax, (-0.1, -0.1), (-1.15, -0.35), color=u.RED, lw=2.4, mutation_scale=12, zorder=6)
    ax.text(-1.25, -0.55, r"$\vec{A}\times(\vec{B}\times\vec{C})=\vec{B}(\vec{A}\cdot\vec{C})-\vec{C}(\vec{A}\cdot\vec{B})$",
            color=u.RED_DARK, fontsize=9.2, ha="left")
    u.save_fig(fig, "ch1-p1-05")


def fig_p1_06():
    fig, ax = u.setup_ax(figsize=(6.0, 2.8), xlim=(-3.0, 3.0), ylim=(-1.3, 1.4))
    ax.text(0, 1.15, r"$\mathrm{Jacobi\ Identity:}\ \sum_{\mathrm{cyc}}\vec{A}\times(\vec{B}\times\vec{C}) = \mathbf{0}$",
            fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.75, -0.15), 5.5, 0.88, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.AMBER_FILL, ec=u.AMBER, lw=1.5))
    ax.text(0, 0.29, r"$\vec{A}\times(\vec{B}\times\vec{C}) - (\vec{A}\times\vec{B})\times\vec{C} = \vec{A}(\vec{B}\cdot\vec{C}) - \vec{C}(\vec{A}\cdot\vec{B}) = \mathbf{0}$",
            ha="center", va="center", fontsize=10, color=u.DARK)
    ax.add_patch(FancyBboxPatch((-2.75, -1.15), 2.55, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.3))
    ax.text(-1.47, -0.79, r"$\vec{A}\ \parallel\ \vec{C}\ (\mathrm{or\ }0)$", ha="center", va="center", fontsize=9.8, color=u.BLUE)
    ax.add_patch(FancyBboxPatch((0.20, -1.15), 2.55, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10",
                                fc=u.GREEN_FILL, ec=u.GREEN, lw=1.3))
    ax.text(1.47, -0.79, r"$\vec{B}\perp\vec{A}\ \mathrm{and}\ \vec{B}\perp\vec{C}$", ha="center", va="center", fontsize=9.8, color=u.GREEN)
    u.save_fig(fig, "ch1-p1-06")


def fig_p1_07():
    fig, ax = u.setup_ax(figsize=(5.4, 3.0), xlim=(-0.6, 2.6), ylim=(-0.55, 1.85))
    O = (0, 0)
    rp = (0.75, 1.30)   # (2,8,7) schematic
    rf = (2.05, 0.85)   # (4,6,8) schematic
    ax.plot(*O, "o", color=u.DARK, ms=4.5)
    ax.text(-0.18, -0.15, r"$O$", color=u.DARK, fontsize=10.5)
    u.arrow(ax, O, rp, color=u.RED, lw=1.8, mutation_scale=10)
    u.arrow(ax, O, rf, color=u.BLUE, lw=1.8, mutation_scale=10)
    u.arrow(ax, rp, rf, color=u.GREEN, lw=2.3, mutation_scale=12)
    ax.text(rp[0], rp[1] + 0.14, r"$\vec{r}'=(2,8,7)$", color=u.RED_DARK, fontsize=9.8, ha="center")
    ax.text(rf[0] + 0.08, rf[1] - 0.18, r"$\vec{r}=(4,6,8)$", color=u.BLUE, fontsize=9.8)
    ax.text(1.52, 1.25, r"$\vec{\mathscr{r}}=(2,-2,1),\ \mathscr{r}=3$", color=u.GREEN, fontsize=9.8, fontweight="bold")
    u.save_fig(fig, "ch1-p1-07")


def fig_p1_08():
    fig, ax = u.setup_ax(figsize=(5.2, 3.1), xlim=(-1.1, 2.2), ylim=(-0.85, 1.85))
    u.arrow(ax, (0, 0), (1.85, 0), color=u.SLATE, lw=1.2, mutation_scale=10)
    u.arrow(ax, (0, 0), (0, 1.65), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(1.90, 0, r"$y$", color=u.SLATE, fontsize=11, va="center")
    ax.text(-0.14, 1.60, r"$z$", color=u.SLATE, fontsize=11)

    ph = np.radians(28)
    u.arrow(ax, (0, 0), (1.75 * np.cos(ph), 1.75 * np.sin(ph)), color=u.BLUE, lw=1.5, mutation_scale=10)
    u.arrow(ax, (0, 0), (-1.45 * np.sin(ph), 1.45 * np.cos(ph)), color=u.BLUE, lw=1.5, mutation_scale=10)
    ax.text(1.80 * np.cos(ph), 1.80 * np.sin(ph), r"$\bar{y}$", color=u.BLUE, fontsize=11)
    ax.text(-1.55 * np.sin(ph), 1.55 * np.cos(ph), r"$\bar{z}$", color=u.BLUE, fontsize=11)
    u.angle_arc(ax, (0, 0), 0.55, 0, 28, label=r"$\phi$", label_pos=(0.68, 0.16), color=u.BLUE, fontsize=10)

    # Vector A
    u.arrow(ax, (0, 0), (1.15, 1.25), color=u.RED, lw=2.3, mutation_scale=12, zorder=6)
    ax.text(1.22, 1.28, r"$\vec{A}$", color=u.RED, fontsize=11.5, fontweight="bold")
    ax.text(0.85, -0.55, r"$\bar{A}_y^2+\bar{A}_z^2 = A_y^2+A_z^2\ (R^T R=I)$", color=u.DARK, fontsize=9.8, ha="center")
    u.save_fig(fig, "ch1-p1-08")


def fig_p1_09():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.7, 1.7), ylim=(-1.35, 1.55))
    ax.text(0, 1.38, r"$\mathrm{View\ Down}\ (1,1,1)\ \mathrm{Axis}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(Circle((0, 0), 0.11, fc="white", ec=u.DARK, lw=1.3, zorder=5))
    ax.plot(0, 0, "o", color=u.DARK, ms=3, zorder=6)
    # 12 o'clock z (90 deg), 4 o'clock y (-30 deg), 8 o'clock x (210 deg)
    for ang, lbl, nl, c in [
        (90, "z", r"\bar{y}", u.BLUE),
        (-30, "y", r"\bar{x}", u.RED),
        (210, "x", r"\bar{z}", u.GREEN),
    ]:
        r = np.radians(ang)
        u.arrow(ax, (0, 0), (1.05 * np.cos(r), 1.05 * np.sin(r)), color=c, lw=2.2, mutation_scale=11)
        ax.text(1.26 * np.cos(r), 1.24 * np.sin(r), rf"${lbl}\to{nl}$", color=c, fontsize=10.5, ha="center", va="center")
    # Clockwise 120 deg arc
    ax.add_patch(Arc((0, 0), 0.72, 0.72, angle=0, theta1=-30, theta2=90, color=u.DARK, lw=1.6, ls="--"))
    u.arrow(ax, (0.36 * np.cos(np.radians(-20)), 0.36 * np.sin(np.radians(-20))),
            (0.36 * np.cos(np.radians(-30)), 0.36 * np.sin(np.radians(-30))), color=u.DARK, lw=1.6, mutation_scale=10)
    ax.text(0.56, 0.35, r"$120^\circ\ \mathrm{CW}$", color=u.DARK, fontsize=9.5)
    u.save_fig(fig, "ch1-p1-09")


def fig_p1_10():
    fig, ax = u.setup_ax(figsize=(6.4, 2.8), xlim=(-3.2, 3.2), ylim=(-1.25, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Spatial\ Inversion:}\ (x,y,z)\to(-x,-y,-z)$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    cards = [
        (-3.0, r"$\mathrm{Polar\ Vector}$", r"$\vec{A}\to -\vec{A}$", u.RED_FILL, u.RED),
        (-0.95, r"$\mathrm{Pseudovector}$", r"$\vec{A}\times\vec{B}\to +(\vec{A}\times\vec{B})$", u.BLUE_FILL, u.BLUE),
        (1.10, r"$\mathrm{Pseudoscalar}$", r"$\vec{A}\cdot(\vec{B}\times\vec{C})\to -\mathrm{same}$", u.AMBER_FILL, u.AMBER),
    ]
    for x, t, f, fc, ec in cards:
        ax.add_patch(FancyBboxPatch((x, -0.85), 1.9, 1.55, boxstyle="round,pad=0.05,rounding_size=0.12", fc=fc, ec=ec, lw=1.5))
        ax.text(x + 0.95, 0.30, t, ha="center", fontsize=9.8, fontweight="bold", color=u.DARK)
        ax.text(x + 0.95, -0.35, f, ha="center", fontsize=9.5, color=u.DARK)
    u.save_fig(fig, "ch1-p1-10")


def fig_p1_11():
    fig, ax = plt.subplots(figsize=(5.4, 2.9), dpi=160)
    x = np.linspace(-1.5, 1.5, 120)
    y = np.linspace(-1.5, 1.5, 120)
    X, Y = np.meshgrid(x, y)
    F = X**2 + Y**3
    cs = ax.contour(X, Y, F, levels=10, colors=u.BLUE, linewidths=1.1, alpha=0.65)
    gx = np.linspace(-1.1, 1.1, 6)
    gy = np.linspace(-1.1, 1.1, 6)
    GX, GY = np.meshgrid(gx, gy)
    ax.quiver(GX, GY, 2 * GX, 3 * GY**2, color=u.RED, scale=28, width=0.008)
    ax.set_title(r"$\mathrm{Slice}\ z=0:\ f=x^2+y^3\ \mathrm{contours\ and}\ \nabla f$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax.set_xlabel(r"$x$", fontsize=9.5)
    ax.set_ylabel(r"$y$", fontsize=9.5)
    ax.set_aspect("equal")
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-11")


def fig_p1_12():
    fig, ax = plt.subplots(figsize=(5.6, 3.2), dpi=160)
    x = np.linspace(-6.5, 3.0, 140)
    y = np.linspace(-1.5, 7.5, 140)
    X, Y = np.meshgrid(x, y)
    H = 10 * (2 * X * Y - 3 * X**2 - 4 * Y**2 - 18 * X + 28 * Y + 12)
    cf = ax.contourf(X, Y, H, levels=12, cmap="YlGnBu", alpha=0.45)
    ax.contour(X, Y, H, levels=12, colors=u.SLATE, linewidths=0.8, alpha=0.7)
    bbox_w = dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88)
    ax.plot(-2, 3, "*", color=u.RED, ms=11, zorder=6)
    ax.text(-2.0, 4.1, r"$\mathrm{Summit}\ (-2,3),\ 720\,\mathrm{ft}$", color=u.RED_DARK, fontsize=9.0, ha="center", fontweight="bold", bbox=bbox_w, zorder=7)
    ax.plot(1, 1, "o", color=u.BLUE, ms=5.5, zorder=6)
    u.arrow(ax, (1, 1), (-0.4, 2.4), color=u.RED, lw=2.2, mutation_scale=11, zorder=6)
    ax.text(1.35, 0.35, r"$(1,1)$", color=u.BLUE, fontsize=9.2, bbox=bbox_w, zorder=7)
    ax.text(0.55, 2.45, r"$\nabla h(1,1)\ (\mathrm{NW})$", color=u.RED_DARK, fontsize=9.0, bbox=bbox_w, zorder=7)
    ax.set_xlabel(r"$x\ (\mathrm{miles\ E})$", fontsize=9.5)
    ax.set_ylabel(r"$y\ (\mathrm{miles\ N})$", fontsize=9.5)
    ax.set_title(r"$\mathrm{South\ Hadley\ Hill\ Topography}$", fontsize=10, fontweight="bold", color=u.DARK)
    ax.set_aspect("equal")
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-12")


def fig_p1_13():
    fig, ax = u.setup_ax(figsize=(5.3, 3.0), xlim=(-1.9, 1.9), ylim=(-1.35, 1.45))
    ax.plot(-0.2, 0.0, "o", color=u.RED, ms=6, zorder=6)
    ax.text(-0.2, -0.22, r"$(x',y',z')$", color=u.RED_DARK, fontsize=10, ha="center")
    for r in [0.55, 0.95]:
        ax.add_patch(Circle((-0.2, 0.0), r, fc="none", ec=u.BLUE, lw=1.1, ls="--", alpha=0.6))
    P = (0.75 * np.cos(0.45) - 0.2, 0.75 * np.sin(0.45))
    ax.plot(*P, "o", color=u.BLUE, ms=5, zorder=6)
    ax.text(P[0] + 0.14, P[1] - 0.18, r"$(x,y,z)$", color=u.BLUE, fontsize=10)
    u.arrow(ax, P, (P[0] + 0.55 * np.cos(0.45), P[1] + 0.55 * np.sin(0.45)), color=u.GREEN, lw=2.0, mutation_scale=11)
    ax.text(P[0] + 0.48, P[1] + 0.38, r"$\nabla(\mathscr{r}^n)=n\mathscr{r}^{n-1}\hat{\mathscr{r}}$", color=u.GREEN, fontsize=9.8)
    u.save_fig(fig, "ch1-p1-13")


def fig_p1_14():
    fig, ax = u.setup_ax(figsize=(5.8, 2.8), xlim=(-2.8, 2.8), ylim=(-1.3, 1.4))
    ax.text(0, 1.15, r"$\mathrm{Gradient\ Transforms\ as\ a\ Vector\ Under\ Rotation}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.55, -0.75), 5.1, 1.55, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5))
    ax.text(0, 0.45, r"$\partial f/\partial\bar{y} = \cos\phi\,(\partial f/\partial y) + \sin\phi\,(\partial f/\partial z)$",
            ha="center", va="center", fontsize=10.2, color=u.DARK)
    ax.text(0, 0.02, r"$\partial f/\partial\bar{z} = -\sin\phi\,(\partial f/\partial y) + \cos\phi\,(\partial f/\partial z)$",
            ha="center", va="center", fontsize=10.2, color=u.DARK)
    ax.text(0, -0.48, r"$\Rightarrow\ \bar{\nabla}f = R\,(\nabla f)$", ha="center", fontsize=10.5, color=u.BLUE, fontweight="bold")
    u.save_fig(fig, "ch1-p1-14")


def fig_p1_15():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    x = np.linspace(-1.2, 1.2, 6)
    y = np.linspace(-1.2, 1.2, 6)
    X, Y = np.meshgrid(x, y)
    # z=0 slice: v_a = x^2 x_hat (div = 0 in 3D with -2xz z_hat), v_c = y^2 x_hat + 2xy y_hat
    ax1.quiver(X, Y, X**2, np.zeros_like(Y), color=u.BLUE, scale=9.5, width=0.011)
    ax1.set_title(r"$\vec{v}_a\ (z=0):\ \nabla\cdot\vec{v}_a=0$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax2.quiver(X, Y, Y**2, 2 * X * Y, color=u.RED, scale=18, width=0.011)
    ax2.set_title(r"$\vec{v}_c\ (z=0):\ \nabla\cdot\vec{v}_c=2(x+y)$", fontsize=9.8, fontweight="bold", color=u.DARK)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-15")


def fig_p1_16():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.7, 1.7), ylim=(-1.4, 1.5))
    ax.add_patch(Circle((0, 0), 0.14, fc=u.RED_FILL, ec=u.RED, lw=1.6, zorder=6))
    ax.text(0.0, -1.36, r"$\mathrm{Origin\ singularity:\ } 4\pi\delta^3(\vec{r})$", color=u.RED_DARK, fontsize=9.5, ha="center")
    for r in [0.65, 1.25]:
        ax.add_patch(Circle((0, 0), r, fc="none", ec=u.SLATE, lw=1.0, ls="--"))
    for ang in np.linspace(0, 2 * np.pi, 10, endpoint=False):
        u.arrow(ax, (0.20 * np.cos(ang), 0.20 * np.sin(ang)), (0.62 * np.cos(ang), 0.62 * np.sin(ang)),
                color=u.BLUE, lw=1.8, mutation_scale=9)
        u.arrow(ax, (0.72 * np.cos(ang), 0.72 * np.sin(ang)), (1.15 * np.cos(ang), 1.15 * np.sin(ang)),
                color=u.BLUE, lw=1.2, mutation_scale=7, alpha=0.75)
    ax.text(0, 1.35, r"$\vec{v}=\hat{r}/r^2:\ \nabla\cdot\vec{v}=0\ (r>0),\ 4\pi\delta^3(\vec{r})\ \mathrm{at}\ 0$",
            fontsize=9.2, color=u.DARK, ha="center")
    u.save_fig(fig, "ch1-p1-16")


def fig_p1_17():
    fig, ax = u.setup_ax(figsize=(5.6, 2.7), xlim=(-2.8, 2.8), ylim=(-1.25, 1.35))
    ax.add_patch(FancyBboxPatch((-2.55, -0.85), 5.1, 1.85, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.GREEN_FILL, ec=u.GREEN, lw=1.5))
    ax.text(0, 0.55, r"$\mathrm{Scalar\ Invariance\ of\ 2D\ Divergence}$", ha="center", fontsize=10, fontweight="bold", color=u.DARK)
    ax.text(0, 0.0, r"$\frac{\partial\bar{v}_y}{\partial\bar{y}} + \frac{\partial\bar{v}_z}{\partial\bar{z}} = (\cos^2\phi+\sin^2\phi)\frac{\partial v_y}{\partial y} + (\sin^2\phi+\cos^2\phi)\frac{\partial v_z}{\partial z}$",
            ha="center", fontsize=9.2, color=u.DARK)
    ax.text(0, -0.55, r"$= \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z}$", ha="center", fontsize=10.5, color=u.GREEN, fontweight="bold")
    u.save_fig(fig, "ch1-p1-17")


def fig_p1_18():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    x = np.linspace(-1.2, 1.2, 6)
    y = np.linspace(-1.2, 1.2, 6)
    X, Y = np.meshgrid(x, y)
    # v_b(z=1) = xy x_hat + 2y y_hat, curl_z = -x (rotational); v_c = y^2 x_hat + 2xy y_hat (irrotational)
    ax1.quiver(X, Y, X * Y, 2 * Y, color=u.BLUE, scale=18, width=0.011)
    ax1.set_title(r"$\vec{v}_b:\ \nabla\times\vec{v}_b\neq \mathbf{0}$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax2.quiver(X, Y, Y**2, 2 * X * Y, color=u.GREEN, scale=18, width=0.011)
    ax2.set_title(r"$\vec{v}_c:\ \nabla\times\vec{v}_c = \mathbf{0}$", fontsize=9.8, fontweight="bold", color=u.DARK)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-18")


def fig_p1_19():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.75, 1.85), ylim=(-1.4, 1.55))
    ax.add_patch(Circle((0, 0), 0.90, fc=u.BLUE_FILL, ec=u.SLATE, lw=1.2, ls="--", alpha=0.4))
    # Clockwise tangent vectors around circle
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        px, py = 0.90 * np.cos(ang), 0.90 * np.sin(ang)
        vx, vy = 0.45 * np.sin(ang), -0.45 * np.cos(ang)  # clockwise
        u.arrow(ax, (px, py), (px + vx, py + vy), color=u.BLUE, lw=2.0, mutation_scale=11, zorder=5)
    # X mark at origin for -z_hat curl into page
    ax.add_patch(Circle((0, 0), 0.11, fc="white", ec=u.RED, lw=1.5, zorder=6))
    ax.plot([-0.06, 0.06], [-0.06, 0.06], color=u.RED, lw=1.5, zorder=7)
    ax.plot([-0.06, 0.06], [0.06, -0.06], color=u.RED, lw=1.5, zorder=7)
    ax.text(0.0, -0.32, r"$\nabla\times\vec{v}\ (-\hat{z})$", color=u.RED, fontsize=9.6, ha="center")
    ax.text(0, 1.32, r"$\partial v_x/\partial y>0,\ \partial v_y/\partial x<0$", color=u.DARK, fontsize=10, ha="center")
    u.save_fig(fig, "ch1-p1-19")


def fig_p1_20():
    fig, ax = plt.subplots(figsize=(5.3, 3.0), dpi=160)
    x = np.linspace(-1.5, 1.5, 40)
    y = np.linspace(-1.5, 1.5, 40)
    X, Y = np.meshgrid(x, y)
    ax.streamplot(X, Y, Y, X, color=u.GREEN, density=1.2, linewidth=1.3, arrowsize=1.0)
    ax.set_title(r"$\vec{v}=y\hat{x}+x\hat{y}=\nabla(xy):\ \nabla\cdot\vec{v}=0,\ \nabla\times\vec{v}=\mathbf{0}$",
                 fontsize=9.6, fontweight="bold", color=u.DARK)
    ax.set_aspect("equal")
    ax.set_xlabel(r"$x$", fontsize=9.5)
    ax.set_ylabel(r"$y$", fontsize=9.5)
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-20")


def fig_p1_21():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.25, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Product\ Rules\ (i),\ (iv),\ and\ (v)}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    rules = [
        (0.45, u.BLUE_FILL, u.BLUE, r"$\mathrm{(i)}\ \nabla(fg) = f\nabla g + g\nabla f$"),
        (-0.25, u.GREEN_FILL, u.GREEN, r"$\mathrm{(iv)}\ \nabla\cdot(\vec{A}\times\vec{B}) = \vec{B}\cdot(\nabla\times\vec{A}) - \vec{A}\cdot(\nabla\times\vec{B})$"),
        (-0.95, u.RED_FILL, u.RED, r"$\mathrm{(v)}\ \nabla\times(f\vec{A}) = f(\nabla\times\vec{A}) - \vec{A}\times(\nabla f)$"),
    ]
    for y, fc, ec, txt in rules:
        ax.add_patch(FancyBboxPatch((-2.9, y - 0.15), 5.8, 0.50, boxstyle="round,pad=0.04,rounding_size=0.10", fc=fc, ec=ec, lw=1.3))
        ax.text(0, y + 0.10, txt, ha="center", va="center", fontsize=9.8, color=u.DARK)
    u.save_fig(fig, "ch1-p1-21")


def fig_p1_22():
    fig, ax = u.setup_ax(figsize=(5.4, 3.0), xlim=(-1.7, 1.9), ylim=(-1.2, 1.5))
    ax.text(0.1, 1.32, r"$(\hat{r}\cdot\nabla)\hat{r}=\mathbf{0}\ (\hat{r}\ \mathrm{constant\ along\ radial\ rays})$",
            fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    ax.plot(0, 0, "o", color=u.DARK, ms=4.5)
    ax.text(-0.14, -0.15, r"$O$", color=u.DARK, fontsize=10)
    for ang in [0.35, 0.95]:
        for rad in [0.55, 1.25]:
            px, py = rad * np.cos(ang), rad * np.sin(ang)
            ax.plot([0, px], [0, py], ls=":", color=u.SLATE, lw=1.0)
            u.arrow(ax, (px, py), (px + 0.36 * np.cos(ang), py + 0.36 * np.sin(ang)),
                    color=u.BLUE if ang < 0.6 else u.RED, lw=2.0, mutation_scale=10)
    ax.text(1.45, 0.38, r"$\hat{r}$", color=u.BLUE, fontsize=11)
    ax.text(0.88, 1.05, r"$\hat{r}$", color=u.RED, fontsize=11)
    u.save_fig(fig, "ch1-p1-22")


def fig_p1_23():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Vector\ Product\ Rules\ (ii)\ and\ (vi)}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-3.0, 0.15), 6.0, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.AMBER_FILL, ec=u.AMBER, lw=1.4))
    ax.text(0, 0.51, r"$\mathrm{(ii)}\ \nabla(\vec{A}\cdot\vec{B}) = \vec{A}\times(\nabla\times\vec{B})+\vec{B}\times(\nabla\times\vec{A})+(\vec{A}\cdot\nabla)\vec{B}+(\vec{B}\cdot\nabla)\vec{A}$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    ax.add_patch(FancyBboxPatch((-3.0, -0.85), 6.0, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4))
    ax.text(0, -0.49, r"$\mathrm{(vi)}\ \nabla\times(\vec{A}\times\vec{B}) = (\vec{B}\cdot\nabla)\vec{A}-(\vec{A}\cdot\nabla)\vec{B}+\vec{A}(\nabla\cdot\vec{B})-\vec{B}(\nabla\cdot\vec{A})$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    u.save_fig(fig, "ch1-p1-23")


def fig_p1_24():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.25, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Three\ Quotient\ Rules}\ (g \neq 0)$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    rules = [
        (0.45, u.BLUE_FILL, u.BLUE, r"$\nabla(f/g) = \frac{g\nabla f - f\nabla g}{g^2}$"),
        (-0.25, u.GREEN_FILL, u.GREEN, r"$\nabla\cdot(\vec{A}/g) = \frac{g(\nabla\cdot\vec{A}) - \vec{A}\cdot(\nabla g)}{g^2}$"),
        (-0.95, u.RED_FILL, u.RED, r"$\nabla\times(\vec{A}/g) = \frac{g(\nabla\times\vec{A}) + \vec{A}\times(\nabla g)}{g^2}\ (\mathrm{plus\ sign!})$"),
    ]
    for y, fc, ec, txt in rules:
        ax.add_patch(FancyBboxPatch((-2.85, y - 0.16), 5.7, 0.52, boxstyle="round,pad=0.04,rounding_size=0.10", fc=fc, ec=ec, lw=1.3))
        ax.text(0, y + 0.10, txt, ha="center", va="center", fontsize=9.8, color=u.DARK)
    u.save_fig(fig, "ch1-p1-24")


def fig_p1_25():
    fig, ax = u.setup_ax(figsize=(6.2, 2.7), xlim=(-3.0, 3.0), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{LHS = RHS\ Checks}\ (\vec{A}=(x,2y,3z),\ \vec{B}=(3y,-2x,0))$",
            fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    rows = [
        (0.45, u.BLUE_FILL, u.BLUE, r"$\mathrm{(iv)}\ \nabla\cdot(\vec{A}\times\vec{B}) = 15z$"),
        (-0.25, u.GREEN_FILL, u.GREEN, r"$\mathrm{(ii)}\ \nabla(\vec{A}\cdot\vec{B}) = -y\hat{x}-x\hat{y}$"),
        (-0.95, u.RED_FILL, u.RED, r"$\mathrm{(vi)}\ \nabla\times(\vec{A}\times\vec{B}) = -21y\hat{x}+10x\hat{y}$"),
    ]
    for y, fc, ec, txt in rows:
        ax.add_patch(FancyBboxPatch((-2.75, y - 0.15), 5.5, 0.50, boxstyle="round,pad=0.04,rounding_size=0.10", fc=fc, ec=ec, lw=1.3))
        ax.text(0, y + 0.10, txt, ha="center", va="center", fontsize=9.8, color=u.DARK)
    u.save_fig(fig, "ch1-p1-25")


def fig_p1_26():
    fig, ax = plt.subplots(figsize=(5.5, 2.8), dpi=160)
    x = np.linspace(-1.2, 1.2, 200)
    ax.plot(x, x**2, color=u.BLUE, lw=2.2, label=r"$T_a:\ \nabla^2 T_a=+2\ (\mathrm{convex})$")
    ax.plot(x, np.sin(3 * x), color=u.RED, lw=2.2, label=r"$T_b:\ \nabla^2 T_b=-3T_b\ (\mathrm{oscillatory})$")
    ax.plot(x, np.exp(-1.5 * x) * 0.5, color=u.GREEN, lw=2.2, ls="--", label=r"$T_c:\ \nabla^2 T_c=0\ (\mathrm{harmonic})$")
    ax.set_title(r"$\mathrm{Curvature\ &}\ \nabla^2 T\ \mathrm{Profiles}$", fontsize=10, fontweight="bold", color=u.DARK)
    ax.set_xlabel(r"$x$", fontsize=9.5)
    ax.legend(fontsize=8.2, frameon=True)
    ax.grid(alpha=0.25)
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-26")


def fig_p1_27():
    fig, ax = u.setup_ax(figsize=(6.0, 2.7), xlim=(-3.0, 3.0), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Divergence\ of\ a\ Curl:}\ \nabla\cdot(\nabla\times\vec{v}) \equiv 0$",
            fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.75, -0.85), 5.5, 1.65, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5))
    ax.text(0, 0.30, r"$(\partial_x\partial_y v_z - \partial_y\partial_x v_z) + (\partial_y\partial_z v_x - \partial_z\partial_y v_x) + (\partial_z\partial_x v_y - \partial_x\partial_z v_y) = 0$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    ax.text(0, -0.42, r"$\mathrm{Mixed\ partials\ commute:}\ \partial_i\partial_j = \partial_j\partial_i$",
            ha="center", fontsize=9.8, color=u.BLUE, fontweight="bold")
    u.save_fig(fig, "ch1-p1-27")


def fig_p1_28():
    fig, ax = u.setup_ax(figsize=(6.0, 2.7), xlim=(-3.0, 3.0), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Curl\ of\ a\ Gradient:}\ \nabla\times(\nabla T) \equiv \mathbf{0}$",
            fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.75, -0.85), 5.5, 1.65, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.GREEN_FILL, ec=u.GREEN, lw=1.5))
    ax.text(0, 0.30, r"$(\partial_y\partial_z T - \partial_z\partial_y T)\hat{x} + (\partial_z\partial_x T - \partial_x\partial_z T)\hat{y} + (\partial_x\partial_y T - \partial_y\partial_x T)\hat{z} = \mathbf{0}$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    ax.text(0, -0.42, r"$\mathrm{Check:}\ T=x^2 y^3 z^4 \Rightarrow \nabla\times(\nabla T)=\mathbf{0}$",
            ha="center", fontsize=9.8, color=u.GREEN, fontweight="bold")
    u.save_fig(fig, "ch1-p1-28")


if __name__ == "__main__":
    funcs = [
        fig_p1_01, fig_p1_02, fig_p1_03, fig_p1_04, fig_p1_05, fig_p1_06, fig_p1_07,
        fig_p1_08, fig_p1_09, fig_p1_10, fig_p1_11, fig_p1_12, fig_p1_13, fig_p1_14,
        fig_p1_15, fig_p1_16, fig_p1_17, fig_p1_18, fig_p1_19, fig_p1_20, fig_p1_21,
        fig_p1_22, fig_p1_23, fig_p1_24, fig_p1_25, fig_p1_26, fig_p1_27, fig_p1_28,
    ]
    names = [f"ch1-p1-{i:02d}" for i in range(1, 29)]
    for fn in funcs:
        fn()
    u.make_contact_sheet(names[:14], "sheet_ch1_sec1_2_a", ncols=3)
    u.make_contact_sheet(names[14:], "sheet_ch1_sec1_2_b", ncols=3)
    print("Generated Chapter 1 problems 1.1 - 1.28.")
