# FAQ — Clase 2: FASTQ, índices, calidad, Cell Ranger y matrices

Preguntas frecuentes sobre `slides/Dia02.pptx`, `modulo_02_cellranger_anndata/practica_10x.zip` y los FASTQ completos (`pbmc_1k_v3_fastqs`).

---

## 1. ¿Cuál es la diferencia entre `practica_10x.zip` y `pbmc_1k_v3_fastqs.tar`?

- **`practica_10x/fastq/`** es un **subset exacto** de las **primeras 10 000 lecturas** del carril `L001` (`I1`, `R1` y `R2` son byte-a-byte idénticos a los primeros 10 000 registros de `pbmc_1k_v3_S1_L001_*`). Se recortó para inspeccionarlo en segundos sin bajar 5.2 GB.
- **Las matrices y reportes dentro de `practica_10x/`** (`web_summary.html`, `metrics_summary.csv`, `pbmc.h5`, `filtered_feature_bc_matrix/`) **no** provienen de esas 10 000 lecturas, sino del **experimento completo** de **66 601 887 pares de lecturas** (`L001` + `L002`, 5.2 GB) procesado por 10x Genomics con Cell Ranger 3.0.0.

---

## 2. En `pbmc_1k_v3_fastqs` hay 6 archivos (`L001` y `L002`, con `I1`, `R1` y `R2`). ¿Son varias muestras?

No. Todos corresponden a **1 sola muestra** (`pbmc_1k_v3`, indicada por `S1`):

- **`L001` y `L002`**: la misma biblioteca se secuenció en **2 carriles** (*lanes*) distintos de la *flowcell* (~33.3 millones de pares en cada carril) para sumar 66 601 887 pares en total.
- **`I1`, `R1` y `R2`**: son las tres partes de **cada mismo fragmento** secuenciado, sincronizadas registro por registro mediante el mismo encabezado `@A00228:...` (coordenadas de la *flowcell*). Por eso nunca se suman `R1 + R2` como si fueran lecturas independientes.

---

## 3. Al contar secuencias en `I1` aparecen 20 secuencias en `practica_10x` y más de cien en los FASTQ completos. ¿Por qué tantas si es una sola muestra?

Con los números reales de nuestros datos (`pbmc_1k_v3_fastqs`):

1. **4 oligos reales del set Single Index `SI-GA-D3`** (ver [FAQ Clase 1, pregunta 2](clase_01.md#2-por-qué-aparecen-4-índices-distintos-en-i1-si-solo-es-una-muestra)):

   | Oligo (`SI-GA-D3`) | Lecturas `L001` | Lecturas `L002` | Total |
   | :--- | ---: | ---: | ---: |
   | `CAGCCCAC` | 9 864 645 | 9 783 187 | 19 647 832 |
   | `ACATTACT` | 8 170 323 | 8 110 475 | 16 280 798 |
   | `TTTGGGTA` | 8 152 038 | 8 086 579 | 16 238 617 |
   | `GGCAATGG` | 6 477 013 | 6 421 230 | 12 898 243 |

   Estos 4 oligos exactos explican el **97.69%** (65 065 490 / 66 601 887) de todas las lecturas.

2. **Errores de secuenciación de 1 base tolerados al demultiplexar**:
   `bcl2fastq` / `cellranger mkfastq` permite por defecto **1 mismatch** (`--barcode-mismatches=1`, incluyendo bases `N`). El **2.31%** restante son variantes a distancia de Hamming = 1 de esos 4 oligos (p. ej. `CAGCCCAA`, `ACATTAAT`, `ACATTACA`, `NCATTACT`). Como cada oligo de 8 pb tiene `8 × 4 = 32` variantes posibles a 1 error, pueden aparecer hasta `4 × (1 + 32) = 132` secuencias distintas pertenecientes a la **misma muestra**.

3. **¿Por qué en `practica_10x` solo se ve `ACATTACT` y no los otros 3 oligos?**
   Porque `mkfastq`/`bcl2fastq` escribe las lecturas en bloques ordenados por oligo. Al tomar solo las primeras 10 000 lecturas de `L001`, todas caen dentro del bloque de `ACATTACT`: **9 823** exactas + **177** repartidas en **19 variantes**, todas a exactamente 1 mismatch de `ACATTACT`.

---

## 4. En FastQC de `I1` (y `R1`) salen alertas rojas de secuencias repetidas o contenido por base. ¿Significa que falló la secuenciación?

No. FastQC asume lecturas aleatorias de ADN/ARN (como `R2`), no la estructura fija de 10x:

- En **`I1`**, lo **esperado y deseable** es que casi todas las lecturas repitan los 4 oligos del índice de la muestra (`ACATTACT`, etc.), por lo que *Overrepresented sequences* y *Per base sequence content* marcarán alerta roja incluso en una corrida perfecta.
- En **`R1`**, los ciclos 1–16 corresponden a la lista fija de *cell barcodes* 10x y 17–28 al UMI, lo que también produce patrones no aleatorios.

Para evaluar calidad en `I1`/`R1` fíjate en los puntajes **Phred / Q30** por ciclo, no en las alertas de composición de bases.

---

## 5. ¿Se deben recortar (*trimming*) las bases de mala calidad al inicio de `R1`?

**Nunca.** En 10x 3′ v3/v4, `R1` tiene posiciones fijas:
- Bases **1 a 16**: *cell barcode*
- Bases **17 a 28**: *UMI*

Si recortas aunque sea 1 base al inicio de `R1`, desplazas todas las posiciones y Cell Ranger ya no podrá identificar ni la célula ni el UMI.

---

## 6. En `metrics_summary.csv`, ¿cómo puede haber 97.4% de *Valid Barcodes* si *Q30 Bases in Barcode* es 94.1%?

Miden cosas distintas:
- **Q30 Bases in Barcode (94.1%)** evalúa cada **base individual** (16 bases por lectura) para ver si su calidad es ≥ Q30 (probabilidad de error ≤ 0.1%). Una base con Q25 no suma a Q30, pero en el 99.7% de los casos sigue estando bien llamada.
- **Valid Barcodes (97.4%)** evalúa el **barcode completo** contra la lista blanca (*whitelist*) de 10x y además permite **corregir 1 error de secuenciación** (distancia de Hamming = 1) si coincide con un único barcode válido.

---

## 7. ¿Por qué el 92.4% se alinea con confianza al genoma, pero solo el 53.7% llega al transcriptoma?

En `pbmc_1k_v3` (`metrics_summary.csv`), el 92.4% mapeado con confianza al genoma se reparte en:
- **56.5%** regiones exónicas
- **31.1%** regiones intrónicas
- **4.8%** regiones intergénicas

Como este conjunto fue procesado con **Cell Ranger 3.0.0**, que **excluía intrones por defecto**, solo las lecturas exónicas compatibles con un único gen en la orientación correcta (**53.7%**) califican para el conteo de transcriptoma. *(Nota: desde Cell Ranger 7.0 los intrones sí se incluyen por defecto, por lo que ese porcentaje sube notablemente en corridas actuales).*

---

## 8. Si *Fraction Reads in Cells* es 94.9%, ¿recuperamos el 94.9% de las células cargadas?

No. *Fraction Reads in Cells* mide qué porcentaje de las **lecturas** válidas del transcriptoma cayeron en códigos clasificados como células (el otro 5.1% proviene de gotas vacías con ARN ambiental). Un valor alto (>80–90%) indica bajo ARN ambiental, pero no mide cuántas de las células cargadas en el chip fueron capturadas.

---

## 9. ¿Por qué `pbmc.h5` / `AnnData` tiene 33 538 columnas si el reporte dice `Total Genes Detected = 18,391`?

- **33 538** es el número total de genes anotados en la referencia (`features.tsv.gz`).
- **18 391** son los genes que tienen **al menos 1 UMI** en alguna de las 1 222 células de esta muestra de PBMC. Los otros 15 147 genes tienen conteo `0` en todas las células.

---

## 10. ¿Qué métricas se pueden recalcular desde `pbmc.h5` y cuáles NO?

| Métrica (`pbmc_1k_v3`) | Valor | ¿Reproducible desde `pbmc.h5`? | Por qué |
| :--- | :---: | :---: | :--- |
| Estimated Number of Cells | `1 222` | Sí | Número de filas (`a.n_obs`) |
| Median UMI Counts per Cell | `6 628` | Sí | Mediana de la suma por fila |
| Median Genes per Cell | `1 919` | Sí | Mediana de valores `> 0` por fila |
| Total Genes Detected | `18 391` | Sí | Columnas con suma `> 0` |
| Conteos de un gen (ej. `CD3D`) | `491` cél. / `1 965` UMI | Sí | Suma y conteo `> 0` en esa columna |
| Number of Reads | `66 601 887` | **No** | La matriz guarda UMIs deduplicados, no lecturas crudas |
| Sequencing Saturation | `70.8%` | **No** | Requiere saber cuántas lecturas repetidas apoyaron cada UMI (`1 - UMIs / lecturas_elegibles`), información que se pierde al quedarse solo con la matriz filtrada |
