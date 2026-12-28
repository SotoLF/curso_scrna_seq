"""
Figura 02 (Slide 2): ¿Por qué necesitamos resolución de célula única?
Bulk RNA-seq muestra el mismo aumento (3x) de un gen inflamatorio (S100a8)
entre piel sana y piel inflamada, pero tres escenarios celulares completamente
distintos producen exactamente el mismo promedio en bulk.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_COLORS, COND_COLORS, CMAP_EXPR,
)

apply_editorial_style()


def draw_tissue_patch(ax, title, subtitle, cells_spec, border_color=BORDER_LIGHT, badge=None):
    """
    Dibuja un esquema limpio y plano (vectorial 2D) de un corte de tejido con células
    coloreadas según su tipo celular (borde) e intensidad de expresión del gen (relleno).
    cells_spec: lista de (x, y, radius, expr_level 0..1, cell_type_key)
    """
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.05)
    ax.set_aspect("equal")
    ax.axis("off")

    # Tarjeta redondeada de fondo
    card = patches.FancyBboxPatch(
        (0.25, 0.25), 9.5, 5.05,
        boxstyle="round,pad=0.15,rounding_size=0.45",
        facecolor=BG_PANEL, edgecolor=border_color, linewidth=1.6,
    )
    ax.add_patch(card)

    # Banda sutil de epidermis / dermis
    epiderm = patches.FancyBboxPatch(
        (0.45, 2.95), 9.1, 2.15,
        boxstyle="round,pad=0.05,rounding_size=0.3",
        facecolor="#F8FAFC", edgecolor="none",
    )
    ax.add_patch(epiderm)

    # Dibujar cada célula (círculo limpio + núcleo sutil)
    for (x, y, r, expr, ctype) in cells_spec:
        fill_col = CMAP_EXPR(expr)
        edge_col = CELL_COLORS[ctype]
        # Cuerpo celular
        cell = patches.Circle(
            (x, y), r, facecolor=fill_col, edgecolor=edge_col,
            linewidth=2.0, zorder=3
        )
        ax.add_patch(cell)
        # Núcleo minimalista
        nuc_col = "#FFFFFF" if expr > 0.55 else "#64748B"
        nuc = patches.Circle(
            (x + 0.08 * r, y - 0.05 * r), r * 0.30,
            facecolor=nuc_col, edgecolor="none", alpha=0.55, zorder=4
        )
        ax.add_patch(nuc)

    # Título y subtítulo limpios arriba de la tarjeta (cero superposición con borde)
    ax.text(5.0, 6.95, title, ha="center", va="top", fontsize=10.3,
            fontweight="bold", color=INK_DARK)
    if subtitle:
        ax.text(5.0, 6.22, subtitle, ha="center", va="top", fontsize=8.2,
                color=INK_MID)
    if badge:
        ax.text(
            9.52, 5.18, badge, ha="right", va="top", fontsize=7.9,
            fontweight="bold", color="#FFFFFF",
            bbox=dict(boxstyle="round,pad=0.26", facecolor=border_color, edgecolor="none"),
            zorder=6,
        )


def make_figure():
    fig = plt.figure(figsize=(12.2, 5.35), facecolor=BG_SLIDE)
    gs = GridSpec(2, 4, figure=fig, width_ratios=[1.25, 0.25, 1.0, 1.0],
                  height_ratios=[1.0, 1.0], wspace=0.14, hspace=0.22)

    # ------------------------------------------------------------------
    # Panel izquierdo: Señal observada en Bulk RNA-seq (mismo aumento 3x)
    # ------------------------------------------------------------------
    ax_bulk = fig.add_subplot(gs[:, 0])
    ax_bulk.set_facecolor(BG_PANEL)
    for sp in ("left", "bottom"):
        ax_bulk.spines[sp].set_color("#CBD5E1")

    conds = ["Piel\nsana", "Piel\ninflamada"]
    vals = [1.0, 3.0]
    bars = ax_bulk.bar(
        conds, vals, width=0.52,
        color=[COND_COLORS["Piel sana"], COND_COLORS["Piel inflamada"]],
        edgecolor="none", zorder=3
    )
    ax_bulk.set_ylim(0, 3.95)
    ax_bulk.set_ylabel("Expresión promedio del tejido\n(gen inflamatorio, ej. S100a8)", fontsize=9.8, fontweight="medium")
    ax_bulk.set_title("Lo que ve el bulk RNA-seq\n(promedio del tejido completo)", fontsize=10.8, fontweight="bold", pad=12)
    ax_bulk.yaxis.grid(True, linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax_bulk.set_axisbelow(True)

    # Etiquetas numéricas + flecha 3x
    for bar, v in zip(bars, vals):
        ax_bulk.text(bar.get_x() + bar.get_width() / 2, v + 0.12, f"{v:.1f}×",
                     ha="center", va="bottom", fontsize=11, fontweight="bold", color=INK_DARK)

    ax_bulk.annotate(
        "", xy=(1, 3.45), xytext=(0, 1.55),
        arrowprops=dict(arrowstyle="-|>", color=COND_COLORS["Piel inflamada"], lw=1.8,
                        connectionstyle="arc3,rad=-0.22"),
    )
    ax_bulk.text(0.45, 2.95, "+200%\n(3× más señal)", ha="center", va="center",
                 fontsize=9.2, fontweight="bold", color=COND_COLORS["Piel inflamada"],
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=1.0))

    ax_bulk.text(
        0.5, -0.17,
        "El tejido se homogeneiza:\nperdemos quién expresa qué.",
        transform=ax_bulk.transAxes, ha="center", va="top",
        fontsize=8.6, color=INK_MID, style="italic",
    )

    # ------------------------------------------------------------------
    # Columna conectora con flechas hacia las 3 hipótesis
    # ------------------------------------------------------------------
    ax_conn = fig.add_subplot(gs[:, 1])
    ax_conn.axis("off")
    ax_conn.set_xlim(0, 1)
    ax_conn.set_ylim(0, 1)
    ax_conn.text(0.5, 0.50, "¿Qué ocurrió\nen las\ncélulas?", ha="center", va="center",
                 fontsize=9.3, fontweight="bold", color=INK_DARK,
                 bbox=dict(boxstyle="round,pad=0.38", facecolor="#EDF2F7", edgecolor="#CBD5E1", lw=1.1))
    for y_end in (0.78, 0.22):
        ax_conn.annotate(
            "", xy=(0.98, y_end), xytext=(0.55, 0.50 + (0.11 if y_end > 0.5 else -0.11)),
            arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.4,
                            connectionstyle=f"arc3,rad={-0.18 if y_end > 0.5 else 0.18}"),
        )

    # Coordenadas base para 12 células bien espaciadas dentro de cada tejido
    # Fila superior (6 queratinocitos), fila inferior (6 células dérmicas/inmunes)
    top_xy = [(1.4, 4.15), (2.8, 4.25), (4.2, 4.10), (5.6, 4.25), (7.0, 4.10), (8.4, 4.20)]
    bot_xy = [(1.5, 1.65), (2.9, 1.50), (4.3, 1.70), (5.7, 1.55), (7.1, 1.70), (8.5, 1.55)]

    # 0) Referencia: Piel sana (suma total de expresión = 1.2 -> promedio = 0.10 -> 1.0x)
    healthy_cells = [
        (x, y, 0.50, 0.08, "Queratinocitos basales") for (x, y) in top_xy
    ] + [
        (bot_xy[0][0], bot_xy[0][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[1][0], bot_xy[1][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[2][0], bot_xy[2][1], 0.48, 0.06, "Macrófagos"),
        (bot_xy[3][0], bot_xy[3][1], 0.48, 0.04, "Células T"),
        (bot_xy[4][0], bot_xy[4][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[5][0], bot_xy[5][1], 0.50, 0.50, "Neutrófilos"),  # 1 neutrófilo activo
    ]

    # Escenario 1: Más células expresando el gen (reclutamiento de neutrófilos, mismo nivel por célula)
    scen1_cells = [
        (x, y, 0.50, 0.08, "Queratinocitos basales") for (x, y) in top_xy
    ] + [
        (bot_xy[0][0], bot_xy[0][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[1][0], bot_xy[1][1], 0.50, 0.52, "Neutrófilos"),
        (bot_xy[2][0], bot_xy[2][1], 0.50, 0.52, "Neutrófilos"),
        (bot_xy[3][0], bot_xy[3][1], 0.50, 0.52, "Neutrófilos"),
        (bot_xy[4][0], bot_xy[4][1], 0.50, 0.52, "Neutrófilos"),
        (bot_xy[5][0], bot_xy[5][1], 0.50, 0.52, "Neutrófilos"),
    ]

    # Escenario 2: Mismas células, pero mayor expresión dentro del mismo tipo celular
    scen2_cells = [
        (x, y, 0.50, 0.46, "Queratinocitos basales") for (x, y) in top_xy
    ] + [
        (bot_xy[0][0], bot_xy[0][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[1][0], bot_xy[1][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[2][0], bot_xy[2][1], 0.48, 0.08, "Macrófagos"),
        (bot_xy[3][0], bot_xy[3][1], 0.48, 0.04, "Células T"),
        (bot_xy[4][0], bot_xy[4][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[5][0], bot_xy[5][1], 0.50, 0.50, "Neutrófilos"),
    ]

    # Escenario 3: Ambos mecanismos simultáneos (más neutrófilos + queratinocitos activados)
    scen3_cells = [
        (top_xy[0][0], top_xy[0][1], 0.50, 0.34, "Queratinocitos basales"),
        (top_xy[1][0], top_xy[1][1], 0.50, 0.38, "Queratinocitos basales"),
        (top_xy[2][0], top_xy[2][1], 0.50, 0.36, "Queratinocitos basales"),
        (top_xy[3][0], top_xy[3][1], 0.50, 0.34, "Queratinocitos basales"),
        (top_xy[4][0], top_xy[4][1], 0.50, 0.36, "Queratinocitos basales"),
        (top_xy[5][0], top_xy[5][1], 0.50, 0.32, "Queratinocitos basales"),
    ] + [
        (bot_xy[0][0], bot_xy[0][1], 0.48, 0.04, "Fibroblastos"),
        (bot_xy[1][0], bot_xy[1][1], 0.48, 0.14, "Macrófagos"),
        (bot_xy[2][0], bot_xy[2][1], 0.48, 0.04, "Células T"),
        (bot_xy[3][0], bot_xy[3][1], 0.50, 0.48, "Neutrófilos"),
        (bot_xy[4][0], bot_xy[4][1], 0.50, 0.48, "Neutrófilos"),
        (bot_xy[5][0], bot_xy[5][1], 0.50, 0.48, "Neutrófilos"),
    ]

    ax0 = fig.add_subplot(gs[0, 2])
    draw_tissue_patch(
        ax0,
        "Referencia: Piel sana",
        "Pocas células expresan el gen",
        healthy_cells,
        border_color=COND_COLORS["Piel sana"],
        badge="Bulk = 1.0×",
    )

    ax1 = fig.add_subplot(gs[0, 3])
    draw_tissue_patch(
        ax1,
        "Escenario A: Más células expresando",
        "Infiltración de neutrófilos (cambio en composición)",
        scen1_cells,
        border_color="#C84B31",
        badge="Bulk = 3.0×",
    )

    ax2 = fig.add_subplot(gs[1, 2])
    draw_tissue_patch(
        ax2,
        "Escenario B: Mayor expresión celular",
        "Los mismos queratinocitos aumentan el gen",
        scen2_cells,
        border_color="#C07A1C",
        badge="Bulk = 3.0×",
    )

    ax3 = fig.add_subplot(gs[1, 3])
    draw_tissue_patch(
        ax3,
        "Escenario C: Ambos mecanismos",
        "Reclutamiento inmune + activación epitelial",
        scen3_cells,
        border_color="#6B4696",
        badge="Bulk = 3.0×",
    )

    # Leyenda inferior limpia (tipo celular = borde, nivel de expresión = relleno)
    leg_ax = fig.add_axes([0.345, 0.008, 0.42, 0.072])
    leg_ax.axis("off")
    leg_ax.set_xlim(0, 10)
    leg_ax.set_ylim(0, 1)

    # Borde = tipo celular
    leg_ax.text(0.0, 0.55, "Borde:", fontsize=8.0, fontweight="bold", color=INK_DARK, va="center")
    items = [
        ("Queratinocitos", CELL_COLORS["Queratinocitos basales"]),
        ("Fibroblastos", CELL_COLORS["Fibroblastos"]),
        ("Neutrófilos", CELL_COLORS["Neutrófilos"]),
        ("Macrófagos", CELL_COLORS["Macrófagos"]),
    ]
    x_pos = 1.30
    for label, col in items:
        circ = patches.Circle((x_pos, 0.55), 0.16, facecolor="#F8FAFC", edgecolor=col, lw=2.0)
        leg_ax.add_patch(circ)
        leg_ax.text(x_pos + 0.24, 0.55, label, fontsize=7.7, color=INK_MID, va="center")
        x_pos += 2.38 if label == "Queratinocitos" else 2.00

    # Relleno = intensidad de expresión (a la derecha, con aire amplio)
    fig.text(0.865, 0.047, "Relleno (gen):", fontsize=8.0, fontweight="bold",
             color=INK_DARK, ha="right", va="center")
    grad = np.linspace(0, 1, 64).reshape(1, -1)
    cax = fig.add_axes([0.875, 0.033, 0.105, 0.028])
    cax.imshow(grad, aspect="auto", cmap=CMAP_EXPR)
    cax.set_xticks([0, 63])
    cax.set_xticklabels(["Baja", "Alta"], fontsize=7.8, color=INK_MID)
    cax.set_yticks([])
    for sp in cax.spines.values():
        sp.set_edgecolor("#CBD5E1")

    fig.subplots_adjust(left=0.07, right=0.985, top=0.87, bottom=0.11)
    save_figure(fig, "fig02_bulk_vs_singlecell", tight=False)


if __name__ == "__main__":
    make_figure()
