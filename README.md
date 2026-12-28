# Curso de Análisis de scRNA-seq

Material del curso introductorio de análisis de secuenciación de ARN de célula única (**scRNA-seq**) con **Python** y **Scanpy** (10x Genomics 3′ y Flex).

## Cómo clonar el repositorio en VS Code

1. Instala [VS Code](https://code.visualstudio.com/) y [Git](https://git-scm.com/).
2. Abre VS Code, presiona `Ctrl + Shift + P` (Mac: `Cmd + Shift + P`) y elige **Git: Clone**.
3. Pega la URL del repositorio:

```text
https://github.com/SotoLF/curso_scrna_seq.git
```

4. Elige una carpeta local y haz clic en **Open** cuando termine la descarga.

> También puedes clonarlo desde la terminal con:
> ```bash
> git clone https://github.com/SotoLF/curso_scrna_seq.git
> ```
> Para descargar actualizaciones futuras, ejecuta `git pull` dentro de la carpeta del curso.

## Contenido

| Carpeta | Descripción |
| :--- | :--- |
| `slides/` | Diapositivas de clase (`Dia01.pptx`, `Dia02.pptx`) |
| `modulo_01_tecnologia_10x/` | Fundamentos de la tecnología 10x Genomics (3′ y Flex) |
| `modulo_02_cellranger_anndata/` | Procesamiento de FASTQ, Cell Ranger y AnnData (`practica_10x.zip`) |
| `modulo_03_qc_preprocesamiento/` | Control de calidad y preprocesamiento |
| `modulo_04_clustering_anotacion/` | Reducción dimensional, clustering y anotación celular |
| `modulo_05_trayectorias_pseudotiempo/` | Análisis de trayectorias y pseudotiempo |
| `modulo_06_expresion_abundancia_diferencial/` | Expresión y abundancia diferencial |
| `modulo_07_modulos_hotspot_proyecto/` | Módulos génicos con Hotspot |
| `charla_leer_figuras_scrna/` | Material complementario: cómo leer figuras de scRNA-seq |

## Cómo usar el material

- **Notebooks (`.ipynb`)**: Instala las extensiones **Python** y **Jupyter** en VS Code para ejecutarlos localmente, o súbelos a [Google Colab](https://colab.research.google.com).
- **Práctica del Módulo 2**: Descomprime `modulo_02_cellranger_anndata/practica_10x.zip` (incluye un recorte rápido de FASTQ) y sigue `practica_10x/LEEME.md`.
- **FASTQ completos del Módulo 2 (`pbmc_1k_v3`, 5.2 GB)**: Por su tamaño no están en el repositorio. Para descargarlos desde 10x Genomics, ejecuta:
  ```bash
  bash modulo_02_cellranger_anndata/descargar_fastqs.sh
  ```
  O descárgalos directamente desde [10x Genomics (`pbmc_1k_v3_fastqs.tar`)](https://cf.10xgenomics.com/samples/cell-exp/3.0.0/pbmc_1k_v3/pbmc_1k_v3_fastqs.tar).
