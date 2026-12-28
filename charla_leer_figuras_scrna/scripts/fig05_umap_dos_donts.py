"""
Figura 05 (Slide 5): Cómo leer un UMAP — y cómo NO leerlo.
El mismo UMAP del dataset de piel con anotaciones claras y estilizadas sobre qué SÍ
y qué NO puede inferirse directamente de su geometría.
Diseñada para ocupar el panel izquierdo/principal junto a la tabla comparativa en la slide.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, clean_umap_axes, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_COLORS,
)

apply_editorial_style()


def make_figure():
    meta, _ = generate_skin_dataset(seed=42)
    cols = meta["cell_type"].map(CELL_COLORS).values

    fig, ax = plt.subplots(figsize=(7.4, 5.25), facecolor=BG_SLIDE)
    ax.set_facecolor(BG_PANEL)

    # Borde sutil de tarjeta
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_edgecolor(BORDER_LIGHT)
        sp.set_linewidth(1.2)

    ax.scatter(meta["umap1"], meta["umap2"], c=cols, s=14, alpha=0.80, edgecolors="none", zorder=2)

    ax.set_xlim(-6.2, 6.7)
    ax.set_ylim(-5.3, 5.1)
    ax.set_xticks([])
    ax.set_yticks([])

    # Flechas minimalistas de UMAP1 / UMAP2 con nota sobre unidades
    ax.annotate("", xy=(-4.1, -4.85), xytext=(-5.85, -4.85),
                arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.3))
    ax.annotate("", xy=(-5.85, -3.25), xytext=(-5.85, -4.85),
                arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.3))
    ax.text(-4.98, -5.00, "UMAP 1", ha="center", va="top", fontsize=8.3, fontweight="bold", color=INK_MID)
    ax.text(-6.00, -4.05, "UMAP 2", ha="right", va="center", rotation=90, fontsize=8.3, fontweight="bold", color=INK_MID)
    ax.text(-3.95, -4.88, "(ejes sin unidades físicas)", ha="left", va="center",
            fontsize=7.6, color=INK_MID, style="italic")

    ok_col = "#2F855A"
    ok_bg = "#EFFAF3"
    ok_edge = "#A7DFC0"

    no_col = "#C84B31"
    no_bg = "#FFF5F3"
    no_edge = "#F3C2B8"

    # 1. ✓ Cada punto = 1 célula
    sample_pt = meta[meta["cell_type"] == "Células T"].iloc[15]
    ax.scatter([sample_pt["umap1"]], [sample_pt["umap2"]], s=55,
               facecolor="none", edgecolor=ok_col, lw=1.8, zorder=5)
    ax.annotate(
        "✓  Cada punto = 1 célula",
        xy=(sample_pt["umap1"], sample_pt["umap2"] + 0.12),
        xytext=(3.2, 4.35),
        ha="center", va="center", fontsize=8.8, fontweight="bold", color=ok_col,
        bbox=dict(boxstyle="round,pad=0.30", facecolor=ok_bg, edgecolor=ok_edge, lw=1.1),
        arrowprops=dict(arrowstyle="-|>", color=ok_col, lw=1.3),
        zorder=6,
    )

    # 2. ✓ Vecindad local = perfiles transcripcionales similares
    circ_local = patches.Circle((-2.35, -0.30), 0.72, facecolor="none",
                                edgecolor=ok_col, lw=1.8, ls="--", zorder=5)
    ax.add_patch(circ_local)
    ax.annotate(
        "✓  Vecindad local:\nperfiles transcripcionales\nmuy similares",
        xy=(-3.05, -0.35), xytext=(-4.65, -2.05),
        ha="center", va="center", fontsize=8.3, fontweight="bold", color=ok_col,
        bbox=dict(boxstyle="round,pad=0.30", facecolor=ok_bg, edgecolor=ok_edge, lw=1.1),
        arrowprops=dict(arrowstyle="-|>", color=ok_col, lw=1.3, connectionstyle="arc3,rad=0.18"),
        zorder=6,
    )

    # 3. ✓ Grupos diferenciados / heterogeneidad interna
    ax.annotate(
        "✓  Grupos distintos\ny heterogeneidad local",
        xy=(-0.6, 3.65), xytext=(-3.65, 4.25),
        ha="center", va="center", fontsize=8.4, fontweight="bold", color=ok_col,
        bbox=dict(boxstyle="round,pad=0.30", facecolor=ok_bg, edgecolor=ok_edge, lw=1.1),
        arrowprops=dict(arrowstyle="-|>", color=ok_col, lw=1.3, connectionstyle="arc3,rad=-0.12"),
        zorder=6,
    )

    # 4. ✗ Distancia entre clusters lejanos (NO es distancia exacta ni física)
    ax.annotate(
        "", xy=(2.45, -1.75), xytext=(-0.15, -3.15),
        arrowprops=dict(arrowstyle="<->", color=no_col, lw=1.6, ls="--"),
        zorder=5,
    )
    ax.text(1.15, -2.45, "✕", ha="center", va="center", fontsize=14,
            fontweight="bold", color=no_col,
            bbox=dict(boxstyle="circle,pad=0.08", facecolor=BG_PANEL, edgecolor="none"), zorder=6)
    ax.annotate(
        "✗  Distancia larga ≠\ndistancia biológica exacta\nni cercanía en el tejido",
        xy=(1.20, -2.65), xytext=(2.85, -4.25),
        ha="center", va="center", fontsize=8.2, fontweight="bold", color=no_col,
        bbox=dict(boxstyle="round,pad=0.30", facecolor=no_bg, edgecolor=no_edge, lw=1.1),
        arrowprops=dict(arrowstyle="-|>", color=no_col, lw=1.2, connectionstyle="arc3,rad=-0.15"),
        zorder=6,
    )

    # 5. ✗ Área del cluster ≠ abundancia celular
    ell = patches.Ellipse((4.52, 0.22), width=2.25, height=2.25, facecolor="none",
                          edgecolor=no_col, lw=1.6, ls=":", zorder=5)
    ax.add_patch(ell)
    ax.annotate(
        "✗  Área visual ≠\nabundancia real\n(depende de parámetros)",
        xy=(4.95, 1.32), xytext=(4.80, 2.95),
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=no_col,
        bbox=dict(boxstyle="round,pad=0.28", facecolor=no_bg, edgecolor=no_edge, lw=1.1),
        arrowprops=dict(arrowstyle="-|>", color=no_col, lw=1.2),
        zorder=6,
    )

    # 6. ✗ Dirección de desarrollo
    ax.annotate(
        "", xy=(-0.55, 1.55), xytext=(-1.95, 0.75),
        arrowprops=dict(arrowstyle="-|>", color=no_col, lw=1.5, ls=":"),
        zorder=5,
    )
    ax.text(-1.25, 1.15, "✕", ha="center", va="center", fontsize=11, fontweight="bold", color=no_col,
            bbox=dict(boxstyle="circle,pad=0.05", facecolor=BG_PANEL, edgecolor="none"), zorder=6)
    ax.annotate(
        "✗  No implica dirección\nde diferenciación",
        xy=(-1.15, 1.25), xytext=(1.20, 1.05),
        ha="center", va="center", fontsize=7.9, fontweight="bold", color=no_col,
        bbox=dict(boxstyle="round,pad=0.25", facecolor=no_bg, edgecolor=no_edge, lw=1.0),
        arrowprops=dict(arrowstyle="-|>", color=no_col, lw=1.1),
        zorder=6,
    )

    ax.set_title("Mapa UMAP: anatomía de una lectura crítica", fontsize=11.2, fontweight="bold", pad=10, color=INK_DARK)
    fig.subplots_adjust(left=0.04, right=0.98, top=0.92, bottom=0.04)
    save_figure(fig, "fig05_umap_dos_donts", tight=False)


if __name__ == "__main__":
    make_figure()
