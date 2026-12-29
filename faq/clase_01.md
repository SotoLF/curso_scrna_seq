# FAQ — Clase 1: Fundamentos de 10x Genomics (3′ y Flex), índices y diseño experimental

Preguntas frecuentes sobre `slides/Dia01.pptx` y `modulo_01_tecnologia_10x/`.

---

## 1. ¿Qué diferencia hay entre *cell barcode*, *UMI* y *sample index* (`I1`/`I2`)?

Son tres códigos distintos que responden a tres preguntas diferentes sobre cada lectura:

| Código | Qué identifica | Dónde se lee (10x 3′) | Longitud típica |
| :--- | :--- | :--- | :---: |
| **Cell barcode** | De qué gota/célula vino el ARN | `R1` (bases 1–16) | 16 pb |
| **UMI** | Qué molécula original de ARN mensajero es | `R1` (bases 17–28) | 12 pb (v3/v4) |
| **Sample index** | A qué muestra/biblioteca pertenece la lectura | `I1` (y `I2` si es dual) | 8 pb (single) o 10+10 pb (dual) |

El **cDNA** que identifica al gen se lee en `R2` (~90 pb).

---

## 2. ¿Por qué aparecen 4 índices distintos en `I1` si solo es una muestra?

Es un diseño intencional de los kits **Single Index** de 10x Genomics (como `SI-GA`, usado en química 3′ v2 y v3 inicial) para resolver el **balance de bases (colores) en Illumina**.

En cada ciclo, el secuenciador Illumina necesita ver una mezcla equilibrada de **A, C, G y T** en toda la *flowcell* para calibrar la óptica. Si secuenciaras 1 sola muestra con 1 único índice de 8 pb, en cada ciclo el 100% de la señal sería de una sola base y la calidad caería drásticamente.

Para evitarlo, cada pozo de la placa `SI-GA` contiene una **mezcla de 4 oligos para la misma muestra**, diseñados para tener las 4 bases en cada posición (ejemplo real de nuestro dataset `pbmc_1k_v3`, pozo **`SI-GA-D3`**):

```text
Posición:   1 2 3 4 5 6 7 8
Oligo 1:    C A G C C C A C
Oligo 2:    A C A T T A C T
Oligo 3:    T T T G G G T A
Oligo 4:    G G C A A T G G
            ↑ ↑ ↑ ↑ ↑ ↑ ↑ ↑
            A, C, G, T en CADA ciclo (25% cada base)
```

Durante la PCR de la biblioteca, cada molécula de esa **única muestra** recibe al azar uno de los 4 oligos. Luego, al demultiplexar con `cellranger mkfastq` indicando `SI-GA-D3`, el software reconoce que los 4 oligos pertenecen a la misma muestra y los junta en un solo conjunto de FASTQ (`S1`).

---

## 3. ¿Y si secuencio 4 muestras juntas? ¿Cuándo espero 4 índices vs 1 índice por muestra?

Depende de si el kit de 10x es **Single Index** o **Dual Index**:

| Archivos de índice | Tipo de kit 10x | Longitud | Qué esperas por muestra (ya demultiplexada) |
| :--- | :--- | :---: | :--- |
| Solo `I1` | **Single Index** (`SI-GA`, v2 / v3 inicial) | 8 pb | **4 secuencias dominantes** (+ errores de 1 pb) |
| `I1` + `I2` | **Dual Index** (`SI-TT`, `SI-NT`, v3.1 / v4 / Flex) | 10 pb c/u | **1 secuencia dominante en `I1` y 1 en `I2`** (+ errores de 1 pb) |

- **Con Single Index (`SI-GA`) y 4 muestras**: cada muestra usa un pozo distinto (ej. `SI-GA-A1` a `SI-GA-A4`), así que corren **4 × 4 = 16 oligos únicos** en la *flowcell*. Al demultiplexar se crean 4 juegos de FASTQ (`S1`–`S4`), y dentro del `I1` de cada muestra seguirás viendo sus 4 oligos exclusivos.
- **Con Dual Index (`SI-TT` / `SI-NT`) y 4 muestras**: cada muestra usa un pozo con **1 solo par (`i7` + `i5`)**. Entre las 4 muestras juntas se obtiene el balance de bases, y tras demultiplexar verás 1 índice dominante por muestra en `I1` y 1 en `I2`.

> **Notas prácticas:**
> - Muchos servicios de secuenciación entregan solo `R1` y `R2` (sin `I1`/`I2`). Igual puedes saber si fue single o dual mirando el final del encabezado de `R1`: `1:N:0:ACATTACT` (single) vs `1:N:0:NNNNNNNNNN+MMMMMMMMMM` (dual).
> - El pool de 4 oligos por pozo es específico de los kits *Single Index* de 10x Genomics; en librerías Illumina estándar (como bulk RNA-seq) con solo `I1`, lo normal es 1 índice por muestra.

---

## 4. ¿Por qué necesitamos los UMIs si ya tenemos el *cell barcode*?

La amplificación por PCR no copia todas las moléculas por igual: una sola molécula de mRNA puede generar 1 copia o 50 copias.

- Sin UMI, contaríamos copias de PCR (sesgo de amplificación).
- Con UMI, todas las lecturas que comparten el mismo **(cell barcode, gen, UMI)** se colapsan en **1 sola molécula**.

Por ejemplo (diapositiva 33 de `Dia01.pptx`): si la célula A tiene 3 lecturas del gen `KRT14`, pero dos de ellas comparten el mismo UMI y la tercera tiene otro UMI, el conteo final en la matriz es **2** (no 3).

---

## 5. ¿Cuándo conviene elegir 10x 3′ y cuándo 10x Flex? ¿Qué significa un cero en Flex?

| Criterio | 10x 3′ (v3/v4) | 10x Flex |
| :--- | :--- | :--- |
| **Tipo de muestra** | Células viables o núcleos frescos/congelados | Células o núcleos fijados (incluye **FFPE**) |
| **Captura** | Cola poli(A) con oligo-dT (sin panel previo) | Hibridación y ligación de **pares de sondas** |
| **Multiplexado** | 1 muestra por canal (salvo hashing/genotipado) | Multiplexado nativo con *Probe Barcodes* (4–16 muestras) |
| **Cobertura** | Todo mRNA poliadenilado (permite isoformas/SNPs en 3′) | Solo genes incluidos en el panel de sondas (~18 000 genes) |

En Flex, un **cero** puede significar que el gen no se expresó, que no se capturó (*dropout*), **o que el gen simplemente no tiene sonda en el panel**.

---

## 6. En Flex, ¿qué diferencia hay entre *sample index* y *probe barcode*? ¿Qué dobletes separa Flex?

- **Probe barcode** (8 pb, `BC001`, `BC002`, ...): se hibrida sobre cada muestra **antes** de mezclarlas en el mismo canal de microfluídica (`flex.csv`). Sirve para separar muestras que compartieron una misma biblioteca.
- **Sample index** (`I1`/`I2`): se añade al final a toda la biblioteca combinada para separarla de otras bibliotecas en el secuenciador.

Respecto a **dobletes** en una misma gota (GEM):
- **Dos células de muestras distintas**: llevan *probe barcodes* diferentes, así que Flex puede separar sus perfiles.
- **Dos células de la misma muestra**: comparten tanto el *cell barcode* de la gota como el mismo *probe barcode*, por lo que sus señales quedan mezcladas y deben detectarse computacionalmente (Módulo 3).

---

## 7. ¿Por qué cargar más células por canal aumenta la tasa de dobletes?

Las células entran a las gotas (GEMs) de forma aleatoria (distribución de Poisson). Si aumentas la concentración celular para recuperar más células en un mismo canal, crece la probabilidad de que 2 células caigan en la misma gota (~0.8% de dobletes por cada 1 000 células recuperadas en v3; ~0.4% por cada 1 000 en GEM-X).

---

## 8. En diseño experimental, ¿qué importa más: más lecturas por célula o más réplicas biológicas?

Si quieres comparar condiciones (ej. sano vs inflamado), las **réplicas biológicas independientes** (distintos donantes o animales, balanceados entre lotes) son lo más crítico: tener 10 000 células de 1 solo donante sigue siendo *n* = 1 (pseudorreplicación).

Aumentar lecturas por célula ayuda hasta llegar a la meseta de saturación; más allá de cierto punto (típico 20 000–50 000 lecturas/célula en 3′), la mayoría de lecturas nuevas son duplicados PCR de moléculas ya vistas.
