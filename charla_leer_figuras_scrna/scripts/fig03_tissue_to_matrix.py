"""
Figura 03 (Slide 3): ¿Qué mide exactamente el scRNA-seq?
Flujo visual limpio:
  1. Tejido (piel) -> 2. Disociación en células individuales ->
  3. Moléculas de ARN etiquetadas (Barcode celular + UMI) ->
  4. Matriz de expresión (8 células x 6 genes) con nota intuitiva sobre ceros y normalización.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_COLORS, CMAP_MATRIX, PART_COLORS,
)

apply_editorial_style()


def _arrow(ax, x0, y0, x1, y1, color="#64748B"):
    ax.annotate(
        "", xy=(x1, y1), xytext=(x0, y0),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.8, mutation_scale=13),
    )


def make_figure():
    fig = plt.figure(figsize=(12.2, 5.2), facecolor=BG_SLIDE)

    # ==================================================================
    # IZQUIERDA: Esquema de flujo (Tejido -> Células -> ARN + Barcodes)
    # ==================================================================
    ax = fig.add_axes([0.012, 0.04, 0.515, 0.90])
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    accent = PART_COLORS[1]

    # --- Paso 1: Tejido ---
    p1 = patches.FancyBboxPatch((0.2, 4.35), 3.25, 2.75, boxstyle="round,pad=0.12,rounding_size=0.30",
                                facecolor=BG_PANEL, edgecolor=BORDER_LIGHT, lw=1.4)
    ax.add_patch(p1)
    ax.text(1.82, 6.85, "1. Tejido (piel)", ha="center", va="top",
            fontsize=10.2, fontweight="bold", color=INK_DARK)
    # Capas del tejido (epidermis + dermis)
    ax.add_patch(patches.FancyBboxPatch((0.55, 5.55), 2.55, 0.85, boxstyle="round,pad=0.04,rounding_size=0.18",
                                        facecolor="#E6F2F4", edgecolor="#2A7B88", lw=1.0))
    ax.add_patch(patches.FancyBboxPatch((0.55, 4.58), 2.55, 0.88, boxstyle="round,pad=0.04,rounding_size=0.18",
                                        facecolor="#FDF4E7", edgecolor="#D9A05B", lw=1.0))
    tissue_cells = [
        (0.95, 5.98, CELL_COLORS["Queratinocitos basales"]),
        (1.55, 5.98, CELL_COLORS["Queratinocitos basales"]),
        (2.15, 5.98, CELL_COLORS["Queratinocitos dif."]),
        (2.72, 5.98, CELL_COLORS["Queratinocitos dif."]),
        (1.05, 5.00, CELL_COLORS["Fibroblastos"]),
        (1.82, 5.05, CELL_COLORS["Macrófagos"]),
        (2.58, 4.98, CELL_COLORS["Neutrófilos"]),
    ]
    for cx, cy, col in tissue_cells:
        ax.add_patch(patches.Circle((cx, cy), 0.21, facecolor=col, edgecolor="#FFFFFF", lw=1.2, alpha=0.92))

    # Flecha 1 -> 2
    _arrow(ax, 3.60, 5.75, 4.30, 5.75, color=accent)
    ax.text(3.95, 6.18, "Disociación", ha="center", va="bottom", fontsize=7.8, color=INK_MID, fontweight="medium")

    # --- Paso 2: Células individuales ---
    p2 = patches.FancyBboxPatch((4.45, 4.35), 3.25, 2.75, boxstyle="round,pad=0.12,rounding_size=0.30",
                                facecolor=BG_PANEL, edgecolor=BORDER_LIGHT, lw=1.4)
    ax.add_patch(p2)
    ax.text(6.07, 6.85, "2. Células individuales", ha="center", va="top",
            fontsize=10.2, fontweight="bold", color=INK_DARK)
    # 4 gotitas / compartimentos con 1 célula cada uno
    drops = [
        (5.25, 5.95, CELL_COLORS["Queratinocitos basales"], "C1"),
        (6.88, 5.95, CELL_COLORS["Queratinocitos dif."], "C2"),
        (5.25, 4.92, CELL_COLORS["Células T"], "C3"),
        (6.88, 4.92, CELL_COLORS["Neutrófilos"], "C4"),
    ]
    for dx, dy, col, lbl in drops:
        # Gota
        ax.add_patch(patches.Circle((dx, dy), 0.44, facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=1.2, ls="--"))
        # Célula dentro
        ax.add_patch(patches.Circle((dx, dy), 0.25, facecolor=col, edgecolor="#FFFFFF", lw=1.2, alpha=0.92))
        ax.text(dx, dy, lbl, ha="center", va="center", fontsize=7.5, fontweight="bold", color="#FFFFFF")

    # Flecha 2 -> 3
    _arrow(ax, 7.85, 5.75, 8.55, 5.75, color=accent)
    ax.text(8.20, 6.18, "Captura\nde ARN", ha="center", va="bottom", fontsize=7.8, color=INK_MID, fontweight="medium")

    # --- Paso 3: Moléculas de ARN + Barcode + UMI ---
    p3 = patches.FancyBboxPatch((8.70, 4.35), 3.15, 2.75, boxstyle="round,pad=0.12,rounding_size=0.30",
                                facecolor=BG_PANEL, edgecolor=BORDER_LIGHT, lw=1.4)
    ax.add_patch(p3)
    ax.text(10.27, 6.85, "3. Moléculas de ARN", ha="center", va="top",
            fontsize=10.2, fontweight="bold", color=INK_DARK)

    # Dibujar 3 moléculas de ARN con etiqueta Barcode + UMI + Gen
    y_mols = [6.08, 5.45, 4.82]
    mol_labels = [("Krt5", "#2A7B88"), ("Krt14", "#2A7B88"), ("S100a8", "#E15759")]
    umi_cols = ["#F59E0B", "#10B981", "#8B5CF6"]
    for ym, (gname, gcol), ucol in zip(y_mols, mol_labels, umi_cols):
        # Cell barcode (azul fijo para la misma célula)
        ax.add_patch(patches.FancyBboxPatch((8.92, ym - 0.14), 0.72, 0.28,
                                            boxstyle="round,pad=0.02,rounding_size=0.06",
                                            facecolor="#2B6CB0", edgecolor="none"))
        # UMI (único por molécula)
        ax.add_patch(patches.FancyBboxPatch((9.70, ym - 0.14), 0.50, 0.28,
                                            boxstyle="round,pad=0.02,rounding_size=0.06",
                                            facecolor=ucol, edgecolor="none"))
        # Transcrito de ARN
        ax.add_patch(patches.FancyBboxPatch((10.26, ym - 0.14), 1.38, 0.28,
                                            boxstyle="round,pad=0.02,rounding_size=0.06",
                                            facecolor="#EDF2F7", edgecolor=gcol, lw=1.1))
        ax.text(10.95, ym, gname, ha="center", va="center", fontsize=7.6, fontweight="bold", color=INK_DARK, style="italic")

    ax.text(9.26, 4.42, "Barcode", ha="center", va="bottom", fontsize=6.5, fontweight="bold", color="#2B6CB0")
    ax.text(9.96, 4.42, "UMI", ha="center", va="bottom", fontsize=6.5, fontweight="bold", color="#B45309")
    ax.text(10.98, 4.42, "ARNm", ha="center", va="bottom", fontsize=6.5, fontweight="bold", color=INK_MID)

    # --- Tarjetas conceptuales inferiores (Barcode/UMI, Ceros, Normalización) ---
    cards = [
        (
            0.20, 0.30, 3.68, 3.45, "#2B6CB0",
            "Etiquetas moleculares",
            "• Cell barcode: indica de\n  qué célula vino cada ARN.\n\n"
            "• UMI: cuenta moléculas\n  únicas y evita duplicados\n  de amplificación (PCR)."
        ),
        (
            4.16, 0.30, 3.68, 3.45, "#C07A1C",
            "¿Qué significa un cero (0)?",
            "• El gen realmente no se\n  expresa en esa célula,\n\n"
            "• O sí estaba presente, pero\n  no fue capturado (dropout).\n  ¡Cero ≠ ausencia segura!"
        ),
        (
            8.12, 0.30, 3.73, 3.45, "#2F855A",
            "¿Por qué normalizar?",
            "• Algunas células capturan\n  2,000 UMIs y otras 8,000.\n\n"
            "• Normalizar ajusta por\n  profundidad total para\n  comparar células de forma justa."
        ),
    ]
    for cx, cy, cw, ch, col, title, body in cards:
        box = patches.FancyBboxPatch((cx, cy), cw, ch, boxstyle="round,pad=0.10,rounding_size=0.28",
                                     facecolor=BG_PANEL, edgecolor=BORDER_LIGHT, lw=1.3)
        ax.add_patch(box)
        # Franja superior de acento
        top_bar = patches.FancyBboxPatch((cx + 0.08, cy + ch - 0.14), cw - 0.16, 0.10,
                                         boxstyle="round,pad=0.01,rounding_size=0.05",
                                         facecolor=col, edgecolor="none")
        ax.add_patch(top_bar)
        ax.text(cx + 0.18, cy + ch - 0.36, title, ha="left", va="top",
                fontsize=8.5, fontweight="bold", color=col)
        ax.text(cx + 0.18, cy + ch - 0.88, body, ha="left", va="top",
                fontsize=7.6, color=INK_DARK, linespacing=1.30)

    # ==================================================================
    # DERECHA: Matriz de expresión (8 células x 6 genes)
    # ==================================================================
    ax_m = fig.add_axes([0.648, 0.18, 0.335, 0.67])

    genes = ["Krt5", "Krt10", "Col1a1", "Cd3d", "Csf1r", "Ly6g"]
    cells = [
        "C1 · Q. basal",
        "C2 · Q. basal",
        "C3 · Q. dif.",
        "C4 · Fibroblasto",
        "C5 · Célula T",
        "C6 · Macrófago",
        "C7 · Neutrófilo",
        "C8 · Neutrófilo",
    ]
    cell_cols = [
        CELL_COLORS["Queratinocitos basales"],
        CELL_COLORS["Queratinocitos basales"],
        CELL_COLORS["Queratinocitos dif."],
        CELL_COLORS["Fibroblastos"],
        CELL_COLORS["Células T"],
        CELL_COLORS["Macrófagos"],
        CELL_COLORS["Neutrófilos"],
        CELL_COLORS["Neutrófilos"],
    ]

    # Conteos normalizados ilustrativos (8 x 6) con abundantes ceros realistas
    mat = np.array([
        [3.6, 0.0, 0.0, 0.0, 0.0, 0.0],
        [3.1, 0.4, 0.0, 0.0, 0.0, 0.0],
        [0.5, 4.1, 0.0, 0.0, 0.0, 0.0],
        [0.0, 0.0, 3.9, 0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 3.4, 0.0, 0.0],
        [0.0, 0.0, 0.0, 0.0, 3.2, 0.0],
        [0.0, 0.0, 0.0, 0.0, 0.3, 3.8],
        [0.0, 0.0, 0.0, 0.0, 0.0, 3.5],
    ])

    im = ax_m.imshow(mat, cmap=CMAP_MATRIX, vmin=0, vmax=4.2, aspect="auto")

    # Cuadrícula blanca nítida entre celdas
    ax_m.set_xticks(np.arange(len(genes)))
    ax_m.set_xticklabels(genes, fontsize=9.8, fontweight="bold", style="italic", color=INK_DARK)
    ax_m.xaxis.tick_top()
    ax_m.set_yticks(np.arange(len(cells)))
    ax_m.set_yticklabels(cells, fontsize=8.8, color=INK_DARK)
    ax_m.tick_params(length=0, pad=6)

    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            v = mat[i, j]
            txt = "0" if v == 0 else f"{v:.1f}"
            col_txt = "#FFFFFF" if v >= 2.2 else (INK_MID if v == 0 else INK_DARK)
            fw = "bold" if v > 0 else "normal"
            ax_m.text(j, i, txt, ha="center", va="center", fontsize=9.2, color=col_txt, fontweight=fw)

    # Líneas blancas separadoras
    ax_m.set_xticks(np.arange(-0.5, len(genes), 1), minor=True)
    ax_m.set_yticks(np.arange(-0.5, len(cells), 1), minor=True)
    ax_m.grid(which="minor", color="#FFFFFF", linestyle="-", linewidth=2.2)
    ax_m.tick_params(which="minor", bottom=False, left=False, top=False, right=False)
    for sp in ax_m.spines.values():
        sp.set_visible(False)

    # Puntos de color del tipo celular junto al eje Y
    for idx, ccol in enumerate(cell_cols):
        ax_m.plot(-0.62, idx, marker="s", markersize=7.5, color=ccol, clip_on=False)

    ax_m.set_title("4. Matriz de expresión (8 células × 6 genes)",
                   fontsize=10.4, fontweight="bold", pad=26, color=INK_DARK)

    # Resaltar una fila como "vector de expresión de 1 célula"
    rect = patches.Rectangle((-0.48, -0.48), len(genes) - 0.04, 0.96,
                             linewidth=2.2, edgecolor="#C84B31", facecolor="none", zorder=5)
    ax_m.add_patch(rect)

    # Barra de color discreta a la izquierda debajo de la matriz + etiqueta roja a la derecha (cero solapamiento)
    cax = fig.add_axes([0.565, 0.085, 0.165, 0.025])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor("#CBD5E1")
    cb.set_ticks([0, 2, 4])
    cb.ax.tick_params(labelsize=7.8, color=INK_MID)
    cb.set_label("Expresión normalizada (log)", fontsize=7.8, color=INK_MID, labelpad=2)

    fig.text(
        0.865, 0.085,
        "Fila roja = vector de expresión\nde una sola célula",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color="#C84B31",
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=1.0),
    )

    save_figure(fig, "fig03_tissue_to_matrix", tight=False)


if __name__ == "__main__":
    make_figure()
