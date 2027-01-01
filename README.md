# Curso de Análisis de scRNA-seq

Material del curso introductorio de análisis de secuenciación de ARN de célula única (**scRNA-seq**) con **Python** y **Scanpy** (10x Genomics 3′ y Flex).

## Clonar el repositorio

```bash
git clone https://github.com/SotoLF/curso_scrna_seq.git
```

## Contenido

| Carpeta | Descripción |
| :--- | :--- |
| `slides/` | Diapositivas de clase (`Dia01.pptx`, `Dia02.pptx`, `Dia03.pptx`, `Dia04.pptx`) |
| `modulo_01_tecnologia_10x/` | Fundamentos de la tecnología 10x Genomics (3′ y Flex) |
| `modulo_02_cellranger_anndata/` | Procesamiento de FASTQ, Cell Ranger y AnnData |
| `modulo_03_qc_preprocesamiento/` | Control de calidad y preprocesamiento |
| `modulo_04_clustering_anotacion/` | Reducción dimensional, clustering y anotación celular |
| `modulo_05_trayectorias_pseudotiempo/` | Análisis de trayectorias y pseudotiempo |
| `modulo_06_expresion_abundancia_diferencial/` | Expresión y abundancia diferencial |
| `modulo_07_modulos_hotspot_proyecto/` | Módulos génicos con Hotspot |
| `charla_leer_figuras_scrna/` | Material complementario: cómo leer figuras de scRNA-seq |
| `faq/` | Preguntas frecuentes (FAQ) por clase ([Clase 1](faq/clase_01.md), [Clase 2](faq/clase_02.md)) |

## Datos del Módulo 2 (`practica_10x` y `pbmc_1k_v3_fastqs`)

- `modulo_02_cellranger_anndata/practica_10x.zip` contiene un **subset** (las primeras 10 000 lecturas del carril `L001`) de los archivos FASTQ descargados de `pbmc_1k_v3_fastqs`, junto con las matrices y reportes de Cell Ranger. Descomprímelo y sigue `practica_10x/LEEME.md`.
- Para descargar los FASTQ completos (`pbmc_1k_v3_fastqs`, 5.2 GB) desde 10x Genomics, ejecuta:

```bash
bash modulo_02_cellranger_anndata/descargar_fastqs.sh
```

También puedes descargarlos directamente desde [10x Genomics (`pbmc_1k_v3_fastqs.tar`)](https://cf.10xgenomics.com/samples/cell-exp/3.0.0/pbmc_1k_v3/pbmc_1k_v3_fastqs.tar).
