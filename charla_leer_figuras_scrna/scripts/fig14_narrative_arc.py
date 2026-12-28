"""
Figura 14 (Objetivos / Hoja de ruta / Cierre): Arco narrativo visual de la charla.
Versión estilizada, limpia y en español del flujo completo:
  1. ¿Por qué célula única? (Heterogeneidad tisular)
  2. ¿Qué medimos? (Matriz de expresión génica)
  3. ¿Quién está ahí? (UMAP y anotación celular)
  4. ¿Qué están haciendo? (Expresión génica y estados celulares)
  5. ¿Qué cambia? -> bifurcación limpia en:
        • Composición celular (Abundancia diferencial)
        • Comportamiento celular (Expresión diferencial)
  6. ¿Qué podemos concluir? (Interpretación biológica + réplicas)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from style_and_data import (
    apply_editorial_style, save_figure,
    BG_SLIDE, BG_PANEL, INK_DARK, INK_MID, BORDER_LIGHT,
    PART_COLORS,
)

apply_editorial_style()


def _node(ax, x, y, w, h, tag, title, subtitle, color, bg="#FFFFFF"):
    box = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.04,rounding_size=0.22",
        facecolor=bg, edgecolor=color, lw=1.7, zorder=3
    )
    ax.add_patch(box)
    # Píldora superior de paso/parte
    pill = patches.FancyBboxPatch(
        (x + 0.16, y + h - 0.44), w - 0.32, 0.34,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        facecolor=color, edgecolor="none", zorder=4
    )
    ax.add_patch(pill)
    ax.text(x + w / 2, y + h - 0.27, tag, ha="center", va="center",
            fontsize=7.6, fontweight="bold", color="#FFFFFF", zorder=5)
    ax.text(x + w / 2, y + h * 0.47, title, ha="center", va="center",
            fontsize=9.3, fontweight="bold", color=INK_DARK, zorder=5, linespacing=1.18)
    ax.text(x + w / 2, y + h * 0.17, subtitle, ha="center", va="center",
            fontsize=7.8, color=INK_MID, zorder=5, linespacing=1.15)


def make_figure():
    fig, ax = plt.subplots(figsize=(12.2, 3.35), facecolor=BG_SLIDE)
    ax.set_xlim(0, 15.6)
    ax.set_ylim(0, 4.55)
    ax.axis("off")

    # 4 nodos lineales de izquierda a centro + bifurcación (nodo 5a/5b) + nodo 6 final
    h_std = 2.25
    y_mid = 0.95

    _node(ax, 0.15, y_mid, 2.05, h_std, "PARTE I · 1", "¿Por qué\ncélula única?", "Heterogeneidad\ntisular", PART_COLORS[1])
    _node(ax, 2.65, y_mid, 2.05, h_std, "PARTE I · 2", "¿Qué\nmedimos?", "Matriz de\nexpresión génica", PART_COLORS[1])
    _node(ax, 5.15, y_mid, 2.05, h_std, "PARTE II · 3", "¿Quién\nestá ahí?", "UMAP y\nanotación celular", PART_COLORS[2])
    _node(ax, 7.65, y_mid, 2.05, h_std, "PARTE III · 4", "¿Qué están\nhaciendo?", "Dot, violin y\nheatmap", PART_COLORS[3])

    # Bifurcación Parte IV (dos cajas apiladas limpias)
    h_sub = 1.62
    _node(ax, 10.25, 2.30, 2.35, h_sub, "PARTE IV · 5A", "Composición celular", "Abundancia diferencial", PART_COLORS[4], bg="#FFF9F7")
    _node(ax, 10.25, 0.28, 2.35, h_sub, "PARTE IV · 5B", "Comportamiento", "Expresión diferencial", PART_COLORS[4], bg="#FFF9F7")

    # Nodo final Parte V
    _node(ax, 13.20, y_mid, 2.25, h_std, "PARTE V · 6", "¿Qué podemos\nconcluir?", "Evidencia integrada\ny réplicas", PART_COLORS[5], bg="#FAF7FC")

    # Flechas conectoras limpias
    arr_kw = dict(arrowstyle="-|>", color="#64748B", lw=1.7, mutation_scale=12)
    for x0, x1 in [(2.24, 2.61), (4.74, 5.11), (7.24, 7.61)]:
        ax.annotate("", xy=(x1, y_mid + h_std / 2), xytext=(x0, y_mid + h_std / 2), arrowprops=arr_kw)

    # Bifurcación desde 4 hacia 5A y 5B
    ax.annotate("", xy=(10.21, 3.10), xytext=(9.74, y_mid + h_std / 2 + 0.15),
                arrowprops=dict(arrowstyle="-|>", color=PART_COLORS[4], lw=1.7, mutation_scale=12,
                                connectionstyle="arc3,rad=-0.16"))
    ax.annotate("", xy=(10.21, 1.10), xytext=(9.74, y_mid + h_std / 2 - 0.15),
                arrowprops=dict(arrowstyle="-|>", color=PART_COLORS[4], lw=1.7, mutation_scale=12,
                                connectionstyle="arc3,rad=0.16"))

    # Convergencia desde 5A y 5B hacia 6
    ax.annotate("", xy=(13.16, y_mid + h_std / 2 + 0.18), xytext=(12.64, 3.10),
                arrowprops=dict(arrowstyle="-|>", color=PART_COLORS[5], lw=1.7, mutation_scale=12,
                                connectionstyle="arc3,rad=-0.16"))
    ax.annotate("", xy=(13.16, y_mid + h_std / 2 - 0.18), xytext=(12.64, 1.10),
                arrowprops=dict(arrowstyle="-|>", color=PART_COLORS[5], lw=1.7, mutation_scale=12,
                                connectionstyle="arc3,rad=0.16"))

    # Etiqueta discreta sobre la bifurcación (con respiro amplio)
    ax.text(11.42, 4.44, "¿Qué cambia entre condiciones?", ha="center", va="top",
            fontsize=8.3, fontweight="bold", color=PART_COLORS[4])

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    save_figure(fig, "fig14_narrative_arc", tight=False)


if __name__ == "__main__":
    make_figure()
