"""
Figura 07 (Slide 7): ¿Dónde se expresa mi gen?
Cuatro feature plots sobre exactamente el mismo UMAP del dataset de piel:
  1) Krt14  -> Marcador específico de identidad (queratinocitos basales)
  2) Ptprc  -> Gen compartido entre varios linajes inmunes (CD45)
  3) S100a8 -> Gen de respuesta inflamatoria (neutrófilos + epitelio activado)
  4) Mki67  -> Estado de proliferación heterogéneo dentro de un mismo cluster
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, clean_umap_axes, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CMAP_EXPR, CELL_COLORS,
)

apply_editorial_style()


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)

    fig = plt.figure(figsize=(12.2, 5.1), facecolor=BG_SLIDE)
    gs = GridSpec(1, 5, figure=fig, width_ratios=[1, 1, 1, 1, 0.14], wspace=0.14)

    panels = [
        (
            "Krt14",
            "1. Marcador específico",
            "Identidad celular",
            "#2A7B88",
            "Restringido a queratinocitos\nbasales; define quiénes son.",
            None,
        ),
        (
            "Ptprc",
            "2. Gen compartido",
            "Linaje inmune (CD45)",
            "#59A14F",
            "Presente en células T,\nmacrófagos y neutrófilos.",
            None,
        ),
        (
            "S100a8",
            "3. Respuesta inflamatoria",
            "Estado activado",
            "#C84B31",
            "Constitutivo en neutrófilos e\ninducido en queratinocitos.",
            None,
        ),
        (
            "Mki67",
            "4. Proliferación celular",
            "Heterogeneidad intracluster",
            "#6B4696",
            "Solo un subgrupo de basales\ny células T está en ciclo celular.",
            (-2.6, 1.55, 1.15),  # círculo destacando la subregión proliferativa
        ),
    ]

    last_sc = None
    for idx, (gene, tag, subtitle, accent, caption, highlight) in enumerate(panels):
        ax = fig.add_subplot(gs[0, idx])
        ax.set_facecolor(BG_PANEL)

        vals = expr[gene].values
        order = np.argsort(vals)
        last_sc = ax.scatter(
            meta["umap1"].values[order], meta["umap2"].values[order],
            c=vals[order], cmap=CMAP_EXPR, vmin=0, vmax=4.2,
            s=9.5, alpha=0.86, edgecolors="none", rasterized=True
        )

        # Destacar subregión proliferativa en Mki67
        if highlight is not None:
            hx, hy, hr = highlight
            circ = patches.Circle((hx, hy), hr, facecolor="none",
                                  edgecolor=accent, lw=1.6, ls="--", zorder=5)
            ax.add_patch(circ)
            ax.annotate(
                "Subgrupo\nproliferativo",
                xy=(hx + 0.55, hy + 0.85), xytext=(2.2, 4.15),
                ha="center", va="center", fontsize=7.8, fontweight="bold", color=accent,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#F6F2FA", edgecolor="#C5B3DF", lw=0.9),
                arrowprops=dict(arrowstyle="-|>", color=accent, lw=1.2),
            )

        ax.set_xlim(-6.0, 6.4)
        ax.set_ylim(-5.0, 5.0)
        clean_umap_axes(ax, show_mini_arrows=(idx == 0))
        for sp in ax.spines.values():
            sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(1.1)

        # Cabecera limpia con píldora superior + nombre del gen en cursiva
        ax.text(0.5, 1.135, tag, transform=ax.transAxes, ha="center", va="bottom",
                fontsize=8.3, fontweight="bold", color="#FFFFFF",
                bbox=dict(boxstyle="round,pad=0.26", facecolor=accent, edgecolor="none"))
        ax.text(0.5, 1.03, f"{gene}  ·  {subtitle}", transform=ax.transAxes,
                ha="center", va="bottom", fontsize=9.4, fontweight="bold", color=INK_DARK)

        # Pie interpretativo debajo de cada panel
        ax.text(0.5, -0.055, caption, transform=ax.transAxes,
                ha="center", va="top", fontsize=8.4, color=INK_MID, linespacing=1.28)

    # Barra de color compartida a la derecha + nota sobre ceros (margen amplio a la derecha)
    cax = fig.add_axes([0.895, 0.24, 0.016, 0.56])
    cb = fig.colorbar(last_sc, cax=cax)
    cb.outline.set_edgecolor("#CBD5E1")
    cb.set_ticks([0, 1, 2, 3, 4])
    cb.set_ticklabels(["0\n(no det.)", "1", "2", "3", "4+"])
    cb.ax.tick_params(labelsize=8.0, color=INK_MID)
    cb.set_label("Expresión normalizada (log)", fontsize=8.4, color=INK_DARK, labelpad=4)

    # Nota de advertencia sutil sobre el gris/cero
    fig.text(
        0.45, 0.025,
        "Nota clave: el gris (0 detectado) no garantiza ausencia biológica del gen — también puede reflejar falta de captura (dropout).",
        ha="center", va="bottom", fontsize=8.4, color=INK_MID, style="italic",
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#F1F5F9", edgecolor="#CBD5E1", lw=0.9),
    )

    fig.subplots_adjust(left=0.02, right=0.88, top=0.82, bottom=0.20)
    save_figure(fig, "fig07_feature_plots", tight=False)


if __name__ == "__main__":
    make_figure()
