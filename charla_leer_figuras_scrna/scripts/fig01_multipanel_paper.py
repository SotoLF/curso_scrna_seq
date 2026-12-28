"""
Figura 01 (Slide 1) y Figura 13 (Slide 13): La figura multipanel completa (Paneles A-G).
Representa una figura realista de un paper de scRNA-seq construida con EXACTAMENTE el mismo
dataset de piel sana vs. inflamada que recorre toda la charla:
  A. Diseño experimental (Piel sana vs. Piel inflamada, n=5 ratones/condición)
  B. UMAP anotado (6 poblaciones celulares)
  C. Dot plot de genes marcadores
  D. Feature plot (S100a8)
  E. Composición celular (barplot apilado)
  F. Volcano plot (Queratinocitos basales: Inflamada vs. Sana)
  G. Heatmap de programas transcripcionales (Z-score)

Genera dos versiones perfectamente coherentes:
  - fig01_multipanel_paper.png       (formato ancho 12.2x5.25 para Slide 1: impacto visual inicial)
  - fig13_multipanel_walkthrough.png (formato 8.2x5.25 con insignias A-G coloreadas por parte para Slide 13)
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, clean_umap_axes, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_TYPES, CELL_COLORS, COND_COLORS, CMAP_EXPR, CMAP_ZSCORE, PART_COLORS,
)

apply_editorial_style()


def _badge(ax, letter, color=INK_DARK, colored_pill=False):
    if colored_pill:
        ax.text(
            -0.14, 1.07, f" {letter} ", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=8.4, fontweight="bold", color="#FFFFFF",
            bbox=dict(boxstyle="round,pad=0.16", facecolor=color, edgecolor="none"),
            clip_on=False,
        )
    else:
        ax.text(
            -0.08, 1.06, letter, transform=ax.transAxes,
            ha="left", va="bottom", fontsize=11.0, fontweight="bold", color=INK_DARK,
            clip_on=False,
        )


def build_multipanel(figsize, out_name, colored_badges=False, compact=False):
    meta, expr = generate_skin_dataset(seed=42)
    rng = np.random.default_rng(2026)

    fig = plt.figure(figsize=figsize, facecolor=BG_SLIDE)
    gs = GridSpec(
        2, 4, figure=fig,
        width_ratios=[0.95, 1.15, 1.25, 1.05],
        height_ratios=[1.05, 1.05],
        wspace=0.34 if not compact else 0.40,
        hspace=0.44 if not compact else 0.48,
    )

    fs_t = 8.8 if not compact else 7.8
    fs_ax = 7.4 if not compact else 6.6

    # ==================================================================
    # A. Diseño experimental
    # ==================================================================
    axA = fig.add_subplot(gs[0, 0])
    axA.set_xlim(0, 10)
    axA.set_ylim(0, 10)
    axA.axis("off")
    _badge(axA, "A", PART_COLORS[1], colored_badges)
    axA.set_title("Diseño exp." if compact else "Diseño experimental", fontsize=fs_t, fontweight="bold", pad=8, color=INK_DARK, loc="right" if compact else "center")

    # Tarjeta limpia
    axA.add_patch(patches.FancyBboxPatch((0.2, 0.3), 9.6, 9.3, boxstyle="round,pad=0.1,rounding_size=0.4",
                                         facecolor=BG_PANEL, edgecolor=BORDER_LIGHT, lw=1.0))

    # Dos condiciones
    lbl_sana = "Sana" if compact else "Piel sana"
    lbl_infl = "Inflamada" if compact else "Piel inflamada"
    lbl_n = "n = 5" if compact else "n = 5 ratones"
    axA.add_patch(patches.FancyBboxPatch((0.55, 6.6), 4.15, 2.3, boxstyle="round,pad=0.05,rounding_size=0.3",
                                         facecolor="#EFF6FF", edgecolor=COND_COLORS["Piel sana"], lw=1.2))
    axA.text(2.62, 8.15, lbl_sana, ha="center", va="center", fontsize=fs_ax + 0.2, fontweight="bold", color=COND_COLORS["Piel sana"])
    axA.text(2.62, 7.15, lbl_n, ha="center", va="center", fontsize=fs_ax - 0.4, color=INK_MID)

    axA.add_patch(patches.FancyBboxPatch((5.30, 6.6), 4.15, 2.3, boxstyle="round,pad=0.05,rounding_size=0.3",
                                         facecolor="#FFF5F3", edgecolor=COND_COLORS["Piel inflamada"], lw=1.2))
    axA.text(7.38, 8.15, lbl_infl, ha="center", va="center", fontsize=fs_ax + 0.2, fontweight="bold", color=COND_COLORS["Piel inflamada"])
    axA.text(7.38, 7.15, lbl_n, ha="center", va="center", fontsize=fs_ax - 0.4, color=INK_MID)

    # Flecha hacia abajo
    axA.annotate("", xy=(5.0, 4.9), xytext=(5.0, 6.35),
                 arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.3))
    axA.add_patch(patches.FancyBboxPatch((1.3, 3.2), 7.4, 1.55, boxstyle="round,pad=0.05,rounding_size=0.25",
                                         facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=1.0))
    axA.text(5.0, 3.98, "Disociación + scRNA-seq", ha="center", va="center",
             fontsize=fs_ax + 0.1, fontweight="bold", color=INK_DARK)

    axA.annotate("", xy=(5.0, 2.15), xytext=(5.0, 3.05),
                 arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.3))
    axA.add_patch(patches.FancyBboxPatch((1.3, 0.7), 7.4, 1.35, boxstyle="round,pad=0.05,rounding_size=0.25",
                                         facecolor="#F1F5F9", edgecolor="#94A3B8", lw=1.0))
    axA.text(5.0, 1.38, "2,400 células · 6 poblaciones", ha="center", va="center",
             fontsize=fs_ax, fontweight="medium", color=INK_DARK)

    # ==================================================================
    # B. UMAP anotado
    # ==================================================================
    axB = fig.add_subplot(gs[0, 1])
    axB.set_facecolor(BG_PANEL)
    _badge(axB, "B", PART_COLORS[2], colored_badges)
    axB.scatter(meta["umap1"], meta["umap2"], c=meta["cell_type"].map(CELL_COLORS).values,
                s=5.5 if not compact else 4.0, alpha=0.82, edgecolors="none", rasterized=True)
    short_lbls = {
        "Queratinocitos basales": ("Q. bas.", -2.5, -0.5),
        "Queratinocitos dif.":    ("Q. dif.", -0.5,  3.5),
        "Fibroblastos":           ("Fib.",    -1.0, -3.5),
        "Macrófagos":             ("Mac.",     2.8, -2.6),
        "Células T":              ("T",        3.3,  3.4),
        "Neutrófilos":            ("Neut.",    4.5,  0.2),
    }
    for ct, (lbl, lx, ly) in short_lbls.items():
        axB.text(lx, ly, lbl, ha="center", va="center", fontsize=fs_ax - 0.5, fontweight="bold", color=INK_DARK,
                 bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor=CELL_COLORS[ct], lw=1.0, alpha=0.90))
    axB.set_xlim(-6.0, 6.4)
    axB.set_ylim(-5.0, 5.0)
    clean_umap_axes(axB, show_mini_arrows=True)
    for sp in axB.spines.values():
        sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(0.9)
    axB.set_title("Mapa celular (UMAP)", fontsize=fs_t, fontweight="bold", pad=8)

    # ==================================================================
    # C. Dot plot de marcadores
    # ==================================================================
    axC = fig.add_subplot(gs[0, 2])
    axC.set_facecolor(BG_PANEL)
    _badge(axC, "C", PART_COLORS[3], colored_badges)

    genes_dot = ["Krt5", "Krt10", "Col1a1", "Csf1r", "Cd3d", "Ly6g"]
    ct_rev = list(reversed(CELL_TYPES))
    short_y = ["Neutróf.", "Células T", "Macróf.", "Fibrob.", "Q. dif.", "Q. basal"]

    xs, ys, sz, col = [], [], [], []
    for i, ct in enumerate(ct_rev):
        sub_e = expr.loc[meta["cell_type"] == ct, genes_dot]
        pct = (sub_e > 0.25).mean(axis=0).values
        mu = sub_e.mean(axis=0).values
        for j in range(len(genes_dot)):
            xs.append(j); ys.append(i)
            sz.append(max(6.0, pct[j] * (125.0 if not compact else 85.0)))
            col.append(mu[j])
    axC.scatter(xs, ys, s=sz, c=col, cmap=CMAP_EXPR, vmin=0, vmax=3.5, edgecolors="#475569", lw=0.45, zorder=3)
    axC.set_xticks(range(len(genes_dot)))
    axC.set_xticklabels(genes_dot, rotation=38, ha="right", fontsize=fs_ax, style="italic", fontweight="bold")
    axC.set_yticks(range(len(short_y)))
    axC.set_yticklabels(short_y, fontsize=fs_ax)
    axC.set_xlim(-0.6, len(genes_dot) - 0.4)
    axC.set_ylim(-0.6, len(short_y) - 0.4)
    axC.tick_params(length=0, pad=3)
    axC.grid(True, color="#F1F5F9", lw=0.8, zorder=0)
    for sp in axC.spines.values():
        sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(0.9)
    axC.set_title("Marcadores (Dot plot)", fontsize=fs_t, fontweight="bold", pad=8)

    # ==================================================================
    # D. Feature plot (S100a8)
    # ==================================================================
    axD = fig.add_subplot(gs[0, 3])
    axD.set_facecolor(BG_PANEL)
    _badge(axD, "D", PART_COLORS[2], colored_badges)
    vals = expr["S100a8"].values
    order = np.argsort(vals)
    scD = axD.scatter(meta["umap1"].values[order], meta["umap2"].values[order],
                      c=vals[order], cmap=CMAP_EXPR, vmin=0, vmax=4.2,
                      s=5.5 if not compact else 4.0, alpha=0.86, edgecolors="none", rasterized=True)
    axD.set_xlim(-6.0, 6.4)
    axD.set_ylim(-5.0, 5.0)
    clean_umap_axes(axD, show_mini_arrows=False)
    for sp in axD.spines.values():
        sp.set_visible(True); sp.set_edgecolor(BORDER_LIGHT); sp.set_linewidth(0.9)
    axD.set_title("Expresión: S100a8", fontsize=fs_t, fontweight="bold", pad=8)
    # Mini barra de color interior
    caxD = axD.inset_axes([0.06, 0.06, 0.34, 0.06])
    cbD = plt.colorbar(scD, cax=caxD, orientation="horizontal")
    cbD.outline.set_edgecolor("#CBD5E1")
    cbD.set_ticks([0, 4])
    cbD.set_ticklabels(["0", "Alto"])
    cbD.ax.tick_params(labelsize=6.2, length=1, pad=1)

    # ==================================================================
    # E. Composición celular (Stacked barplot)
    # ==================================================================
    axE = fig.add_subplot(gs[1, 0])
    axE.set_facecolor(BG_PANEL)
    _badge(axE, "E", PART_COLORS[4], colored_badges)

    conds = ["Sana", "Inflam."]
    cond_full = ["Piel sana", "Piel inflamada"]
    bottoms = np.zeros(2)
    ct_bar = ["Neutrófilos", "Macrófagos", "Células T", "Fibroblastos", "Queratinocitos dif.", "Queratinocitos basales"]
    for ct in ct_bar:
        vals_c = [((meta["condition"] == cf) & (meta["cell_type"] == ct)).sum() /
                  (meta["condition"] == cf).sum() * 100.0 for cf in cond_full]
        axE.bar(conds, vals_c, bottom=bottoms, width=0.52, color=CELL_COLORS[ct], edgecolor="#FFFFFF", lw=0.8)
        if ct == "Neutrófilos":
            for xi, v in enumerate(vals_c):
                axE.text(xi, v / 2, f"{v:.0f}%", ha="center", va="center",
                         fontsize=fs_ax, fontweight="bold", color="#FFFFFF")
        bottoms += np.array(vals_c)
    axE.set_ylim(0, 102)
    axE.set_ylabel("% de células", fontsize=fs_ax)
    axE.tick_params(axis="x", labelsize=fs_ax + 0.3)
    axE.tick_params(axis="y", labelsize=fs_ax - 0.3)
    axE.set_title("Composición" if compact else "Composición celular", fontsize=fs_t, fontweight="bold", pad=8, loc="right" if compact else "center")

    # ==================================================================
    # F. Volcano plot (Queratinocitos basales)
    # ==================================================================
    axF = fig.add_subplot(gs[1, 1:3])
    axF.set_facecolor(BG_PANEL)
    _badge(axF, "F", PART_COLORS[4], colored_badges)

    n_bg = 320
    lfc_bg = rng.normal(0.0, 0.52, size=n_bg)
    nlp_bg = np.clip(0.45 + 1.30 * (lfc_bg ** 2) + rng.exponential(0.50, size=n_bg), 0.05, 8.2)
    named = [
        ("S100a8",  3.25, 9.5, -0.35, -0.45),
        ("Krt6a",   2.75, 8.2, -0.55,  0.40),
        ("Cxcl2",   2.15, 6.2,  0.35, -0.45),
        ("Sprr2a",  2.35, 7.1,  0.35,  0.35),
        ("Lor",    -2.25, 7.2,  0.25,  0.40),
        ("Krt10",  -1.95, 6.3, -0.45, -0.50),
    ]
    lfc = np.concatenate([lfc_bg, [g[1] for g in named]])
    nlp = np.concatenate([nlp_bg, [g[2] for g in named]])
    up = (lfc >= 1.0) & (nlp >= 1.3)
    dn = (lfc <= -1.0) & (nlp >= 1.3)
    ns = ~(up | dn)

    axF.scatter(lfc[ns], nlp[ns], s=10, color="#CBD5E1", alpha=0.70, edgecolors="none")
    axF.scatter(lfc[dn], nlp[dn], s=14, color="#3B82A6", alpha=0.85, edgecolors="none")
    axF.scatter(lfc[up], nlp[up], s=14, color="#D95F43", alpha=0.86, edgecolors="none")
    for gn, gx, gy, dx, dy in named:
        c = "#B2182B" if gx > 0 else "#2166AC"
        axF.scatter([gx], [gy], s=26, color=c, edgecolor="#FFFFFF", lw=0.6, zorder=5)
        axF.text(gx + dx, gy + dy, gn, fontsize=fs_ax - 0.1, fontweight="bold", style="italic",
                 color=INK_DARK, ha="center", va="center")
    axF.axvline(1.0, color="#94A3B8", lw=0.8, ls="--")
    axF.axvline(-1.0, color="#94A3B8", lw=0.8, ls="--")
    axF.axhline(1.3, color="#94A3B8", lw=0.8, ls="--")
    axF.set_xlim(-3.6, 3.8)
    axF.set_ylim(-0.1, 10.6)
    axF.set_xlabel("log₂ Fold Change (Inflamada vs. Sana)", fontsize=fs_ax)
    axF.set_ylabel("−log₁₀ p ajustado", fontsize=fs_ax)
    axF.tick_params(labelsize=fs_ax - 0.4)
    axF.set_title("Expresión diferencial en Q. basales (Volcano)", fontsize=fs_t, fontweight="bold", pad=8)

    # ==================================================================
    # G. Heatmap de programas transcripcionales
    # ==================================================================
    axG = fig.add_subplot(gs[1, 3])
    _badge(axG, "G", PART_COLORS[3], colored_badges)

    groups_h = [
        ("Qb\nsana", (meta["cell_type"] == "Queratinocitos basales") & (meta["condition"] == "Piel sana")),
        ("Qb\ninfl.", (meta["cell_type"] == "Queratinocitos basales") & (meta["condition"] == "Piel inflamada")),
        ("Qdif", meta["cell_type"] == "Queratinocitos dif."),
        ("Mac", meta["cell_type"] == "Macrófagos"),
        ("Neut", meta["cell_type"] == "Neutrófilos"),
    ]
    genes_h = ["Krt10", "Krt5", "S100a8", "Krt6a", "Cxcl2", "Mki67", "Top2a"]
    m_h = np.zeros((len(genes_h), len(groups_h)))
    for j, (_, msk) in enumerate(groups_h):
        m_h[:, j] = expr.loc[msk, genes_h].mean(axis=0).values
    z_h = (m_h - m_h.mean(axis=1, keepdims=True)) / (m_h.std(axis=1, keepdims=True) + 1e-8)

    axG.imshow(z_h, cmap=CMAP_ZSCORE, vmin=-1.7, vmax=1.7, aspect="auto")
    axG.set_xticks(range(len(groups_h)))
    axG.set_xticklabels([g[0] for g in groups_h], fontsize=fs_ax - 0.6)
    axG.set_yticks(range(len(genes_h)))
    axG.set_yticklabels(genes_h, fontsize=fs_ax - 0.2, style="italic", fontweight="bold")
    axG.tick_params(length=0, pad=2)
    for y_s in (1.5, 4.5):
        axG.axhline(y_s, color="#FFFFFF", lw=1.8)
    axG.set_title("Programas (Z)" if compact else "Programas (Heatmap Z)", fontsize=fs_t, fontweight="bold", pad=8, loc="right" if compact else "center")

    # Barras laterales de módulos muy limpias
    for y0, y1, mc in [(0, 1, "#2A7B88"), (2, 4, "#C84B31"), (5, 6, "#6B4696")]:
        axG.plot([4.68, 4.68], [y0 - 0.32, y1 + 0.32], color=mc, lw=3.0, solid_capstyle="round", clip_on=False)

    fig.subplots_adjust(left=0.055, right=0.975, top=0.91, bottom=0.10)
    save_figure(fig, out_name, tight=False)


if __name__ == "__main__":
    build_multipanel(figsize=(12.2, 5.25), out_name="fig01_multipanel_paper", colored_badges=False, compact=False)
    build_multipanel(figsize=(8.1, 5.25), out_name="fig13_multipanel_walkthrough", colored_badges=True, compact=True)
