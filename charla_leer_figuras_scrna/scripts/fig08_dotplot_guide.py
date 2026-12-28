"""
Figura 08 (Slide 8): Cómo leer un dot plot.
Izquierda: Los 4 casos conceptuales artificiales (Grande/oscuro, Grande/claro,
           Pequeño/oscuro, Pequeño/claro) explicando frecuencia vs. magnitud.
Derecha:   Dot plot real de nuestro dataset de piel (6 tipos celulares x 11 genes),
           con leyenda de tamaño (% células expresando) y color (expresión promedio).
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_TYPES, CELL_COLORS, CMAP_EXPR,
)

apply_editorial_style()


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)

    fig = plt.figure(figsize=(12.2, 5.2), facecolor=BG_SLIDE)
    gs = GridSpec(1, 2, figure=fig, width_ratios=[0.92, 1.48], wspace=0.18)

    # ==================================================================
    # IZQUIERDA: 4 casos conceptuales (2x2 limpio)
    # ==================================================================
    axL = fig.add_subplot(gs[0, 0])
    axL.set_xlim(0, 10)
    axL.set_ylim(0, 10)
    axL.axis("off")

    axL.text(5.0, 9.75, "1. Cómo decodificar cada punto", ha="center", va="top",
             fontsize=11.0, fontweight="bold", color=INK_DARK)
    axL.text(5.0, 9.15, "Tamaño = % células expresando  ·  Color = intensidad promedio",
             ha="center", va="top", fontsize=8.3, color=INK_MID)

    # 4 tarjetas en cuadrícula 2x2
    cases = [
        # (x0, y0, size_r, expr_norm, title, desc, example)
        (0.35, 4.75, 0.72, 0.92, "Grande y oscuro",
         "Muchas células (~90%)\nNivel alto de expresión", "Ej. Krt5 en Q. basales"),
        (5.25, 4.75, 0.72, 0.28, "Grande y claro",
         "Muchas células (~90%)\nNivel bajo de expresión", "Ej. Actb (basal ubicuo)"),
        (0.35, 0.70, 0.34, 0.92, "Pequeño y oscuro",
         "Pocas células (~20%)\npero muy alto nivel", "Ej. Mki67 (subgrupo activo)"),
        (5.25, 0.70, 0.34, 0.22, "Pequeño y claro",
         "Pocas células (~15%)\ny nivel muy bajo", "Ej. Ruido o señal residual"),
    ]

    for (x0, y0, r, col_v, title, desc, ex) in cases:
        card = patches.FancyBboxPatch(
            (x0, y0), 4.40, 3.65,
            boxstyle="round,pad=0.08,rounding_size=0.35",
            facecolor=BG_PANEL, edgecolor=BORDER_LIGHT, lw=1.3
        )
        axL.add_patch(card)

        # Círculo demostrativo centrado arriba
        cx, cy = x0 + 2.20, y0 + 2.55
        # Aro de referencia sutil (100%)
        ref_ring = patches.Circle((cx, cy), 0.78, facecolor="none",
                                  edgecolor="#E2E8F0", lw=1.0, ls="--")
        axL.add_patch(ref_ring)
        dot = patches.Circle((cx, cy), r, facecolor=CMAP_EXPR(col_v),
                             edgecolor="#475569", lw=0.8)
        axL.add_patch(dot)

        axL.text(cx, y0 + 1.48, title, ha="center", va="center",
                 fontsize=9.5, fontweight="bold", color=INK_DARK)
        axL.text(cx, y0 + 0.85, desc, ha="center", va="center",
                 fontsize=8.0, color=INK_MID, linespacing=1.22)
        axL.text(cx, y0 + 0.26, ex, ha="center", va="center",
                 fontsize=7.5, color="#2A7B88", style="italic", fontweight="medium")

    axL.text(
        5.0, 0.02,
        "Consejo: revisa siempre la leyenda para saber si el color es\nexpresión promedio en células activas o escalada por gen (Z-score).",
        ha="center", va="bottom", fontsize=7.4, color=INK_MID, style="italic", linespacing=1.22,
    )

    # ==================================================================
    # DERECHA: Dot plot real de nuestro dataset de piel
    # ==================================================================
    axR = fig.add_subplot(gs[0, 1])
    axR.set_facecolor(BG_PANEL)

    genes_show = [
        "Krt5", "Krt14", "Krt10", "Col1a1", "Csf1r",
        "Cd3d", "Ly6g", "Ptprc", "S100a8", "Mki67", "Actb"
    ]
    ct_order = list(reversed(CELL_TYPES))  # De arriba a abajo en el gráfico

    pct_mat = np.zeros((len(ct_order), len(genes_show)))
    mean_mat = np.zeros((len(ct_order), len(genes_show)))

    for i, ct in enumerate(ct_order):
        sub_e = expr.loc[meta["cell_type"] == ct, genes_show]
        pos = sub_e > 0.25
        pct_mat[i, :] = pos.mean(axis=0).values * 100.0
        # Promedio en células con expresión detectada (estándar en dot plots para separar frecuencia vs. intensidad!)
        for j, g in enumerate(genes_show):
            vals_pos = sub_e.loc[pos[g], g]
            mean_mat[i, j] = vals_pos.mean() if len(vals_pos) >= 3 else sub_e[g].mean()

    # Rejilla suave de fondo
    for i in range(len(ct_order)):
        axR.axhline(i, color="#F1F5F9", lw=1.0, zorder=0)
    for j in range(len(genes_show)):
        axR.axvline(j, color="#F1F5F9", lw=1.0, zorder=0)

    # Separador visual entre marcadores de identidad y estados / basal
    axR.axvline(6.5, color="#CBD5E1", lw=1.2, ls="--", zorder=1)
    axR.text(3.0, len(ct_order) - 0.18, "Marcadores de identidad", ha="center", va="bottom",
             fontsize=8.3, fontweight="bold", color=INK_MID)
    axR.text(8.5, len(ct_order) - 0.18, "Compartido / Estado / Basal", ha="center", va="bottom",
             fontsize=8.3, fontweight="bold", color=INK_MID)

    xs, ys, sizes, colors = [], [], [], []
    for i in range(len(ct_order)):
        for j in range(len(genes_show)):
            xs.append(j)
            ys.append(i)
            # Tamaño proporcional al % de células (área)
            p = pct_mat[i, j]
            sizes.append(max(10.0, (p / 100.0) * 340.0))
            colors.append(mean_mat[i, j])

    sc = axR.scatter(
        xs, ys, s=sizes, c=colors, cmap=CMAP_EXPR, vmin=0, vmax=3.5,
        edgecolors="#475569", linewidths=0.55, zorder=3
    )

    axR.set_xticks(range(len(genes_show)))
    axR.set_xticklabels(genes_show, rotation=40, ha="right", fontsize=9.3, style="italic", fontweight="bold", color=INK_DARK)
    axR.set_yticks(range(len(ct_order)))
    axR.set_yticklabels(ct_order, fontsize=9.2, color=INK_DARK)
    axR.set_xlim(-0.75, len(genes_show) - 0.25)
    axR.set_ylim(-0.65, len(ct_order) + 0.15)
    axR.tick_params(length=0, pad=6)

    # Puntos de color del tipo celular al lado izquierdo del eje Y
    for i, ct in enumerate(ct_order):
        axR.scatter([-0.68], [i], s=55, marker="s", color=CELL_COLORS[ct], edgecolors="none", zorder=4)

    for sp in axR.spines.values():
        sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(1.1)

    axR.set_title("2. Dot plot de nuestro dataset de piel", fontsize=11.0, fontweight="bold", pad=12, color=INK_DARK)

    # Destacar Mki67 (pequeño y oscuro) y Actb (grande y claro) con anotaciones sutiles
    basal_y = ct_order.index("Queratinocitos basales")
    axR.annotate(
        "Pequeño y\noscuro",
        xy=(9, basal_y), xytext=(8.9, basal_y - 1.55),
        ha="center", va="top", fontsize=7.6, fontweight="bold", color="#6B4696",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#F6F2FA", edgecolor="#C5B3DF", lw=0.9),
        arrowprops=dict(arrowstyle="-|>", color="#6B4696", lw=1.1),
        zorder=5,
    )

    # Leyenda inferior derecha: Tamaño (% células) + Color (expresión promedio)
    leg_size = fig.add_axes([0.46, 0.025, 0.26, 0.10])
    leg_size.axis("off")
    leg_size.set_xlim(0, 10)
    leg_size.set_ylim(0, 2)
    leg_size.text(0.0, 1.55, "% células expresando:", fontsize=8.3, fontweight="bold", color=INK_DARK, va="center")
    for idx_p, (pct_val, xp) in enumerate([(20, 1.4), (50, 4.1), (80, 6.8), (100, 9.2)]):
        leg_size.scatter([xp], [0.55], s=(pct_val / 100.0) * 280.0, color="#94A3B8", edgecolors="#475569", lw=0.6)
        leg_size.text(xp, 0.02, f"{pct_val}%", ha="center", va="top", fontsize=7.8, color=INK_MID)

    cax = fig.add_axes([0.76, 0.068, 0.20, 0.026])
    cb = fig.colorbar(sc, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor("#CBD5E1")
    cb.set_ticks([0, 1.5, 3.0])
    cb.set_ticklabels(["0", "1.5", "3.0+"])
    cb.ax.tick_params(labelsize=7.8, color=INK_MID)
    cb.set_label("Expresión promedio (en cél. activas)", fontsize=8.0, fontweight="bold", color=INK_DARK, labelpad=3)

    fig.subplots_adjust(left=0.02, right=0.985, top=0.90, bottom=0.23)
    save_figure(fig, "fig08_dotplot_guide", tight=False)


if __name__ == "__main__":
    make_figure()
