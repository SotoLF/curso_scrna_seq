"""
Estilo editorial unificado y dataset sintético coherente de scRNA-seq
(Piel sana vs. Piel inflamada, 5 ratones por condición) para toda la charla:
"Cómo leer una figura de scRNA-seq: de los puntos a las conclusiones biológicas".

Todas las figuras comparten exactamente:
- Los mismos 6 tipos celulares y su paleta amigable para daltonismo.
- Las mismas coordenadas UMAP orgánicas.
- La misma pregunta biológica: piel sana vs. piel inflamada.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# ---------------------------------------------------------------------------
# Rutas del proyecto
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
FIG_DIR = BASE_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Paleta editorial limpia y humanizada (sin 3D, sin neones)
# ---------------------------------------------------------------------------
BG_SLIDE = "#FAF9F6"       # Marfil cálido suave para el lienzo
BG_PANEL = "#FFFFFF"       # Blanco limpio para paneles de gráficos
INK_DARK = "#1E293B"       # Pizarra oscuro (reemplaza negro puro)
INK_MID = "#475569"        # Gris medio para subtítulos y ejes
INK_MUTED = "#94A3B8"      # Gris suave para cuadrículas y bordes
BORDER_LIGHT = "#E2E8F0"   # Borde sutil para tarjetas y tablas

# Colores por sección (eco elegante de las 5 partes)
PART_COLORS = {
    1: "#2B6CB0",  # Parte I  - Azul acero
    2: "#2F855A",  # Parte II - Verde bosque/teal
    3: "#C07A1C",  # Parte III - Ámbar cálido
    4: "#C84B31",  # Parte IV - Coral terracota
    5: "#6B4696",  # Parte V  - Índigo ciruela
}

# Tipos celulares y paleta fija en toda la charla
CELL_TYPES = [
    "Queratinocitos basales",
    "Queratinocitos dif.",
    "Fibroblastos",
    "Macrófagos",
    "Células T",
    "Neutrófilos",
]

CELL_TYPES_FULL = {
    "Queratinocitos basales": "Queratinocitos basales",
    "Queratinocitos dif.": "Queratinocitos diferenciados",
    "Fibroblastos": "Fibroblastos",
    "Macrófagos": "Macrófagos",
    "Células T": "Células T",
    "Neutrófilos": "Neutrófilos",
}

CELL_COLORS = {
    "Queratinocitos basales": "#2A7B88",   # Teal océano
    "Queratinocitos dif.":    "#6BAED6",   # Azul cielo suave
    "Fibroblastos":           "#D9A05B",   # Ocre arena cálido
    "Macrófagos":             "#59A14F",   # Verde salvia
    "Células T":              "#7E61A8",   # Ciruela suave
    "Neutrófilos":            "#E15759",   # Coral bermellón
}

COND_COLORS = {
    "Piel sana":      "#3B82A6",
    "Piel inflamada": "#D95F43",
}

# Mapas de color continuos limpios
CMAP_EXPR = LinearSegmentedColormap.from_list(
    "expr_editorial",
    ["#E6EBF0", "#F3D39C", "#E28743", "#C84B31", "#7A1C3E"],
    N=256,
)

CMAP_ZSCORE = LinearSegmentedColormap.from_list(
    "zscore_editorial",
    ["#2166AC", "#67A9CF", "#F7F9FB", "#EF8A62", "#B2182B"],
    N=256,
)

CMAP_MATRIX = LinearSegmentedColormap.from_list(
    "matrix_teal",
    ["#F1F5F9", "#CBE5E8", "#75B9BE", "#2A7B88", "#164A54"],
    N=256,
)


def apply_editorial_style():
    """Configura matplotlib con una estética limpia, legible y consistente."""
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Ubuntu", "Arial", "Helvetica"],
        "axes.edgecolor": "#CBD5E1",
        "axes.linewidth": 0.9,
        "axes.facecolor": BG_PANEL,
        "figure.facecolor": BG_SLIDE,
        "savefig.facecolor": BG_SLIDE,
        "savefig.dpi": 300,
        "text.color": INK_DARK,
        "axes.labelcolor": INK_DARK,
        "axes.titlecolor": INK_DARK,
        "xtick.color": INK_MID,
        "ytick.color": INK_MID,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "axes.labelsize": 10.5,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
        "legend.fontsize": 9.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def clean_umap_axes(ax, show_mini_arrows=True, xlabel="UMAP 1", ylabel="UMAP 2"):
    """Estiliza ejes UMAP de manera minimalista (sin ticks numéricos ruidosos)."""
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)
    if show_mini_arrows:
        ax.annotate(
            "", xy=(0.24, 0.065), xytext=(0.065, 0.065),
            xycoords="axes fraction",
            arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.05, mutation_scale=8),
        )
        ax.annotate(
            "", xy=(0.065, 0.25), xytext=(0.065, 0.065),
            xycoords="axes fraction",
            arrowprops=dict(arrowstyle="-|>", color=INK_MID, lw=1.05, mutation_scale=8),
        )
        ax.text(0.155, 0.015, xlabel, transform=ax.transAxes,
                fontsize=7.2, color=INK_MID, ha="center", va="bottom", fontweight="medium")
        ax.text(0.018, 0.16, ylabel, transform=ax.transAxes,
                fontsize=7.2, color=INK_MID, ha="left", va="center", rotation=90, fontweight="medium")


def save_figure(fig, name, tight=True):
    """Guarda la figura en PNG (300 DPI) con márgenes limpios."""
    out_png = FIG_DIR / f"{name}.png"
    if tight:
        fig.savefig(out_png, dpi=300, bbox_inches="tight", pad_inches=0.14, facecolor=fig.get_facecolor())
    else:
        fig.savefig(out_png, dpi=300, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"[OK] Figura guardada: {out_png}")
    return out_png


# ---------------------------------------------------------------------------
# Generación del dataset sintético coherente (Piel sana vs. Piel inflamada)
# ---------------------------------------------------------------------------
def _sample_curved_manifold(rng, n, center, angle_range, r_mean, r_std, scale_xy=(1.0, 1.0), rot=0.0):
    """Genera una nube orgánica ligeramente curvada (aspecto realista de UMAP)."""
    theta = rng.uniform(angle_range[0], angle_range[1], size=n)
    # Distribución ligeramente más densa en el centro del arco
    theta = 0.65 * theta + 0.35 * np.mean(angle_range) + rng.normal(0, 0.15, size=n)
    r = rng.normal(r_mean, r_std, size=n)
    x = r * np.cos(theta) * scale_xy[0]
    y = r * np.sin(theta) * scale_xy[1]
    c, s = np.cos(rot), np.sin(rot)
    xr = c * x - s * y + center[0]
    yr = s * x + c * y + center[1]
    return xr, yr


def _sample_blob(rng, n, center, cov):
    pts = rng.multivariate_normal(center, cov, size=n)
    return pts[:, 0], pts[:, 1]


def generate_skin_dataset(seed=42):
    """
    Genera un dataset sintético realista de scRNA-seq de piel murina:
    - 2 condiciones: Piel sana (1200 células) y Piel inflamada (1200 células)
    - 5 ratones independientes (réplicas biológicas) por condición
    - 6 tipos celulares con proporciones realistas (Neutrófilos: 5% -> 20%)
    - Expresión log-normalizada con ceros (dropout) y variación entre ratones
    """
    rng = np.random.default_rng(seed)

    # Proporciones exactas por condición (suman 1.0)
    props = {
        "Piel sana": {
            "Queratinocitos basales": 0.36,
            "Queratinocitos dif.":    0.26,
            "Fibroblastos":           0.18,
            "Macrófagos":             0.08,
            "Células T":              0.07,
            "Neutrófilos":            0.05,
        },
        "Piel inflamada": {
            "Queratinocitos basales": 0.30,
            "Queratinocitos dif.":    0.18,
            "Fibroblastos":           0.12,
            "Macrófagos":             0.11,
            "Células T":              0.09,
            "Neutrófilos":            0.20,
        },
    }

    n_per_cond = 1200
    rows = []

    for cond in ["Piel sana", "Piel inflamada"]:
        mice = [f"{'Sana' if cond == 'Piel sana' else 'Infl'}_{i+1}" for i in range(5)]
        for ct in CELL_TYPES:
            n_ct = int(round(n_per_cond * props[cond][ct]))
            mouse_ids = rng.choice(mice, size=n_ct, replace=True)

            # Coordenadas UMAP orgánicas consistentes entre condiciones
            if ct == "Queratinocitos basales":
                # En inflamada, un subgrupo se desplaza levemente hacia estado activado
                u1, u2 = _sample_curved_manifold(
                    rng, n_ct, center=(-3.2, 0.2), angle_range=(-1.1, 1.3),
                    r_mean=1.45, r_std=0.34, scale_xy=(0.95, 1.25), rot=0.15
                )
                if cond == "Piel inflamada":
                    u1 = u1 + rng.normal(0.35, 0.18, size=n_ct)
                    u2 = u2 + rng.normal(0.28, 0.18, size=n_ct)
                cluster_id = 0

            elif ct == "Queratinocitos dif.":
                u1, u2 = _sample_curved_manifold(
                    rng, n_ct, center=(-0.6, 2.3), angle_range=(-0.6, 1.4),
                    r_mean=1.25, r_std=0.30, scale_xy=(1.15, 0.85), rot=-0.25
                )
                cluster_id = 1

            elif ct == "Fibroblastos":
                u1, u2 = _sample_blob(
                    rng, n_ct, center=(-1.0, -3.2),
                    cov=[[0.68, 0.22], [0.22, 0.42]]
                )
                cluster_id = 2

            elif ct == "Macrófagos":
                u1, u2 = _sample_blob(
                    rng, n_ct, center=(2.9, -1.6),
                    cov=[[0.42, -0.10], [-0.10, 0.45]]
                )
                if cond == "Piel inflamada":
                    u1 = u1 + rng.normal(0.22, 0.12, size=n_ct)
                cluster_id = 3

            elif ct == "Células T":
                u1, u2 = _sample_blob(
                    rng, n_ct, center=(3.3, 2.4),
                    cov=[[0.36, 0.08], [0.08, 0.34]]
                )
                cluster_id = 4

            elif ct == "Neutrófilos":
                u1, u2 = _sample_blob(
                    rng, n_ct, center=(4.5, 0.2),
                    cov=[[0.44, 0.06], [0.06, 0.48]]
                )
                cluster_id = 5

            for i in range(n_ct):
                rows.append({
                    "condition": cond,
                    "mouse": mouse_ids[i],
                    "cell_type": ct,
                    "cluster": cluster_id,
                    "umap1": u1[i],
                    "umap2": u2[i],
                })

    meta = pd.DataFrame(rows)
    n_cells = len(meta)

    # Identificar subregión proliferativa (polo superior-izquierdo de queratinocitos basales + unas pocas T)
    is_basal = (meta["cell_type"] == "Queratinocitos basales").values
    is_diff = (meta["cell_type"] == "Queratinocitos dif.").values
    is_fibro = (meta["cell_type"] == "Fibroblastos").values
    is_mac = (meta["cell_type"] == "Macrófagos").values
    is_tcell = (meta["cell_type"] == "Células T").values
    is_neut = (meta["cell_type"] == "Neutrófilos").values
    is_immune = is_mac | is_tcell | is_neut
    is_infl = (meta["condition"] == "Piel inflamada").values

    # Proliferación concentrada en un sublóbulo específico de basales y una pequeña fracción de células T
    prolif_basal = is_basal & (meta["umap2"].values > 1.05) & (meta["umap1"].values < -1.8)
    prolif_t = is_tcell & (meta["umap2"].values > 2.95)
    is_prolif = prolif_basal | prolif_t

    # Efecto de ratón (variación biológica realista entre los 5 ratones)
    mouse_effects = {
        "Sana_1": -0.18, "Sana_2": -0.05, "Sana_3": 0.08, "Sana_4": 0.14, "Sana_5": -0.02,
        "Infl_1": -0.22, "Infl_2": 0.15, "Infl_3": 0.26, "Infl_4": -0.08, "Infl_5": 0.12,
    }
    m_eff = meta["mouse"].map(mouse_effects).values

    def sim_gene(mask_levels, dropout_base=0.85, infl_boost=None, mouse_scale=0.18):
        """
        mask_levels: lista de tuplas (mask, mean_expr, std_expr, detect_prob)
        """
        val = np.zeros(n_cells, dtype=float)
        # Ruido de fondo muy bajo en una pequeña fracción de células
        bg_mask = rng.random(n_cells) < (1.0 - dropout_base)
        val[bg_mask] = rng.gamma(shape=1.4, scale=0.18, size=bg_mask.sum())

        for mask, mu, sd, p_det in mask_levels:
            idx = np.where(mask)[0]
            if len(idx) == 0:
                continue
            det = rng.random(len(idx)) < p_det
            active = idx[det]
            if len(active) > 0:
                drawn = rng.normal(mu, sd, size=len(active)) + mouse_scale * m_eff[active]
                val[active] = np.maximum(val[active], np.clip(drawn, 0.1, None))

        if infl_boost is not None:
            for mask, mu_add, sd_add, p_det in infl_boost:
                idx = np.where(mask & is_infl)[0]
                if len(idx) == 0:
                    continue
                det = rng.random(len(idx)) < p_det
                active = idx[det]
                if len(active) > 0:
                    add = rng.normal(mu_add, sd_add, size=len(active)) + mouse_scale * 1.4 * m_eff[active]
                    val[active] = np.clip(val[active] + np.clip(add, 0.0, None), 0.0, None)

        return np.round(val, 3)

    genes = {}

    # Marcadores de identidad epitelial
    genes["Krt5"] = sim_gene([(is_basal, 3.3, 0.55, 0.94), (is_diff, 0.9, 0.4, 0.25)])
    genes["Krt14"] = sim_gene([(is_basal, 3.5, 0.50, 0.95), (is_diff, 0.7, 0.35, 0.18)])
    genes["Krt1"] = sim_gene([(is_diff, 3.4, 0.55, 0.93), (is_basal, 0.6, 0.3, 0.12)])
    genes["Krt10"] = sim_gene([(is_diff, 3.8, 0.55, 0.96), (is_basal, 0.7, 0.3, 0.14)])

    # Fibroblastos
    genes["Col1a1"] = sim_gene([(is_fibro, 3.7, 0.55, 0.95)])
    genes["Dcn"] = sim_gene([(is_fibro, 3.2, 0.50, 0.90)])

    # Células inmunes (compartido y específicos)
    genes["Ptprc"] = sim_gene([(is_immune, 2.7, 0.55, 0.88)])  # CD45 compartido
    genes["Cd3d"] = sim_gene([(is_tcell, 3.2, 0.50, 0.92)])
    genes["Cd3e"] = sim_gene([(is_tcell, 2.9, 0.50, 0.87)])
    genes["Csf1r"] = sim_gene([(is_mac, 3.1, 0.50, 0.91), (is_neut, 0.7, 0.3, 0.15)])
    genes["Adgre1"] = sim_gene([(is_mac, 2.8, 0.50, 0.85)])
    genes["Ly6g"] = sim_gene([(is_neut, 3.4, 0.55, 0.92)])
    genes["Csf3r"] = sim_gene([(is_neut, 3.1, 0.50, 0.88), (is_mac, 0.8, 0.3, 0.20)])

    # Programa inflamatorio (fuerte inducción en piel inflamada)
    genes["S100a8"] = sim_gene(
        [(is_neut, 3.3, 0.55, 0.92), (is_basal, 0.55, 0.30, 0.18)],
        infl_boost=[
            (is_basal, 2.45, 0.55, 0.88),
            (is_diff, 1.55, 0.50, 0.68),
            (is_neut, 0.85, 0.35, 0.85),
            (is_mac, 1.10, 0.45, 0.58),
        ],
    )
    genes["Krt6a"] = sim_gene(
        [(is_basal, 0.45, 0.25, 0.12)],
        infl_boost=[(is_basal, 2.65, 0.55, 0.86), (is_diff, 1.80, 0.50, 0.72)],
    )
    genes["Cxcl2"] = sim_gene(
        [(is_neut, 1.4, 0.45, 0.50), (is_mac, 0.7, 0.35, 0.22)],
        infl_boost=[(is_neut, 1.85, 0.50, 0.85), (is_mac, 1.95, 0.50, 0.80), (is_basal, 1.35, 0.45, 0.62)],
    )
    genes["Il1b"] = sim_gene(
        [(is_mac, 0.9, 0.40, 0.30), (is_neut, 1.1, 0.40, 0.40)],
        infl_boost=[(is_mac, 2.20, 0.55, 0.86), (is_neut, 1.90, 0.50, 0.84)],
    )
    genes["Sprr2a"] = sim_gene(
        [(is_diff, 0.5, 0.25, 0.14)],
        infl_boost=[(is_diff, 2.30, 0.50, 0.82), (is_basal, 1.55, 0.45, 0.65)],
    )

    # Programa de proliferación (heterogéneo dentro de basales + algunas células T)
    genes["Mki67"] = sim_gene(
        [(is_prolif, 3.25, 0.50, 0.92)],
        dropout_base=0.96,
        infl_boost=[(is_prolif, 0.45, 0.25, 0.85)],
    )
    genes["Top2a"] = sim_gene(
        [(is_prolif, 3.00, 0.50, 0.88)],
        dropout_base=0.96,
        infl_boost=[(is_prolif, 0.40, 0.25, 0.82)],
    )
    genes["Pcna"] = sim_gene(
        [(is_prolif, 2.60, 0.45, 0.86), (is_basal & ~is_prolif, 0.75, 0.30, 0.28)],
        dropout_base=0.92,
    )

    # Gen de expresión baja pero frecuente (útil para contrastar en dot plot)
    genes["Actb"] = sim_gene(
        [(np.ones(n_cells, dtype=bool), 1.35, 0.30, 0.94)],
        dropout_base=0.98,
    )

    expr = pd.DataFrame(genes)
    return meta, expr


if __name__ == "__main__":
    apply_editorial_style()
    m, e = generate_skin_dataset()
    print(f"Dataset generado: {len(m)} células x {e.shape[1]} genes")
    print(pd.crosstab(m["cell_type"], m["condition"], normalize="columns").round(3))
