"""
Figura 06 (Slide 6): ¿Cómo sabemos qué célula es cuál?
Fila superior: Tres UMAPs consecutivos:
  1) UMAP gris sin etiquetas
  2) UMAP coloreado por clusters numerados (0..5)
  3) UMAP anotado por tipos celulares con nuestra paleta de referencia
Fila inferior: 6 mini feature plots de genes marcadores canónicos que justifican cada anotación.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, clean_umap_axes, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_TYPES, CELL_COLORS, CMAP_EXPR,
)

apply_editorial_style()

# Paleta neutra/algorítmica distinta para clusters sin anotar (enfatiza que son solo números)
CLUSTER_PALETTE = {
    0: "#64748B",
    1: "#94A3B8",
    2: "#475569",
    3: "#8B9CB0",
    4: "#52667A",
    5: "#7C8FA6",
}


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)

    fig = plt.figure(figsize=(12.2, 5.25), facecolor=BG_SLIDE)
    gs = GridSpec(2, 6, figure=fig, height_ratios=[1.55, 1.0], wspace=0.18, hspace=0.42)

    # Centroides de cada cluster para colocar etiquetas nítidas
    centroids = meta.groupby("cell_type")[["umap1", "umap2"]].median()
    cluster_centroids = meta.groupby("cluster")[["umap1", "umap2"]].median()

    # ------------------------------------------------------------------
    # Top 1: UMAP gris sin anotar
    # ------------------------------------------------------------------
    ax1 = fig.add_subplot(gs[0, 0:2])
    ax1.set_facecolor(BG_PANEL)
    ax1.scatter(meta["umap1"], meta["umap2"], c="#94A3B8", s=8, alpha=0.68, edgecolors="none", rasterized=True)
    clean_umap_axes(ax1)
    for sp in ax1.spines.values():
        sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(1.0)
    ax1.set_title("1. UMAP sin etiquetas", fontsize=10.5, fontweight="bold", pad=7, color=INK_DARK)
    ax1.text(0.5, 0.94, "Vemos grupos de células,\npero aún no sabemos quiénes son",
             transform=ax1.transAxes, ha="center", va="top", fontsize=7.9, color=INK_MID,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#F8FAFC", edgecolor=BORDER_LIGHT, lw=0.8))

    # ------------------------------------------------------------------
    # Top 2: UMAP coloreado por clusters numerados (0..5)
    # ------------------------------------------------------------------
    ax2 = fig.add_subplot(gs[0, 2:4])
    ax2.set_facecolor(BG_PANEL)
    # Usar paleta categórica sobria diferente para ilustrar que son IDs arbitrarios
    alg_cols = ["#4E79A7", "#A0CBE8", "#B07AA1", "#76B7B2", "#BAB0AC", "#F28E2B"]
    c_cols = [alg_cols[c] for c in meta["cluster"]]
    ax2.scatter(meta["umap1"], meta["umap2"], c=c_cols, s=8, alpha=0.78, edgecolors="none", rasterized=True)
    for cl, row in cluster_centroids.iterrows():
        ax2.text(
            row["umap1"], row["umap2"], f"C{cl}",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color=INK_DARK,
            bbox=dict(boxstyle="circle,pad=0.22", facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.0, alpha=0.92),
        )
    clean_umap_axes(ax2)
    for sp in ax2.spines.values():
        sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(1.0)
    ax2.set_title("2. Clustering (grupos matemáticos)", fontsize=10.5, fontweight="bold", pad=7, color=INK_DARK)

    # ------------------------------------------------------------------
    # Top 3: UMAP anotado por tipos celulares
    # ------------------------------------------------------------------
    ax3 = fig.add_subplot(gs[0, 4:6])
    ax3.set_facecolor(BG_PANEL)
    t_cols = meta["cell_type"].map(CELL_COLORS).values
    ax3.scatter(meta["umap1"], meta["umap2"], c=t_cols, s=8, alpha=0.82, edgecolors="none", rasterized=True)

    label_offsets = {
        "Queratinocitos basales": (-2.4, -0.35),
        "Queratinocitos dif.":    (-0.5,  3.55),
        "Fibroblastos":           (-1.0, -3.55),
        "Macrófagos":             ( 2.8, -2.55),
        "Células T":              ( 3.2,  3.45),
        "Neutrófilos":            ( 4.6,  0.30),
    }
    short_names = {
        "Queratinocitos basales": "Q. basales",
        "Queratinocitos dif.":    "Q. diferenc.",
        "Fibroblastos":           "Fibroblastos",
        "Macrófagos":             "Macrófagos",
        "Células T":              "Células T",
        "Neutrófilos":            "Neutrófilos",
    }
    for ct, (lx, ly) in label_offsets.items():
        ax3.text(
            lx, ly, short_names[ct], ha="center", va="center",
            fontsize=7.9, fontweight="bold", color=INK_DARK,
            bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFFFFF",
                      edgecolor=CELL_COLORS[ct], lw=1.3, alpha=0.92),
        )
    clean_umap_axes(ax3)
    for sp in ax3.spines.values():
        sp.set_visible(True); sp.set_edgecolor("#2F855A"); sp.set_linewidth(1.3)
    ax3.set_title("3. Anotación biológica (identidad)", fontsize=10.5, fontweight="bold", pad=7, color="#2F855A")

    # Flechas sutiles entre los 3 UMAPs (en coordenadas de figura)
    for xf in (0.338, 0.662):
        fig.text(xf, 0.67, "→", ha="center", va="center", fontsize=19, fontweight="bold", color="#64748B")

    # ------------------------------------------------------------------
    # Fila inferior: 6 mini feature plots de genes marcadores canónicos
    # ------------------------------------------------------------------
    markers = [
        ("Krt5",   "Q. basales",    "Krt5, Krt14",   "Queratinocitos basales"),
        ("Krt10",  "Q. diferenc.",  "Krt1, Krt10",   "Queratinocitos dif."),
        ("Col1a1", "Fibroblastos",  "Col1a1, Dcn",   "Fibroblastos"),
        ("Csf1r",  "Macrófagos",    "Csf1r, Adgre1", "Macrófagos"),
        ("Cd3d",   "Células T",     "Cd3d, Cd3e",    "Células T"),
        ("Ly6g",   "Neutrófilos",   "Ly6g, Csf3r",   "Neutrófilos"),
    ]

    for idx, (gene, short_ct, pair_txt, ct_key) in enumerate(markers):
        axm = fig.add_subplot(gs[1, idx])
        axm.set_facecolor(BG_PANEL)
        vals = expr[gene].values
        order = np.argsort(vals)
        axm.scatter(
            meta["umap1"].values[order], meta["umap2"].values[order],
            c=vals[order], cmap=CMAP_EXPR, vmin=0, vmax=4.2,
            s=4.5, alpha=0.88, edgecolors="none", rasterized=True
        )
        clean_umap_axes(axm, show_mini_arrows=False)
        for sp in axm.spines.values():
            sp.set_visible(True); sp.set_edgecolor(CELL_COLORS[ct_key]); sp.set_linewidth(1.1)
        axm.set_title(f"{gene}", fontsize=9.8, fontweight="bold", style="italic", color=INK_DARK, pad=4)
        axm.text(0.5, -0.14, f"{short_ct}\n({pair_txt})", transform=axm.transAxes,
                 ha="center", va="top", fontsize=7.6, color=INK_MID, linespacing=1.18)

    # Etiqueta guía de la fila inferior (bien separada de los títulos de los genes)
    fig.text(0.020, 0.432, "Genes marcadores canónicos (combinaciones que confirman cada identidad celular):",
             fontsize=8.9, fontweight="bold", color=INK_DARK)

    fig.subplots_adjust(left=0.02, right=0.985, top=0.92, bottom=0.11)
    save_figure(fig, "fig06_clustering_annotation", tight=False)


if __name__ == "__main__":
    make_figure()
