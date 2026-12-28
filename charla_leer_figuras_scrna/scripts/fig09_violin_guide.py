"""
Figura 09 (Slide 9): Cómo leer un violin plot.
Izquierda (4 pasos progresivos con los mismos datos de células):
  1) Puntos individuales  ->  2) Histograma rotado  ->  3) Curva de densidad (KDE)  ->  4) Violin plot
Derecha (el punto crítico):
  Dos poblaciones con la MISMA media (μ = 2.0), pero distribuciones completamente distintas:
  una unimodal homogénea vs. una bimodal heterogénea (subpoblación apagada + subpoblación encendida).
"""

import numpy as np
from scipy.stats import gaussian_kde
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
from style_and_data import (
    apply_editorial_style, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    CELL_COLORS, PART_COLORS,
)

apply_editorial_style()


def _draw_violin(ax, vals, x_center, width, color, show_mean=True, show_median=False, show_dots=False, rng=None):
    y_grid = np.linspace(0, 4.6, 220)
    kde = gaussian_kde(vals, bw_method=0.26)
    dens = kde(y_grid)
    dens = dens / dens.max() * (width / 2.0)

    ax.fill_betweenx(y_grid, x_center - dens, x_center + dens,
                     facecolor=color, alpha=0.35, edgecolor=color, linewidth=1.7, zorder=3)
    if show_dots and rng is not None:
        sub = rng.choice(vals, size=min(90, len(vals)), replace=False)
        jit = rng.normal(0, width * 0.08, size=len(sub))
        ax.scatter(x_center + jit, sub, s=10, color=color, alpha=0.55, edgecolors="none", zorder=2)
    if show_median:
        med = np.median(vals)
        q25, q75 = np.percentile(vals, [25, 75])
        ax.plot([x_center, x_center], [q25, q75], color=INK_DARK, lw=3.0, solid_capstyle="round", zorder=4)
        ax.scatter([x_center], [med], s=32, color="#FFFFFF", edgecolor=INK_DARK, lw=1.4, zorder=5)
    if show_mean:
        mu = np.mean(vals)
        ax.plot([x_center - width * 0.42, x_center + width * 0.42], [mu, mu],
                color="#C84B31", lw=2.0, ls="--", zorder=5)


def make_figure():
    rng = np.random.default_rng(123)

    # Datos de ejemplo para la construcción paso a paso (expresión de S100a8 en queratinocitos inflamados)
    n_demo = 180
    demo_vals = np.concatenate([
        rng.normal(2.65, 0.48, size=125),
        rng.normal(0.55, 0.25, size=55),
    ])
    demo_vals = np.clip(demo_vals, 0.0, 4.4)

    fig = plt.figure(figsize=(12.2, 5.2), facecolor=BG_SLIDE)
    gs = GridSpec(1, 6, figure=fig, width_ratios=[1, 1, 1, 1.05, 0.22, 2.25], wspace=0.14)

    teal = CELL_COLORS["Queratinocitos basales"]
    y_grid = np.linspace(0, 4.5, 220)
    kde = gaussian_kde(demo_vals, bw_method=0.28)
    dens = kde(y_grid)
    dens_norm = dens / dens.max()

    # ------------------------------------------------------------------
    # Paso 1: Puntos individuales
    # ------------------------------------------------------------------
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor(BG_PANEL)
    jit = rng.normal(0, 0.16, size=len(demo_vals))
    ax1.scatter(jit, demo_vals, s=14, color=teal, alpha=0.65, edgecolors="none")
    ax1.set_xlim(-0.65, 0.65)
    ax1.set_ylim(-0.15, 4.55)
    ax1.set_xticks([])
    ax1.set_ylabel("Nivel de expresión génica", fontsize=9.8, fontweight="medium")
    ax1.set_title("1. Puntos\n(células)", fontsize=10.0, fontweight="bold", pad=8)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")

    # ------------------------------------------------------------------
    # Paso 2: Histograma rotado
    # ------------------------------------------------------------------
    ax2 = fig.add_subplot(gs[0, 1], sharey=ax1)
    ax2.set_facecolor(BG_PANEL)
    ax2.hist(demo_vals, bins=16, orientation="horizontal", color=teal, alpha=0.58,
             edgecolor="#FFFFFF", linewidth=0.9)
    ax2.set_xticks([])
    ax2.tick_params(labelleft=False)
    ax2.set_title("2. Histograma\n(frecuencia)", fontsize=10.0, fontweight="bold", pad=8)
    ax2.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")

    # ------------------------------------------------------------------
    # Paso 3: Curva de densidad (suavizada)
    # ------------------------------------------------------------------
    ax3 = fig.add_subplot(gs[0, 2], sharey=ax1)
    ax3.set_facecolor(BG_PANEL)
    ax3.fill_betweenx(y_grid, 0, dens_norm, facecolor=teal, alpha=0.32, edgecolor=teal, lw=1.8)
    ax3.set_xlim(-0.08, 1.18)
    ax3.set_xticks([])
    ax3.tick_params(labelleft=False)
    ax3.set_title("3. Densidad\n(suavizada)", fontsize=10.0, fontweight="bold", pad=8)
    ax3.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")

    # ------------------------------------------------------------------
    # Paso 4: Violin plot (espejado + cuartiles)
    # ------------------------------------------------------------------
    ax4 = fig.add_subplot(gs[0, 3], sharey=ax1)
    ax4.set_facecolor(BG_PANEL)
    _draw_violin(ax4, demo_vals, x_center=0.0, width=0.82, color=teal, show_mean=False, show_median=True)
    ax4.set_xlim(-0.65, 0.65)
    ax4.set_xticks([])
    ax4.tick_params(labelleft=False)
    ax4.set_title("4. Violin plot\n(espejado)", fontsize=10.0, fontweight="bold", pad=8, color=PART_COLORS[3])
    ax4.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")

    # Anotación de ancho = densidad
    ax4.annotate(
        "", xy=(0.40, 2.65), xytext=(-0.40, 2.65),
        arrowprops=dict(arrowstyle="<->", color=INK_DARK, lw=1.2),
    )
    ax4.text(0.0, 3.05, "Más ancho =\nmás células", ha="center", va="bottom",
             fontsize=7.6, fontweight="bold", color=INK_DARK,
             bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=0.8))

    # Separador visual entre izquierda y derecha
    ax_sep = fig.add_subplot(gs[0, 4])
    ax_sep.axis("off")
    ax_sep.plot([0.5, 0.5], [0.05, 0.95], color="#CBD5E1", lw=1.2, ls="--")

    # ------------------------------------------------------------------
    # DERECHA: Misma media (μ = 2.0), distribuciones muy distintas
    # ------------------------------------------------------------------
    axR = fig.add_subplot(gs[0, 5])
    axR.set_facecolor(BG_PANEL)

    # Población A: Unimodal homogénea centrada exactamente en 2.0
    pop_a = rng.normal(2.0, 0.36, size=360)
    pop_a = pop_a - pop_a.mean() + 2.0
    pop_a = np.clip(pop_a, 0.1, 4.3)

    # Población B: Bimodal (50% apagadas cerca de 0.6, 50% muy activas cerca de 3.4 -> media exacta = 2.0!)
    pop_b = np.concatenate([
        rng.normal(0.55, 0.28, size=180),
        rng.normal(3.45, 0.32, size=180),
    ])
    pop_b = pop_b - pop_b.mean() + 2.0
    pop_b = np.clip(pop_b, 0.0, 4.4)

    _draw_violin(axR, pop_a, x_center=0.0, width=0.68, color="#3B82A6",
                 show_mean=True, show_median=False, show_dots=True, rng=rng)
    _draw_violin(axR, pop_b, x_center=1.0, width=0.68, color="#C84B31",
                 show_mean=True, show_median=False, show_dots=True, rng=rng)

    # Línea de referencia horizontal mostrando que ambas tienen la misma media
    axR.axhline(2.0, color="#C84B31", lw=1.2, ls=":", alpha=0.65, zorder=1)
    axR.text(0.50, 2.06, "Misma media (μ = 2.0)", ha="center", va="bottom",
             fontsize=8.3, fontweight="bold", color="#C84B31",
             bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=0.9))

    # Callouts biológicos para Población A y B
    axR.annotate(
        "Respuesta homogénea\n(todas cerca de 2.0)",
        xy=(0.0, 2.82), xytext=(-0.02, 4.18),
        ha="center", va="center", fontsize=7.9, fontweight="bold", color="#2B6CB0",
        bbox=dict(boxstyle="round,pad=0.23", facecolor="#EFF6FF", edgecolor="#BFDBFE", lw=0.9),
        arrowprops=dict(arrowstyle="-|>", color="#2B6CB0", lw=1.1),
    )
    axR.annotate(
        "Subpoblación\nencendida (ON)",
        xy=(1.28, 3.45), xytext=(1.52, 3.85),
        ha="center", va="center", fontsize=7.8, fontweight="bold", color="#C84B31",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFF5F3", edgecolor="#F3C2B8", lw=0.9),
        arrowprops=dict(arrowstyle="-|>", color="#C84B31", lw=1.1),
    )
    axR.annotate(
        "Subpoblación\napagada (OFF)",
        xy=(1.28, 0.55), xytext=(1.52, 0.85),
        ha="center", va="center", fontsize=7.8, fontweight="bold", color=INK_MID,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=0.9),
        arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.1),
    )

    axR.set_xlim(-0.62, 1.92)
    axR.set_ylim(-0.15, 4.55)
    axR.set_xticks([0, 1])
    axR.set_xticklabels(["Población A\n(Unimodal)", "Población B\n(Bimodal / heterogénea)"],
                        fontsize=9.1, fontweight="bold", color=INK_DARK)
    axR.set_ylabel("Expresión del gen", fontsize=9.4)
    axR.set_title("Misma media, distinta distribución",
                  fontsize=10.3, fontweight="bold", pad=10, color=INK_DARK)
    axR.yaxis.grid(True, linestyle="--", alpha=0.35, color="#CBD5E1")
    for sp in ("left", "bottom"):
        axR.spines[sp].set_color("#CBD5E1")

    fig.subplots_adjust(left=0.055, right=0.980, top=0.85, bottom=0.14)

    # Flechas sutiles exactamente centradas entre los 4 pasos de la izquierda
    for left_ax, right_ax in [(ax1, ax2), (ax2, ax3), (ax3, ax4)]:
        x_mid = 0.5 * (left_ax.get_position().x1 + right_ax.get_position().x0)
        fig.text(x_mid, 0.50, "→", ha="center", va="center", fontsize=13, fontweight="bold", color="#64748B")

    fig.text(0.28, 0.03, "Construcción paso a paso de un violin plot con los mismos datos",
             ha="center", va="bottom", fontsize=8.6, fontweight="bold", color=INK_MID)

    save_figure(fig, "fig09_violin_guide", tight=False)


if __name__ == "__main__":
    make_figure()
