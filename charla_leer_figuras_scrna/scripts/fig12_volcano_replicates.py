"""
Figura 12 (Slide 12): ¿Cuándo una diferencia es biológicamente relevante?
Combina tres piezas clave:
  Arriba-izquierda: Diseño A (10,000 células de 1 ratón/condición -> n=1) vs.
                    Diseño B (10,000 células en 5 ratones independientes/condición -> n=5, pseudobulk).
  Abajo-izquierda:  Expresión pseudobulk de S100a8 por ratón (5 sanos vs. 5 inflamados),
                    mostrando reproducibilidad real entre réplicas biológicas.
  Derecha:          Volcano plot (log2 Fold Change vs. -log10 p-valor ajustado) en Queratinocitos basales,
                    distinguiendo significancia estadística vs. relevancia biológica.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, generate_skin_dataset, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    COND_COLORS,
)

apply_editorial_style()


def _draw_mouse_icon(ax, cx, cy, color, scale=1.0):
    """Dibuja un ícono geométrico minimalista y limpio de un ratón (2D plano)."""
    # Cuerpo ovalado
    body = patches.Ellipse((cx, cy), 0.56 * scale, 0.34 * scale,
                           facecolor=color, edgecolor="#FFFFFF", lw=0.9, zorder=3)
    # Cabeza
    head = patches.Circle((cx + 0.28 * scale, cy + 0.04 * scale), 0.14 * scale,
                          facecolor=color, edgecolor="#FFFFFF", lw=0.7, zorder=4)
    # Oreja
    ear = patches.Circle((cx + 0.22 * scale, cy + 0.16 * scale), 0.08 * scale,
                         facecolor=color, edgecolor="#FFFFFF", lw=0.6, zorder=5)
    # Cola fina
    ax.plot([cx - 0.26 * scale, cx - 0.44 * scale, cx - 0.52 * scale],
            [cy, cy + 0.06 * scale, cy + 0.16 * scale],
            color=color, lw=1.2 * scale, solid_capstyle="round", zorder=2)
    ax.add_patch(body)
    ax.add_patch(head)
    ax.add_patch(ear)


def make_figure():
    meta, expr = generate_skin_dataset(seed=42)
    rng = np.random.default_rng(2026)

    fig = plt.figure(figsize=(12.2, 5.25), facecolor=BG_SLIDE)
    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.02, 1.18], height_ratios=[1.12, 1.0],
                  wspace=0.22, hspace=0.34)

    # ==================================================================
    # ARRIBA-IZQUIERDA: 1 ratón (10,000 cél.) vs. 5 ratones (10,000 cél.)
    # ==================================================================
    ax_d = fig.add_subplot(gs[0, 0])
    ax_d.set_xlim(0, 10)
    ax_d.set_ylim(0, 5.4)
    ax_d.axis("off")

    ax_d.text(5.0, 5.30, "1. Células ≠ réplicas biológicas (concepto de pseudobulk)",
              ha="center", va="top", fontsize=10.0, fontweight="bold", color=INK_DARK)

    # Tarjeta A: 1 ratón por condición (NO recomendado)
    card_a = patches.FancyBboxPatch((0.15, 2.55), 9.70, 2.25,
                                    boxstyle="round,pad=0.08,rounding_size=0.28",
                                    facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=1.3)
    ax_d.add_patch(card_a)
    ax_d.text(0.45, 4.55, "✗  10,000 células de 1 solo ratón por condición",
              ha="left", va="top", fontsize=8.8, fontweight="bold", color="#C84B31")
    _draw_mouse_icon(ax_d, 1.45, 3.35, COND_COLORS["Piel sana"], scale=1.15)
    ax_d.text(2.35, 3.35, "vs.", ha="center", va="center", fontsize=8.5, fontweight="bold", color=INK_MID)
    _draw_mouse_icon(ax_d, 3.35, 3.35, COND_COLORS["Piel inflamada"], scale=1.15)

    ax_d.text(
        4.45, 3.45,
        "Aunque haya 10,000 células,\nsigue siendo n = 1 por grupo.\nTratar cada célula como independiente\ninfla artificialmente los p-valores.",
        ha="left", va="center", fontsize=7.8, color=INK_DARK, linespacing=1.26,
    )

    # Tarjeta B: 5 ratones independientes por condición (Recomendado)
    card_b = patches.FancyBboxPatch((0.15, 0.12), 9.70, 2.25,
                                    boxstyle="round,pad=0.08,rounding_size=0.28",
                                    facecolor="#EFFAF3", edgecolor="#A7DFC0", lw=1.3)
    ax_d.add_patch(card_b)
    ax_d.text(0.45, 2.12, "✓  10,000 células repartidas en 5 ratones por condición",
              ha="left", va="top", fontsize=8.8, fontweight="bold", color="#2F855A")

    for i in range(5):
        _draw_mouse_icon(ax_d, 0.90 + i * 0.68, 1.30, COND_COLORS["Piel sana"], scale=0.68)
        _draw_mouse_icon(ax_d, 0.90 + i * 0.68, 0.62, COND_COLORS["Piel inflamada"], scale=0.68)

    ax_d.text(
        4.45, 1.00,
        "n = 5 réplicas biológicas reales.\nPseudobulk agrega las células por\nratón y tipo celular para probar si el\ncambio es consistente entre individuos.",
        ha="left", va="center", fontsize=7.8, color=INK_DARK, linespacing=1.26,
    )

    # ==================================================================
    # ABAJO-IZQUIERDA: Expresión pseudobulk por ratón (S100a8 en Q. basales)
    # ==================================================================
    ax_pb = fig.add_subplot(gs[1, 0])
    ax_pb.set_facecolor(BG_PANEL)

    basal_df = meta[meta["cell_type"] == "Queratinocitos basales"].copy()
    basal_df["S100a8"] = expr.loc[basal_df.index, "S100a8"].values
    pb = basal_df.groupby(["condition", "mouse"])["S100a8"].mean().reset_index()

    for xi, cond in enumerate(["Piel sana", "Piel inflamada"]):
        sub = pb[pb["condition"] == cond].sort_values("mouse")
        vals = sub["S100a8"].values
        col = COND_COLORS[cond]
        # Barra de media + SEM
        mu = vals.mean()
        sd = vals.std(ddof=1)
        ax_pb.bar(xi, mu, width=0.44, facecolor=col, alpha=0.22, edgecolor=col, lw=1.6, zorder=2)
        ax_pb.errorbar(xi, mu, yerr=sd, fmt="none", ecolor=INK_DARK, elinewidth=1.4, capsize=4, zorder=3)
        # Cada punto = 1 ratón (réplica biológica)
        offsets = np.linspace(-0.16, 0.16, len(vals))
        ax_pb.scatter(xi + offsets, vals, s=54, color=col, edgecolor="#FFFFFF", lw=1.0, zorder=4)
        for ox, v, mname in zip(offsets, vals, sub["mouse"]):
            num = mname.split("_")[1]
            y_off = 0.23 if (cond == "Piel inflamada" and num == "3") else 0.14
            ax_pb.text(xi + ox, v + y_off, f"R{num}", ha="center", va="bottom",
                       fontsize=6.9, color=INK_MID, fontweight="bold")

    ax_pb.set_xlim(-0.55, 1.55)
    ax_pb.set_ylim(0, 3.65)
    ax_pb.set_xticks([0, 1])
    ax_pb.set_xticklabels(["Piel sana\n(5 ratones)", "Piel inflamada\n(5 ratones)"],
                          fontsize=8.9, fontweight="bold", color=INK_DARK)
    ax_pb.set_ylabel("S100a8 promedio\npor ratón (pseudobulk)", fontsize=8.6, color=INK_DARK)
    ax_pb.set_title("2. Validación por animal: S100a8 en Queratinocitos basales",
                    fontsize=9.6, fontweight="bold", pad=8, color=INK_DARK)
    ax_pb.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")
    ax_pb.set_axisbelow(True)
    ax_pb.text(0.5, 3.18, "Cambio consistente\nen los 5 animales", ha="center", va="center",
               fontsize=8.0, fontweight="bold", color="#2F855A",
               bbox=dict(boxstyle="round,pad=0.24", facecolor="#EFFAF3", edgecolor="#A7DFC0", lw=0.9))

    # ==================================================================
    # DERECHA: Volcano plot (Queratinocitos basales: Inflamada vs. Sana)
    # ==================================================================
    ax_v = fig.add_subplot(gs[:, 1])
    ax_v.set_facecolor(BG_PANEL)

    # Generar ~450 genes de fondo realistas + genes destacados
    n_bg = 440
    lfc_bg = rng.normal(0.0, 0.52, size=n_bg)
    # Relación en "V" realista entre magnitud de efecto y -log10(p)
    nlp_bg = 0.45 + 1.35 * (lfc_bg ** 2) + rng.exponential(0.55, size=n_bg)
    nlp_bg = np.clip(nlp_bg, 0.05, 8.8)

    # Añadir algunos genes con p muy pequeño pero efecto biológico minúsculo (trampa clásica!)
    trap_lfc = np.array([0.26, -0.22, 0.31, 0.19])
    trap_nlp = np.array([6.8, 5.4, 5.9, 4.9])

    # Genes biológicamente destacados (coherentes con todo nuestro dataset)
    named_genes = [
        # (nombre, log2FC, -log10_padj, dx_label, dy_label)
        ("S100a8",  3.25, 9.6, -0.15,  0.45),
        ("S100a9",  3.05, 8.8,  0.15, -0.58),
        ("Krt6a",   2.75, 8.3, -0.35,  0.50),
        ("Sprr2a",  2.35, 7.1,  0.22,  0.45),
        ("Cxcl2",   2.15, 6.2,  0.28, -0.50),
        ("Il1b",    1.75, 5.1,  0.30,  0.35),
        ("Mki67",   1.35, 4.1,  0.35, -0.45),
        ("Krt10",  -1.95, 6.4, -0.20,  0.52),
        ("Lor",    -2.25, 7.2,  0.15,  0.48),
        ("Flg",    -1.65, 4.6, -0.35, -0.48),
    ]

    lfc_all = np.concatenate([lfc_bg, trap_lfc, [g[1] for g in named_genes]])
    nlp_all = np.concatenate([nlp_bg, trap_nlp, [g[2] for g in named_genes]])

    fc_thr = 1.0
    p_thr = -np.log10(0.05)  # ~1.30

    is_up = (lfc_all >= fc_thr) & (nlp_all >= p_thr)
    is_dn = (lfc_all <= -fc_thr) & (nlp_all >= p_thr)
    is_ns = ~(is_up | is_dn)

    # Puntos
    ax_v.scatter(lfc_all[is_ns], nlp_all[is_ns], s=18, color="#CBD5E1", alpha=0.72, edgecolors="none", zorder=2)
    ax_v.scatter(lfc_all[is_dn], nlp_all[is_dn], s=24, color="#3B82A6", alpha=0.84, edgecolors="none", zorder=3)
    ax_v.scatter(lfc_all[is_up], nlp_all[is_up], s=24, color="#D95F43", alpha=0.86, edgecolors="none", zorder=3)

    # Resaltar genes nombrados
    for gname, gx, gy, dx, dy in named_genes:
        col_g = "#B2182B" if gx > 0 else "#2166AC"
        ax_v.scatter([gx], [gy], s=44, color=col_g, edgecolor="#FFFFFF", lw=0.8, zorder=5)
        ax_v.annotate(
            gname, xy=(gx, gy), xytext=(gx + dx, gy + dy),
            ha="center", va="center", fontsize=8.3, fontweight="bold", style="italic", color=INK_DARK,
            arrowprops=dict(arrowstyle="-", color="#94A3B8", lw=0.8),
            zorder=6,
        )

    # Resaltar el punto "trampa": estadísticamente significativo pero cambio diminuto
    ax_v.scatter([trap_lfc[0]], [trap_nlp[0]], s=54, facecolor="#F59E0B", edgecolor=INK_DARK, lw=1.0, zorder=5)
    ax_v.annotate(
        "p muy pequeño,\npero cambio diminuto\n(¿relevancia biológica?)",
        xy=(trap_lfc[0], trap_nlp[0]), xytext=(-0.15, 9.45),
        ha="center", va="center", fontsize=7.8, fontweight="bold", color="#92400E",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FEF3C7", edgecolor="#FCD34D", lw=1.0),
        arrowprops=dict(arrowstyle="-|>", color="#B45309", lw=1.2, connectionstyle="arc3,rad=0.12"),
        zorder=6,
    )

    # Umbrales con líneas punteadas limpias
    ax_v.axvline(fc_thr, color="#94A3B8", lw=1.0, ls="--", zorder=1)
    ax_v.axvline(-fc_thr, color="#94A3B8", lw=1.0, ls="--", zorder=1)
    ax_v.axhline(p_thr, color="#94A3B8", lw=1.0, ls="--", zorder=1)
    ax_v.text(-3.55, p_thr + 0.16, "p ajustado = 0.05", fontsize=7.5, color=INK_MID, ha="left")

    # Etiquetas de dirección en las esquinas inferiores
    ax_v.text(-2.45, 0.35, "← Menor en inflamada", ha="center", va="bottom",
              fontsize=8.2, fontweight="bold", color="#2B6CB0")
    ax_v.text(2.45, 0.35, "Mayor en inflamada →", ha="center", va="bottom",
              fontsize=8.2, fontweight="bold", color="#C84B31")

    ax_v.set_xlim(-3.75, 3.95)
    ax_v.set_ylim(-0.1, 10.65)
    ax_v.set_xlabel("log₂ Fold Change  (magnitud y dirección del cambio)", fontsize=9.5, fontweight="medium")
    ax_v.set_ylabel("−log₁₀ (p-valor ajustado)  (confianza estadística)", fontsize=9.5, fontweight="medium")
    ax_v.set_title("3. Volcano plot: Queratinocitos basales (Inflamada vs. Sana)",
                   fontsize=10.3, fontweight="bold", pad=10, color=INK_DARK)
    for sp in ("left", "bottom"):
        ax_v.spines[sp].set_color("#CBD5E1")

    fig.subplots_adjust(left=0.065, right=0.985, top=0.91, bottom=0.11)
    save_figure(fig, "fig12_volcano_replicates", tight=False)


if __name__ == "__main__":
    make_figure()
