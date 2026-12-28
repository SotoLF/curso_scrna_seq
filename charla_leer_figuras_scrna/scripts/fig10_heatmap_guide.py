"""
Figura 10 (Slide 10): Cómo leer un heatmap.
La misma tabla de expresión (agregada por población / estado) transformada en 4 pasos:
  1) Matriz numérica (valores crudos)
  2) Heatmap sin escalar (dominado por un gen muy abundante como Krt10)
  3) Heatmap escalado por fila (Z-score por gen: revela patrones relativos)
  4) Heatmap agrupado con módulos transcripcionales resaltados:
     - Identidad epitelial
     - Respuesta inflamatoria
     - Proliferación
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CMAP_MATRIX, CMAP_ZSCORE,
)

apply_editorial_style()


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)

    # Crear 6 columnas biológicamente limpias (estados de nuestro dataset de piel)
    groups = [
        ("Q. basal\n(sana)",   (meta["cell_type"] == "Queratinocitos basales") & (meta["condition"] == "Piel sana")),
        ("Q. basal\n(infl.)",  (meta["cell_type"] == "Queratinocitos basales") & (meta["condition"] == "Piel inflamada")),
        ("Q. dif.",            (meta["cell_type"] == "Queratinocitos dif.")),
        ("Fibrob.",            (meta["cell_type"] == "Fibroblastos")),
        ("Macróf.",            (meta["cell_type"] == "Macrófagos")),
        ("Neutróf.",           (meta["cell_type"] == "Neutrófilos")),
    ]

    # Orden desordenado inicial para pasos 1-3 vs orden agrupado por módulo para paso 4
    genes_ordered = [
        # Módulo 1: Identidad epitelial
        "Krt10", "Krt1", "Krt5", "Krt14",
        # Módulo 2: Respuesta inflamatoria
        "S100a8", "Krt6a", "Cxcl2", "Il1b",
        # Módulo 3: Proliferación
        "Mki67", "Top2a", "Pcna",
    ]
    # Permutación mezclada para los pasos 1-3 (muestra por qué el clustering ayuda)
    perm_idx = [0, 4, 8, 2, 6, 9, 1, 5, 10, 3, 7]
    genes_mixed = [genes_ordered[i] for i in perm_idx]

    # Construir matriz promedio (genes x grupos)
    mat_ord = np.zeros((len(genes_ordered), len(groups)))
    for j, (_, mask) in enumerate(groups):
        mat_ord[:, j] = expr.loc[mask, genes_ordered].mean(axis=0).values

    # Escalar artificialmente Krt10 y Krt14 en la escala "cruda" (cuentas/escala amplia)
    # para ilustrar con realismo cómo un gen altamente expresado domina un heatmap sin escalar
    raw_scale = np.ones(len(genes_ordered))
    raw_scale[0] = 3.2   # Krt10 muy abundante en cuentas crudas
    raw_scale[1] = 2.1   # Krt1
    raw_scale[2] = 1.6   # Krt5
    raw_scale[8] = 0.45  # Mki67 más bajo en promedio poblacional
    raw_scale[9] = 0.42  # Top2a
    raw_scale[10] = 0.50 # Pcna

    mat_raw_ord = mat_ord * raw_scale[:, None]
    mat_raw_mix = mat_raw_ord[perm_idx, :]

    # Z-score por fila (cada gen media 0, desv. est. 1)
    def row_zscore(m):
        mu = m.mean(axis=1, keepdims=True)
        sd = m.std(axis=1, keepdims=True) + 1e-8
        return (m - mu) / sd

    z_mix = row_zscore(mat_raw_mix)
    z_ord = row_zscore(mat_raw_ord)

    col_labels = [g[0] for g in groups]

    fig = plt.figure(figsize=(12.2, 5.25), facecolor=BG_SLIDE)
    gs = GridSpec(1, 4, figure=fig, width_ratios=[1.05, 1.0, 1.0, 1.25], wspace=0.34)

    # ------------------------------------------------------------------
    # Panel 1: Matriz numérica (primeros 6 genes para máxima legibilidad)
    # ------------------------------------------------------------------
    ax1 = fig.add_subplot(gs[0, 0])
    n_num = 6
    sub_raw = mat_raw_mix[:n_num, :4]
    sub_genes = genes_mixed[:n_num]
    sub_cols = ["Q.b.\nsana", "Q.b.\ninfl.", "Q.dif.", "Fib."]
    ax1.imshow(np.zeros_like(sub_raw), cmap="Greys", vmin=0, vmax=1, aspect="auto")
    for i in range(sub_raw.shape[0]):
        for j in range(sub_raw.shape[1]):
            v = sub_raw[i, j]
            bg_c = "#F8FAFC" if i % 2 == 0 else "#FFFFFF"
            ax1.add_patch(patches.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=bg_c, edgecolor="#CBD5E1", lw=0.8))
            fw = "bold" if v > 4.0 else "normal"
            col_t = "#C84B31" if v > 8.0 else INK_DARK
            ax1.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=8.4, color=col_t, fontweight=fw)
    ax1.set_xticks(range(len(sub_cols)))
    ax1.set_xticklabels(sub_cols, fontsize=7.8, color=INK_DARK)
    ax1.set_yticks(range(len(sub_genes)))
    ax1.set_yticklabels(sub_genes, fontsize=8.5, style="italic", color=INK_DARK)
    ax1.tick_params(length=0, pad=4)
    ax1.set_title("1. Matriz numérica\n(difícil ver patrones)", fontsize=9.8, fontweight="bold", pad=8)
    for sp in ax1.spines.values():
        sp.set_visible(False)

    # ------------------------------------------------------------------
    # Panel 2: Heatmap sin escalar
    # ------------------------------------------------------------------
    ax2 = fig.add_subplot(gs[0, 1])
    im2 = ax2.imshow(mat_raw_mix, cmap=CMAP_MATRIX, vmin=0, vmax=mat_raw_mix.max(), aspect="auto")
    ax2.set_xticks(range(len(col_labels)))
    ax2.set_xticklabels(col_labels, rotation=45, ha="right", fontsize=7.4, color=INK_DARK)
    ax2.set_yticks(range(len(genes_mixed)))
    ax2.set_yticklabels(genes_mixed, fontsize=8.1, style="italic", color=INK_DARK)
    ax2.tick_params(length=0, pad=3)
    ax2.set_title("2. Sin escalar\n(Krt10 domina la escala)", fontsize=9.8, fontweight="bold", pad=8)
    # Resaltar fila Krt10
    ax2.add_patch(patches.Rectangle((-0.48, -0.48), len(col_labels) - 0.04, 0.96,
                                    facecolor="none", edgecolor="#C84B31", lw=1.6))

    # ------------------------------------------------------------------
    # Panel 3: Heatmap escalado por fila (Z-score)
    # ------------------------------------------------------------------
    ax3 = fig.add_subplot(gs[0, 2])
    im3 = ax3.imshow(z_mix, cmap=CMAP_ZSCORE, vmin=-1.8, vmax=1.8, aspect="auto")
    ax3.set_xticks(range(len(col_labels)))
    ax3.set_xticklabels(col_labels, rotation=45, ha="right", fontsize=7.4, color=INK_DARK)
    ax3.set_yticks(range(len(genes_mixed)))
    ax3.set_yticklabels(genes_mixed, fontsize=8.1, style="italic", color=INK_DARK)
    ax3.tick_params(length=0, pad=3)
    ax3.set_title("3. Escalado por fila\n(Z-score: relativo por gen)", fontsize=9.8, fontweight="bold", pad=8)

    # ------------------------------------------------------------------
    # Panel 4: Heatmap agrupado con módulos transcripcionales
    # ------------------------------------------------------------------
    ax4 = fig.add_subplot(gs[0, 3])
    im4 = ax4.imshow(z_ord, cmap=CMAP_ZSCORE, vmin=-1.8, vmax=1.8, aspect="auto")
    ax4.set_xticks(range(len(col_labels)))
    ax4.set_xticklabels(col_labels, rotation=45, ha="right", fontsize=7.4, color=INK_DARK)
    ax4.set_yticks(range(len(genes_ordered)))
    ax4.set_yticklabels(genes_ordered, fontsize=8.2, style="italic", fontweight="bold", color=INK_DARK)
    ax4.tick_params(length=0, pad=3)
    ax4.set_title("4. Agrupado por módulos\n(programas biológicos)", fontsize=9.8, fontweight="bold", pad=8, color="#2A7B88")

    # Líneas separadoras nítidas entre los 3 módulos
    for y_sep in (3.5, 7.5):
        ax4.axhline(y_sep, color="#FFFFFF", lw=2.6)

    # Barras laterales derechas etiquetando los 3 módulos biológicos
    modules = [
        (0, 3, "#2A7B88", "Identidad\nepitelial"),
        (4, 7, "#C84B31", "Respuesta\ninflamatoria"),
        (8, 10, "#6B4696", "Proliferación"),
    ]
    for y0, y1, mcol, mlbl in modules:
        # Barra vertical a la derecha del heatmap
        ax4.plot([len(col_labels) - 0.25, len(col_labels) - 0.25], [y0 - 0.35, y1 + 0.35],
                 color=mcol, lw=4.0, solid_capstyle="round", clip_on=False)
        ax4.text(len(col_labels) + 0.05, (y0 + y1) / 2.0, mlbl,
                 ha="left", va="center", fontsize=8.0, fontweight="bold", color=mcol, clip_on=False)

    # Barras de color limpias abajo con margen inferior generoso
    fig.subplots_adjust(left=0.05, right=0.905, top=0.86, bottom=0.28)

    cax2 = fig.add_axes([0.27, 0.115, 0.16, 0.025])
    cb2 = fig.colorbar(im2, cax=cax2, orientation="horizontal")
    cb2.outline.set_edgecolor("#CBD5E1")
    cb2.set_ticks([0, 6, 12])
    cb2.ax.tick_params(labelsize=7.5, color=INK_MID)
    cb2.set_label("Expresión sin escalar", fontsize=7.8, color=INK_MID, labelpad=2)

    cax4 = fig.add_axes([0.55, 0.115, 0.29, 0.025])
    cb4 = fig.colorbar(im4, cax=cax4, orientation="horizontal")
    cb4.outline.set_edgecolor("#CBD5E1")
    cb4.set_ticks([-1.5, 0, 1.5])
    cb4.set_ticklabels(["−1.5\n(bajo media)", "0\n(media gen)", "+1.5\n(sobre media)"])
    cb4.ax.tick_params(labelsize=7.3, color=INK_MID)
    cb4.set_label("Z-score por fila (comparación relativa entre grupos)", fontsize=8.0, fontweight="bold", color=INK_DARK, labelpad=3)

    # Flechas de progresión arriba entre los títulos (nunca sobre nombres de genes)
    for aL, aR in [(ax1, ax2), (ax2, ax3), (ax3, ax4)]:
        x_mid = 0.5 * (aL.get_position().x1 + aR.get_position().x0) - 0.014
        fig.text(x_mid, 0.915, "→", ha="center", va="center", fontsize=14, fontweight="bold", color="#64748B")

    save_figure(fig, "fig10_heatmap_guide", tight=False)


if __name__ == "__main__":
    make_figure()
