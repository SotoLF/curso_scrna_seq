"""
Script maestro para regenerar todas las figuras de la charla de scRNA-seq (300 DPI).
Uso:
    python scripts/generate_all_figures.py
"""

import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "fig00_cover_umap.py",
    "fig01_multipanel_paper.py",
    "fig02_bulk_vs_singlecell.py",
    "fig03_tissue_to_matrix.py",
    "fig04_dim_reduction.py",
    "fig05_umap_dos_donts.py",
    "fig06_clustering_annotation.py",
    "fig07_feature_plots.py",
    "fig08_dotplot_guide.py",
    "fig09_violin_guide.py",
    "fig10_heatmap_guide.py",
    "fig11_abundance_vs_expression.py",
    "fig12_volcano_replicates.py",
    "fig14_narrative_arc.py",
]


def main():
    for name in SCRIPTS:
        path = SCRIPTS_DIR / name
        print(f"--- Ejecutando {name} ---")
        subprocess.run([sys.executable, str(path)], check=True)
    print("\n[LISTO] Todas las figuras fueron generadas en figures/.")


if __name__ == "__main__":
    main()
