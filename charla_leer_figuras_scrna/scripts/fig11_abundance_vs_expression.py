"""
Figura 11 (Slide 11 — Slide central del talk): ¿Hay más células o están cambiando las mismas?
Regresa a Piel sana vs. Piel inflamada comparando lado a lado los dos mecanismos fundamentales:
  Izquierda — ABUNDANCIA DIFERENCIAL (composición celular):
    • Split UMAP (Piel sana vs. Piel inflamada) con círculo en Neutrófilos
    • Barplot apilado de frecuencias relativas (Neutrófilos: 5% -> 20%)
  Derecha   — EXPRESIÓN DIFERENCIAL (estado transcripcional):
    • Split feature plot de S100a8 con ESCALA DE COLOR COMPARTIDA
    • Violin plot de S100a8 dentro de Queratinocitos basales (Bajo -> Alto)
"""

import numpy as np
from scipy.stats import gaussian_kde
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, clean_umap_axes, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_TYPES, CELL_COLORS, COND_COLORS, CMAP_EXPR,
)

apply_editorial_style()


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)
    m_sana = meta["condition"] == "Piel sana"
    m_infl = meta["condition"] == "Piel inflamada"

    fig = plt.figure(figsize=(12.2, 5.25), facecolor=BG_SLIDE)

    # Lienzo de fondo dedicado (zorder=-10) para las tarjetas contenedor -> SIEMPRE detrás de los gráficos
    ax_bg = fig.add_axes([0, 0, 1, 1], zorder=-10)
    ax_bg.set_xlim(0, 1)
    ax_bg.set_ylim(0, 1)
    ax_bg.axis("off")

    left_card = patches.FancyBboxPatch(
        (0.012, 0.022), 0.476, 0.946,
        boxstyle="round,pad=0.006,rounding_size=0.018",
        facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.2
    )
    right_card = patches.FancyBboxPatch(
        (0.512, 0.022), 0.476, 0.946,
        boxstyle="round,pad=0.006,rounding_size=0.018",
        facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.2
    )
    ax_bg.add_patch(left_card)
    ax_bg.add_patch(right_card)

    # Cabeceras de las dos columnas
    fig.text(0.25, 0.935, "1. ABUNDANCIA DIFERENCIAL  ·  ¿Cambian las proporciones?",
             ha="center", va="center", fontsize=9.8, fontweight="bold", color="#2B6CB0",
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#EFF6FF", edgecolor="#BFDBFE", lw=1.0))
    fig.text(0.75, 0.935, "2. EXPRESIÓN DIFERENCIAL  ·  ¿Cambia el mismo tipo celular?",
             ha="center", va="center", fontsize=9.8, fontweight="bold", color="#C84B31",
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=1.0))

    # ==================================================================
    # COLUMNA IZQUIERDA: Split UMAP + Stacked Barplot
    # ==================================================================
    gs_L = GridSpec(2, 2, figure=fig, left=0.090, right=0.470, top=0.84, bottom=0.225,
                    height_ratios=[1.35, 0.88], wspace=0.10, hspace=0.40)

    for col_idx, (cond_name, mask) in enumerate([("Piel sana", m_sana), ("Piel inflamada", m_infl)]):
        ax = fig.add_subplot(gs_L[0, col_idx])
        ax.set_facecolor("#FAFBFD")
        sub = meta.loc[mask]
        ax.scatter(
            sub["umap1"], sub["umap2"],
            c=sub["cell_type"].map(CELL_COLORS).values,
            s=8, alpha=0.82, edgecolors="none", rasterized=True
        )
        # Círculo destacando el aumento de neutrófilos
        circ = patches.Circle((4.5, 0.2), 1.35, facecolor="none",
                              edgecolor=CELL_COLORS["Neutrófilos"], lw=1.5, ls="--")
        ax.add_patch(circ)
        pct_n = (sub["cell_type"] == "Neutrófilos").mean() * 100
        ax.text(4.1, -3.55, f"Neutrófilos: {pct_n:.0f}%", ha="center", va="center",
                fontsize=7.3, fontweight="bold", color=CELL_COLORS["Neutrófilos"],
                bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor=CELL_COLORS["Neutrófilos"], lw=0.9, alpha=0.92))
        ax.set_xlim(-6.0, 6.5)
        ax.set_ylim(-5.0, 5.0)
        clean_umap_axes(ax, show_mini_arrows=(col_idx == 0))
        for sp in ax.spines.values():
            sp.set_visible(True); sp.set_edgecolor(COND_COLORS[cond_name]); sp.set_linewidth(1.1)
        ax.set_title(cond_name, fontsize=9.4, fontweight="bold", color=COND_COLORS[cond_name], pad=5)

    # Stacked barplot horizontal (súper limpio y fácil de comparar!)
    ax_bar = fig.add_subplot(gs_L[1, :])
    ax_bar.set_facecolor("#FFFFFF")

    cond_list = ["Piel inflamada", "Piel sana"]
    y_pos = np.arange(len(cond_list))
    lefts = np.zeros(len(cond_list))

    # Poner Neutrófilos primero a la izquierda para que la expansión 5% -> 20% salte a la vista
    ct_bar_order = [
        "Neutrófilos",
        "Macrófagos",
        "Células T",
        "Fibroblastos",
        "Queratinocitos dif.",
        "Queratinocitos basales",
    ]
    for ct in ct_bar_order:
        vals = [((meta["condition"] == c) & (meta["cell_type"] == ct)).sum() /
                (meta["condition"] == c).sum() * 100.0 for c in cond_list]
        ax_bar.barh(y_pos, vals, left=lefts, height=0.52, color=CELL_COLORS[ct],
                    edgecolor="#FFFFFF", linewidth=1.2, label=ct)
        # Etiqueta clara en Neutrófilos y Queratinocitos basales
        for yi, (lv, wv) in enumerate(zip(lefts, vals)):
            if ct == "Neutrófilos":
                ax_bar.text(lv + wv / 2, yi, f"{wv:.0f}%", ha="center", va="center",
                            fontsize=8.6, fontweight="bold", color="#FFFFFF")
            elif wv >= 18:
                ax_bar.text(lv + wv / 2, yi, f"{wv:.0f}%", ha="center", va="center",
                            fontsize=7.8, color="#FFFFFF", fontweight="medium")
        lefts += np.array(vals)

    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels(["Piel\ninflamada", "Piel\nsana"], fontsize=8.6, fontweight="bold", color=INK_DARK)
    ax_bar.set_xlim(0, 100)
    ax_bar.set_xlabel("Frecuencia relativa (% de células)", fontsize=8.2, color=INK_MID)
    ax_bar.set_title("Composición celular: Neutrófilos pasan de 5% a 20%", fontsize=9.0, fontweight="bold", pad=6)
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)

    # Leyenda compacta en 2 filas cleanly ABOVE the bottom note
    ax_bar.legend(
        loc="upper center", bbox_to_anchor=(0.45, -0.46), ncol=3,
        fontsize=6.9, handlelength=0.9, handletextpad=0.32, columnspacing=0.72, frameon=False
    )

    # ==================================================================
    # COLUMNA DERECHA: Split Feature Plot (escala compartida) + Violin Plot
    # ==================================================================
    gs_R = GridSpec(2, 2, figure=fig, left=0.575, right=0.922, top=0.84, bottom=0.125,
                    height_ratios=[1.30, 0.95], wspace=0.10, hspace=0.42)

    vmax_shared = 4.2
    last_sc = None
    for col_idx, (cond_name, mask) in enumerate([("Piel sana", m_sana), ("Piel inflamada", m_infl)]):
        ax = fig.add_subplot(gs_R[0, col_idx])
        ax.set_facecolor("#FAFBFD")
        sub_m = meta.loc[mask]
        sub_v = expr.loc[mask, "S100a8"].values
        order = np.argsort(sub_v)
        last_sc = ax.scatter(
            sub_m["umap1"].values[order], sub_m["umap2"].values[order],
            c=sub_v[order], cmap=CMAP_EXPR, vmin=0, vmax=vmax_shared,
            s=8, alpha=0.86, edgecolors="none", rasterized=True
        )
        # Óvalo destacando Queratinocitos basales
        ell = patches.Ellipse((-2.3, 0.35), width=2.4, height=3.8, angle=-10,
                              facecolor="none", edgecolor="#2A7B88", lw=1.4, ls="--")
        ax.add_patch(ell)
        ax.text(-3.2, 3.85, "Q. basales", ha="center", va="center",
                fontsize=7.3, fontweight="bold", color="#2A7B88",
                bbox=dict(boxstyle="round,pad=0.16", facecolor="#FFFFFF", edgecolor="#2A7B88", lw=0.85, alpha=0.92))

        ax.set_xlim(-6.0, 6.5)
        ax.set_ylim(-5.0, 5.0)
        clean_umap_axes(ax, show_mini_arrows=(col_idx == 0))
        for sp in ax.spines.values():
            sp.set_visible(True); sp.set_edgecolor(COND_COLORS[cond_name]); sp.set_linewidth(1.1)
        ax.set_title(f"S100a8 · {cond_name}", fontsize=9.2, fontweight="bold", color=COND_COLORS[cond_name], pad=5)

    # Barra de color compartida a la derecha del Split Feature Plot (dentro de la tarjeta derecha)
    cax = fig.add_axes([0.930, 0.525, 0.011, 0.30])
    cb = fig.colorbar(last_sc, cax=cax)
    cb.outline.set_edgecolor("#CBD5E1")
    cb.set_ticks([0, 2, 4])
    cb.ax.tick_params(labelsize=7.2, color=INK_MID)
    cb.set_label("Escala\ncompartida", fontsize=7.0, color=INK_MID, labelpad=2)

    # Violin plot comparando S100a8 en Queratinocitos basales (Sana vs Inflamada)
    ax_v = fig.add_subplot(gs_R[1, :])
    ax_v.set_facecolor("#FFFFFF")

    rng = np.random.default_rng(99)
    v_sana = expr.loc[m_sana & (meta["cell_type"] == "Queratinocitos basales"), "S100a8"].values
    v_infl = expr.loc[m_infl & (meta["cell_type"] == "Queratinocitos basales"), "S100a8"].values

    y_grid = np.linspace(0, 4.5, 200)
    for xi, (vals, cname) in enumerate([(v_sana, "Piel sana"), (v_infl, "Piel inflamada")]):
        col = COND_COLORS[cname]
        # Añadir leve jitter numérico solo si hay muchos ceros para suavizar KDE
        vals_kde = vals + rng.normal(0, 0.05, size=len(vals))
        kde = gaussian_kde(vals_kde, bw_method=0.30)
        dens = kde(y_grid)
        dens = dens / dens.max() * 0.34
        ax_v.fill_betweenx(y_grid, xi - dens, xi + dens,
                           facecolor=col, alpha=0.32, edgecolor=col, lw=1.7, zorder=3)
        # Puntos submuestreados
        sub_pts = rng.choice(vals, size=min(110, len(vals)), replace=False)
        ax_v.scatter(xi + rng.normal(0, 0.06, len(sub_pts)), sub_pts,
                     s=9, color=col, alpha=0.45, edgecolors="none", zorder=2)
        # Media / mediana
        mu = np.mean(vals)
        ax_v.plot([xi - 0.16, xi + 0.16], [mu, mu], color=INK_DARK, lw=2.3, zorder=5)

    # Flecha indicando el salto transcripcional dentro del mismo tipo celular
    ax_v.annotate(
        "", xy=(0.82, np.mean(v_infl)), xytext=(0.18, np.mean(v_sana) + 0.15),
        arrowprops=dict(arrowstyle="-|>", color="#C84B31", lw=1.7, connectionstyle="arc3,rad=-0.18"),
    )
    ax_v.text(0.47, 2.35, "Activación dentro\ndel mismo tipo celular", ha="center", va="center",
              fontsize=7.9, fontweight="bold", color="#C84B31",
              bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=0.9))

    ax_v.set_xlim(-0.55, 1.55)
    ax_v.set_ylim(-0.15, 4.45)
    ax_v.set_xticks([0, 1])
    ax_v.set_xticklabels(["Piel sana\n(Bajo)", "Piel inflamada\n(Alto)"], fontsize=8.8, fontweight="bold", color=INK_DARK)
    ax_v.set_ylabel("Expresión de S100a8", fontsize=8.8, color=INK_DARK)
    ax_v.set_title("Expresión de S100a8 solo en Queratinocitos basales", fontsize=9.2, fontweight="bold", pad=6)
    ax_v.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")
    ax_v.spines["top"].set_visible(False)
    ax_v.spines["right"].set_visible(False)

    # Nota de advertencia sutil debajo de Abundancia Diferencial
    fig.text(0.25, 0.030, "Nota: si aumenta un tipo celular (%), otros bajan en proporción aunque su número real no cambie.",
             ha="center", va="bottom", fontsize=6.9, color=INK_MID, style="italic")

    save_figure(fig, "fig11_abundance_vs_expression", tight=False)


if __name__ == "__main__":
    make_figure()
