"""Shared Matplotlib helpers for clean, vector-path SVG physics diagrams."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Ellipse, Polygon, Arc, Circle, Wedge, Rectangle
import numpy as np

plt.rcParams["svg.fonttype"] = "path"
plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["font.family"] = "STIXGeneral"

OUT_SVG = Path("public/diagrams/ed")
OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\481b9f14-23ed-4602-b662-ad3bf9be5a26\scratch\diag_preview")
OUT_SVG.mkdir(parents=True, exist_ok=True)
OUT_PNG.mkdir(parents=True, exist_ok=True)

# Consistent palette (inverting cleanly in dark mode)
DARK = "#1e293b"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_SLATE = "#94a3b8"
RED = "#dc2626"
RED_FILL = "#fee2e2"
RED_DARK = "#b91c1c"
BLUE = "#0066cc"
BLUE_FILL = "#dbeafe"
BLUE_SOFT = "#eff6ff"
GREEN = "#15803d"
GREEN_FILL = "#dcfce7"
AMBER = "#d97706"
AMBER_FILL = "#fef3c7"
PURPLE = "#7c3aed"
PURPLE_FILL = "#ede9fe"
METAL_FILL = "#cbd5e1"
METAL_LIGHT = "#e2e8f0"


def save_fig(fig, name: str):
    fig.savefig(OUT_SVG / f"{name}.svg", format="svg", transparent=True, bbox_inches="tight", pad_inches=0.16)
    fig.savefig(OUT_PNG / f"{name}.png", format="png", dpi=150, facecolor="white", bbox_inches="tight", pad_inches=0.16)
    plt.close(fig)


def setup_ax(figsize=(5.4, 3.2), xlim=(-2.5, 2.5), ylim=(-1.6, 1.8)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def arrow(ax, p1, p2, color=DARK, lw=1.7, style="-|>", mutation_scale=12, ls="-", alpha=1.0, zorder=4, rad=0.0):
    cs = f"arc3,rad={rad}" if rad != 0.0 else None
    kw = dict(
        arrowstyle=style,
        mutation_scale=mutation_scale,
        color=color,
        linewidth=lw,
        linestyle=ls,
        alpha=alpha,
        zorder=zorder,
    )
    if cs is not None:
        kw["connectionstyle"] = cs
    patch = FancyArrowPatch(p1, p2, **kw)
    ax.add_patch(patch)
    return patch


def double_arrow(ax, p1, p2, color=SLATE, lw=1.2, mutation_scale=9, ls="-", zorder=4):
    return arrow(ax, p1, p2, color=color, lw=lw, style="<|-|>", mutation_scale=mutation_scale, ls=ls, zorder=zorder)


def charge_dot(ax, x, y, sign="+", label=None, offset=(0.12, 0.10), radius=0.075, color=None, fontsize=12.5, zorder=6):
    if color is None:
        color = RED if sign == "+" else (BLUE if sign == "-" else DARK)
    fill = RED_FILL if sign == "+" else (BLUE_FILL if sign == "-" else "#f1f5f9")
    c = Circle((x, y), radius, facecolor=fill, edgecolor=color, lw=1.6, zorder=zorder)
    ax.add_patch(c)
    if sign in ("+", "-"):
        ax.text(x, y, sign, ha="center", va="center", fontsize=9.5, fontweight="bold", color=color, zorder=zorder + 1)
    if label:
        ax.text(x + offset[0], y + offset[1], label, fontsize=fontsize, color=color, zorder=zorder + 1)


def angle_arc(ax, center, r, theta1, theta2, label=None, label_pos=None, color=DARK, lw=1.2, fontsize=11.5):
    arc = Arc(center, 2 * r, 2 * r, angle=0, theta1=theta1, theta2=theta2, color=color, lw=lw, zorder=4)
    ax.add_patch(arc)
    if label:
        if label_pos is None:
            mid = np.deg2rad(0.5 * (theta1 + theta2))
            label_pos = (center[0] + 1.35 * r * np.cos(mid), center[1] + 1.35 * r * np.sin(mid))
        ax.text(label_pos[0], label_pos[1], label, ha="center", va="center", fontsize=fontsize, color=color, zorder=5)


def right_angle(ax, corner, dx=0.14, dy=0.14, color=SLATE, lw=1.0):
    x, y = corner
    ax.plot([x + dx, x + dx, x], [y, y + dy, y + dy], color=color, lw=lw, zorder=3)


def ground_symbol(ax, x, y, stem=0.28, color=DARK):
    ax.plot([x, x], [y, y - stem], color=color, lw=1.4, zorder=4)
    for i, w in enumerate([0.16, 0.10, 0.045]):
        yy = y - stem - i * 0.075
        ax.plot([x - w, x + w], [yy, yy], color=color, lw=1.4, zorder=4)


def draw_ellipse_ring(ax, cx, cy, rx, ry, color=RED, lw=1.8, fill="none", ls="-", zorder=3, alpha=1.0):
    ell = Ellipse((cx, cy), 2 * rx, 2 * ry, facecolor=fill, edgecolor=color, lw=lw, ls=ls, alpha=alpha, zorder=zorder)
    ax.add_patch(ell)
    return ell


def make_contact_sheet(names, out_name, ncols=4):
    """Assemble preview PNGs into a contact sheet for fast visual QA."""
    import matplotlib.image as mpimg
    n = len(names)
    nrows = int(np.ceil(n / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(ncols * 3.6, nrows * 2.5))
    axes = np.atleast_2d(axes)
    for idx in range(nrows * ncols):
        r, c = divmod(idx, ncols)
        ax = axes[r, c]
        ax.axis("off")
        if idx < n:
            img_path = OUT_PNG / f"{names[idx]}.png"
            if img_path.exists():
                ax.imshow(mpimg.imread(str(img_path)))
                ax.set_title(names[idx], fontsize=9, pad=3)
    fig.tight_layout(pad=0.6)
    fig.savefig(OUT_PNG / f"{out_name}.png", dpi=140, facecolor="white", bbox_inches="tight")
    plt.close(fig)
