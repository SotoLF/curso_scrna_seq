"""
Figura 00 (Portada): Ilustración editorial limpia y minimalista basada en el mismo UMAP
del dataset de piel sana vs. inflamada. Sin 3D ni recargos: solo puntos orgánicos y halos
suaves en la paleta oficial de la charla.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, save_figure,
    BG_SLIDE, CELL_TYPES, CELL_COLORS, INK_MID,
)

apply_editorial_style()


def make_figure():
    meta, _ = generate_skin_dataset(seed=42)
    cols = meta["cell_type"].map(CELL_COLORS).values

    fig, ax = plt.subplots(figsize=(6.0, 5.4), facecolor=BG_SLIDE)
    ax.set_facecolor(BG_SLIDE)
    ax.axis("off")

    # Halos geométricos muy suaves detrás de cada población (estilo editorial limpio)
    for ct in CELL_TYPES:
        sub = meta[meta["cell_type"] == ct]
        cx, cy = sub["umap1"].mean(), sub["umap2"].mean()
        sx, sy = sub["umap1"].std(), sub["umap2"].std()
        halo = patches.Ellipse(
            (cx, cy), width=sx * 4.4, height=sy * 4.4,
            facecolor=CELL_COLORS[ct], edgecolor="none", alpha=0.075, zorder=1
        )
        ax.add_patch(halo)

    # Puntos principales
    ax.scatter(
        meta["umap1"], meta["umap2"], c=cols,
        s=18, alpha=0.84, edgecolors="#FFFFFF", linewidths=0.22, zorder=3
    )

    # Etiquetas minimalistas limpias fuera de las nubes de puntos
    lbls = {
        "Queratinocitos basales": ("Queratinocitos\nbasales", -4.45, -1.60),
        "Queratinocitos dif.":    ("Queratinocitos\ndiferenciados", -1.15, 4.55),
        "Fibroblastos":           ("Fibroblastos", -1.35, -5.05),
        "Macrófagos":             ("Macrófagos", 3.15, -3.70),
        "Células T":              ("Células T", 3.55, 4.45),
        "Neutrófilos":            ("Neutrófilos", 5.65, -1.65),
    }
    for ct, (txt, lx, ly) in lbls.items():
        ax.text(
            lx, ly, txt, ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=CELL_COLORS[ct],
            bbox=dict(boxstyle="round,pad=0.20", facecolor=BG_SLIDE, edgecolor="none", alpha=0.88),
            zorder=5
        )

    ax.set_xlim(-6.5, 7.2)
    ax.set_ylim(-5.65, 5.45)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    save_figure(fig, "fig00_cover_umap", tight=False)


if __name__ == "__main__":
    make_figure()
