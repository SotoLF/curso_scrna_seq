"""
Figura 04 (Slide 4): ¿Cómo pasan miles de genes a dos dimensiones?
La misma población de células (mismos colores en todo el talk) representada progresivamente:
  1 gen -> 1D  |  2 genes -> 2D  |  3 genes -> 3D (ejes planos limpios)  |  ~20,000 genes -> PCA -> Grafo -> UMAP.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, clean_umap_axes, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_TYPES, CELL_COLORS, PART_COLORS,
)

apply_editorial_style()


def _project_iso(x, y, z):
    """Proyección isométrica limpia 2D (estética plana vectorial sin sombras 3D)."""
    # Eje X hacia abajo-izquierda, eje Y hacia abajo-derecha, eje Z hacia arriba
    px = -0.84 * x + 0.84 * y
    py = -0.38 * x - 0.38 * y + 0.96 * z
    return px, py


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)
    rng = np.random.default_rng(7)

    # Submuestra limpia (~600 células balanceadas) para que 1D/2D/3D sean ultra nítidos
    sub_idx = rng.choice(len(meta), size=650, replace=False)
    m_sub = meta.iloc[sub_idx].reset_index(drop=True)
    e_sub = expr.iloc[sub_idx].reset_index(drop=True)
    cols_sub = m_sub["cell_type"].map(CELL_COLORS).values
    cols_all = meta["cell_type"].map(CELL_COLORS).values

    fig = plt.figure(figsize=(12.2, 5.15), facecolor=BG_SLIDE)
    gs = GridSpec(2, 4, figure=fig, height_ratios=[3.6, 1.05],
                  width_ratios=[0.95, 1.0, 1.10, 1.25], wspace=0.22, hspace=0.18)

    # ------------------------------------------------------------------
    # Panel 1: 1 gen -> 1D (Krt5)
    # ------------------------------------------------------------------
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor(BG_PANEL)
    jitter = rng.normal(0, 0.14, size=len(m_sub))
    ax1.scatter(e_sub["Krt5"], jitter, c=cols_sub, s=16, alpha=0.78, edgecolors="none")
    ax1.axhline(0, color="#CBD5E1", lw=1.0, zorder=0)
    ax1.set_ylim(-0.65, 0.65)
    ax1.set_xlim(-0.3, 4.9)
    ax1.set_yticks([])
    ax1.spines["left"].set_visible(False)
    ax1.set_xlabel("Expresión de Krt5", fontsize=9.2, fontweight="medium")
    ax1.set_title("1 gen → 1D", fontsize=10.8, fontweight="bold", pad=10, color=INK_DARK)
    ax1.text(0.5, 0.90, "Solo separa\nqueratinocitos basales", transform=ax1.transAxes,
             ha="center", va="top", fontsize=8.1, color=INK_MID,
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#F8FAFC", edgecolor=BORDER_LIGHT, lw=0.8))

    # ------------------------------------------------------------------
    # Panel 2: 2 genes -> 2D (Krt5 vs Cd3d)
    # ------------------------------------------------------------------
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_facecolor(BG_PANEL)
    ax2.scatter(
        e_sub["Krt5"] + rng.normal(0, 0.06, len(m_sub)),
        e_sub["Cd3d"] + rng.normal(0, 0.06, len(m_sub)),
        c=cols_sub, s=15, alpha=0.78, edgecolors="none"
    )
    ax2.set_xlim(-0.35, 4.8)
    ax2.set_ylim(-0.35, 4.6)
    ax2.set_xlabel("Krt5", fontsize=9.2, style="italic", fontweight="medium")
    ax2.set_ylabel("Cd3d", fontsize=9.2, style="italic", fontweight="medium")
    ax2.set_title("2 genes → 2D", fontsize=10.8, fontweight="bold", pad=10, color=INK_DARK)
    ax2.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")
    ax2.set_axisbelow(True)
    ax2.text(0.96, 0.93, "Ya distingue\nbasales y T", transform=ax2.transAxes,
             ha="right", va="top", fontsize=8.0, color=INK_MID,
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#F8FAFC", edgecolor=BORDER_LIGHT, lw=0.8))

    # ------------------------------------------------------------------
    # Panel 3: 3 genes -> 3D (proyección isométrica plana limpia)
    # ------------------------------------------------------------------
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_facecolor(BG_PANEL)
    ax3.axis("off")

    L = 4.6
    # Dibujar aristas traseras del cubo de referencia muy sutiles
    origin = _project_iso(0, 0, 0)
    x_end = _project_iso(L, 0, 0)
    y_end = _project_iso(0, L, 0)
    z_end = _project_iso(0, 0, L)
    xy_end = _project_iso(L, L, 0)
    xz_end = _project_iso(L, 0, L)
    yz_end = _project_iso(0, L, L)

    for (p0, p1) in [(x_end, xy_end), (y_end, xy_end), (x_end, xz_end), (z_end, xz_end), (y_end, yz_end), (z_end, yz_end)]:
        ax3.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#E2E8F0", lw=0.9, ls="--", zorder=1)

    # Ejes principales limpios con punta de flecha
    for end_pt, lbl, offset in [
        (x_end, "Krt5", (-0.55, -0.35)),
        (y_end, "Cd3d", (0.55, -0.35)),
        (z_end, "Csf1r", (0.0, 0.45)),
    ]:
        ax3.annotate(
            "", xy=end_pt, xytext=origin,
            arrowprops=dict(arrowstyle="-|>", color="#64748B", lw=1.25, mutation_scale=10),
            zorder=2,
        )
        ax3.text(end_pt[0] + offset[0], end_pt[1] + offset[1], lbl,
                 ha="center", va="center", fontsize=8.8, style="italic",
                 fontweight="bold", color=INK_DARK)

    # Puntos planos proyectados (ordenados por profundidad para limpieza)
    vx = np.clip(e_sub["Krt5"].values + rng.normal(0, 0.08, len(m_sub)), 0, L)
    vy = np.clip(e_sub["Cd3d"].values + rng.normal(0, 0.08, len(m_sub)), 0, L)
    vz = np.clip(e_sub["Csf1r"].values + rng.normal(0, 0.08, len(m_sub)), 0, L)
    px, py = _project_iso(vx, vy, vz)
    depth = vx + vy - 0.5 * vz
    order = np.argsort(depth)
    ax3.scatter(px[order], py[order], c=cols_sub[order], s=14, alpha=0.80, edgecolors="none", zorder=4)

    ax3.set_xlim(-4.7, 4.7)
    ax3.set_ylim(-4.1, 5.2)
    ax3.set_title("3 genes → 3D", fontsize=10.8, fontweight="bold", pad=10, color=INK_DARK)
    ax3.text(0.5, 0.03, "Más ejes separan más grupos,\npero no podemos ver 20,000D",
             transform=ax3.transAxes, ha="center", va="bottom", fontsize=7.9, color=INK_MID)

    # ------------------------------------------------------------------
    # Panel 4: ~20,000 genes -> UMAP (dataset completo)
    # ------------------------------------------------------------------
    ax4 = fig.add_subplot(gs[0, 3])
    ax4.set_facecolor(BG_PANEL)
    ax4.scatter(meta["umap1"], meta["umap2"], c=cols_all, s=9, alpha=0.80, edgecolors="none", rasterized=True)
    clean_umap_axes(ax4)
    ax4.set_title("~20,000 genes → UMAP", fontsize=10.8, fontweight="bold", pad=10, color=PART_COLORS[2])

    # Borde suave destacando el UMAP final
    rect = patches.FancyBboxPatch(
        (0.0, 0.0), 1.0, 1.0, transform=ax4.transAxes,
        boxstyle="round,pad=0.0,rounding_size=0.04",
        facecolor="none", edgecolor=PART_COLORS[2], lw=1.6, clip_on=False
    )
    ax4.add_patch(rect)

    # ------------------------------------------------------------------
    # Fila inferior: Flujo intuitivo (PCA -> Grafo de vecinos -> UMAP) + Leyenda
    # ------------------------------------------------------------------
    ax_flow = fig.add_subplot(gs[1, :])
    ax_flow.set_xlim(0, 12.2)
    ax_flow.set_ylim(0, 1.65)
    ax_flow.axis("off")

    # Barra de proceso: cómo llegamos de 20,000 genes a 2D
    steps = [
        (0.15, 2.50, "20,000 genes", "Un eje por cada gen", "#475569"),
        (3.15, 2.55, "PCA (ejes principales)", "Resume las variaciones más fuertes", "#2B6CB0"),
        (6.20, 2.65, "Grafo de vecinos", "Conecta células con perfiles similares", "#2F855A"),
        (9.35, 2.70, "Mapa UMAP (2D)", "Conserva vecindades locales en el plano", PART_COLORS[2]),
    ]
    for sx, sw, stitle, ssub, scol in steps:
        box = patches.FancyBboxPatch(
            (sx, 0.62), sw, 0.88,
            boxstyle="round,pad=0.04,rounding_size=0.16",
            facecolor=BG_PANEL, edgecolor=scol, lw=1.35
        )
        ax_flow.add_patch(box)
        ax_flow.text(sx + sw / 2, 1.24, stitle, ha="center", va="center",
                     fontsize=8.9, fontweight="bold", color=scol)
        ax_flow.text(sx + sw / 2, 0.86, ssub, ha="center", va="center",
                     fontsize=7.6, color=INK_MID)

    for ax_x0, ax_x1 in [(2.70, 3.10), (5.75, 6.15), (8.90, 9.30)]:
        ax_flow.annotate(
            "", xy=(ax_x1, 1.06), xytext=(ax_x0, 1.06),
            arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.6, mutation_scale=11),
        )

    # Leyenda horizontal de los 6 tipos celulares abajo del flujo
    lx = 0.65
    for ct in CELL_TYPES:
        ax_flow.scatter([lx], [0.18], s=48, color=CELL_COLORS[ct], edgecolors="none")
        ax_flow.text(lx + 0.16, 0.18, ct, ha="left", va="center", fontsize=8.3, color=INK_DARK)
        lx += 1.92 if "Queratinocitos" in ct else 1.55

    fig.subplots_adjust(left=0.045, right=0.985, top=0.90, bottom=0.04)
    save_figure(fig, "fig04_dim_reduction", tight=False)


if __name__ == "__main__":
    make_figure()
