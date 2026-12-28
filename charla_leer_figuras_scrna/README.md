# Cómo leer una figura de scRNA-seq: de los puntos a las conclusiones biológicas

Material completo en **español** para una charla visual de **30 minutos** (21 diapositivas: 13 diapositivas centrales + portada, objetivos/hoja de ruta, 5 separadores de sección y cierre, todas con notas del presentador y control de tiempos).

Toda la presentación utiliza exactamente el **mismo dataset sintético coherente** (**Piel sana vs. Piel inflamada**, *n* = 5 ratones independientes por condición, 6 poblaciones celulares), el **mismo UMAP** y la **misma paleta de colores amigable para daltonismo**, de modo que cada diapositiva añade una nueva capa interpretativa sobre un mapa ya familiar para la audiencia.

## Estructura de carpetas

```text
charla_leer_figuras_scrna/
├── README.md
├── presentacion/
│   └── Como_leer_figuras_scRNAseq_30min.pptx   # PowerPoint 16:9 listo para presentar
├── figures/                                     # 15 figuras en PNG (300 DPI)
│   ├── fig00_cover_umap.png                     # Portada: UMAP estilizado limpio
│   ├── fig01_multipanel_paper.png               # Slide 1: figura multipanel completa (A–G)
│   ├── fig02_bulk_vs_singlecell.png             # Slide 2: bulk RNA-seq vs. 3 escenarios celulares
│   ├── fig03_tissue_to_matrix.png               # Slide 3: tejido → células → ARN/UMI → matriz 8×6
│   ├── fig04_dim_reduction.png                  # Slide 4: 1D → 2D → 3D → PCA/grafo → UMAP
│   ├── fig05_umap_dos_donts.png                 # Slide 5: anatomía crítica del UMAP (Sí vs. No)
│   ├── fig06_clustering_annotation.png          # Slide 6: gris → clusters → tipos + 6 marcadores
│   ├── fig07_feature_plots.png                  # Slide 7: 4 feature plots (identidad y estados)
│   ├── fig08_dotplot_guide.png                  # Slide 8: 4 casos conceptuales + dot plot real
│   ├── fig09_violin_guide.png                   # Slide 9: construcción paso a paso + bimodalidad
│   ├── fig10_heatmap_guide.png                  # Slide 10: matriz → crudo → Z-score → módulos
│   ├── fig11_abundance_vs_expression.png        # Slide 11: abundancia vs. expresión diferencial
│   ├── fig12_volcano_replicates.png             # Slide 12: 1 vs. 5 ratones, pseudobulk y volcano
│   ├── fig13_multipanel_walkthrough.png         # Slide 13: misma figura A–G con insignias por parte
│   └── fig14_narrative_arc.png                  # Arco narrativo visual (hoja de ruta y cierre)
└── scripts/
    ├── style_and_data.py                        # Paleta editorial + dataset sintético compartido
    ├── generate_all_figures.py                  # Regenera las 15 figuras en un solo comando
    ├── fig00_cover_umap.py ... fig14_narrative_arc.py
    └── build_pptx.py                            # Construye el archivo .pptx con notas del orador
```

## Estructura y tiempos de la charla (30 minutos)

| Bloque | Diapositivas | Tiempo | Foco principal |
| :--- | :---: | :---: | :--- |
| **Inicio** | 01–02 | 1 min | Portada, 5 preguntas objetivo y arco narrativo |
| **Parte I · Del tejido a las células** | 03–06 | 6 min | Figura multipanel inicial, bulk vs. single-cell, matriz 8×6 |
| **Parte II · Paisaje celular** | 07–11 | 8 min | 1D→UMAP, cómo (no) leer UMAP, clustering vs. anotación, feature plots |
| **Parte III · Patrones de expresión** | 12–15 | 6 min | Dot plot, violin plot (bimodalidad) y heatmap (Z-score y módulos) |
| **Parte IV · Cambios entre condiciones** | 16–18 | 6 min | Abundancia vs. expresión diferencial, volcano plot y réplicas/pseudobulk |
| **Parte V · Integración y cierre** | 19–21 | 4 min | Recorrido panel por panel (A–G), discusión y brújula final |

## Cómo regenerar las figuras y el PowerPoint

Requiere Python con `numpy`, `pandas`, `scipy`, `matplotlib`, `Pillow` y `python-pptx` (disponibles en el entorno conda `spatial_env`):

```bash
# 1. Regenerar todas las figuras (300 DPI)
python scripts/generate_all_figures.py

# 2. Reconstruir la presentación PowerPoint
python scripts/build_pptx.py
```

Para personalizar colores, tipos celulares, proporciones o genes en todas las figuras a la vez, edita únicamente `scripts/style_and_data.py` y vuelve a ejecutar los dos comandos anteriores.
