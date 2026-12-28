"""
Construye la presentación completa en PowerPoint (16:9, 21 slides, charla de 30 minutos)
en español con estética limpia, humanizada y editorial (80-90% visual, sin 3D ni recargos),
e incluye notas del presentador detalladas con tiempos en cada diapositiva.

Salida:
    presentacion/Como_leer_figuras_scRNAseq_30min.pptx
"""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = Path(__file__).resolve().parent.parent
FIG_DIR = BASE_DIR / "figures"
OUT_DIR = BASE_DIR / "presentacion"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PPTX = OUT_DIR / "Como_leer_figuras_scRNAseq_30min.pptx"

# ---------------------------------------------------------------------------
# Paleta editorial coherente con las figuras
# ---------------------------------------------------------------------------
C_BG = RGBColor(0xFA, 0xF9, 0xF6)        # #FAF9F6 marfil cálido
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_INK = RGBColor(0x1E, 0x29, 0x3B)       # #1E293B pizarra oscuro
C_MID = RGBColor(0x47, 0x55, 0x69)       # #475569 gris medio
C_MUTED = RGBColor(0x94, 0xA3, 0xB8)     # #94A3B8 gris suave
C_BORDER = RGBColor(0xE2, 0xE8, 0xF0)    # #E2E8F0 borde sutil
C_SOFT_BG = RGBColor(0xF1, 0xF5, 0xF9)   # #F1F5F9 fondo tarjeta suave

PART_RGB = {
    0: RGBColor(0x2A, 0x7B, 0x88),  # General / Portada (teal océano)
    1: RGBColor(0x2B, 0x6C, 0xB0),  # Parte I  - Azul acero
    2: RGBColor(0x2F, 0x85, 0x5A),  # Parte II - Verde bosque
    3: RGBColor(0xC0, 0x7A, 0x1C),  # Parte III - Ámbar cálido
    4: RGBColor(0xC8, 0x4B, 0x31),  # Parte IV - Coral terracota
    5: RGBColor(0x6B, 0x46, 0x96),  # Parte V  - Índigo ciruela
}

PART_TINT = {
    0: RGBColor(0xEE, 0xF6, 0xF7),
    1: RGBColor(0xEF, 0xF6, 0xFF),
    2: RGBColor(0xEF, 0xFA, 0xF3),
    3: RGBColor(0xFE, 0xF8, 0xEC),
    4: RGBColor(0xFF, 0xF5, 0xF3),
    5: RGBColor(0xF7, 0xF2, 0xFB),
}

FONT_MAIN = "Calibri"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


# ---------------------------------------------------------------------------
# Utilidades de diseño limpio (sin sombras ni efectos 3D)
# ---------------------------------------------------------------------------
def _no_shadow(shape):
    shape.shadow.inherit = False


def set_slide_bg(slide, color=C_BG):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text.strip()


def add_rounded_rect(slide, left, top, width, height, fill_rgb, border_rgb=None, border_pt=1.0, radius=0.08):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shp.adjustments[0] = radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
    if border_rgb is not None:
        shp.line.color.rgb = border_rgb
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    _no_shadow(shp)
    return shp


def add_rect(slide, left, top, width, height, fill_rgb, border_rgb=None, border_pt=0.75):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
    if border_rgb is not None:
        shp.line.color.rgb = border_rgb
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    _no_shadow(shp)
    return shp


def add_textbox(slide, left, top, width, height, text, font_size=14, bold=False, italic=False,
                color=C_INK, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.18):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = FONT_MAIN
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_picture_fit(slide, img_path, box_left, box_top, box_w, box_h):
    """Inserta una imagen preservando EXACTAMENTE su relación de aspecto, centrada en el área."""
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    img_ratio = w_px / h_px
    box_ratio = box_w / box_h

    if img_ratio > box_ratio:
        final_w = box_w
        final_h = box_w / img_ratio
    else:
        final_h = box_h
        final_w = box_h * img_ratio

    x = box_left + (box_w - final_w) / 2
    y = box_top + (box_h - final_h) / 2
    return slide.shapes.add_picture(str(img_path), x, y, width=final_w, height=final_h)


def add_header(slide, part_num, part_tag, title, subtitle, slide_idx, total_slides):
    accent = PART_RGB[part_num]
    tint = PART_TINT[part_num]

    # Píldora superior de sección
    pill = add_rounded_rect(slide, Inches(0.55), Inches(0.24), Inches(3.75), Inches(0.30),
                            fill_rgb=tint, border_rgb=accent, border_pt=0.9, radius=0.45)
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = part_tag.upper()
    r.font.name = FONT_MAIN
    r.font.size = Pt(9.5)
    r.font.bold = True
    r.font.color.rgb = accent

    # Número de diapositiva discreto arriba a la derecha
    add_textbox(
        slide, Inches(11.6), Inches(0.24), Inches(1.2), Inches(0.30),
        f"{slide_idx:02d} / {total_slides:02d}",
        font_size=10, bold=False, color=C_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE
    )

    # Título principal
    add_textbox(
        slide, Inches(0.55), Inches(0.56), Inches(12.2), Inches(0.46),
        title, font_size=23.5, bold=True, color=C_INK
    )

    # Subtítulo breve de 1 línea
    if subtitle:
        add_textbox(
            slide, Inches(0.55), Inches(1.00), Inches(12.2), Inches(0.30),
            subtitle, font_size=12.5, italic=False, color=C_MID
        )


def add_take_home(slide, part_num, message):
    accent = PART_RGB[part_num]
    tint = PART_TINT[part_num]

    # Tarjeta limpia inferior con barra vertical izquierda
    add_rounded_rect(slide, Inches(0.55), Inches(6.72), Inches(12.23), Inches(0.54),
                     fill_rgb=tint, border_rgb=C_BORDER, border_pt=0.8, radius=0.18)
    add_rect(slide, Inches(0.55), Inches(6.72), Inches(0.10), Inches(0.54), fill_rgb=accent)

    tb = slide.shapes.add_textbox(Inches(0.76), Inches(6.75), Inches(11.90), Inches(0.48))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]

    r1 = p.add_run()
    r1.text = "Idea clave:  "
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(12.5)
    r1.font.bold = True
    r1.font.color.rgb = accent

    r2 = p.add_run()
    r2.text = message
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(12.5)
    r2.font.bold = False
    r2.font.color.rgb = C_INK


def add_section_divider(prs, part_num, numeral, title, subtitle, duration_txt, slide_idx, total_slides, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C_BG)
    accent = PART_RGB[part_num]
    tint = PART_TINT[part_num]

    # Franja vertical limpia a la izquierda
    add_rect(slide, Inches(0.0), Inches(0.0), Inches(0.24), SLIDE_H, fill_rgb=accent)

    # Numeral grande muy sutil
    add_textbox(slide, Inches(1.15), Inches(1.45), Inches(3.0), Inches(1.45),
                numeral, font_size=76, bold=True, color=tint)
    # Borde o línea delgada debajo del numeral
    add_rect(slide, Inches(1.18), Inches(2.85), Inches(1.10), Inches(0.07), fill_rgb=accent)

    # Título de la parte
    add_textbox(slide, Inches(1.15), Inches(3.12), Inches(10.8), Inches(0.85),
                title, font_size=36, bold=True, color=C_INK)
    add_textbox(slide, Inches(1.15), Inches(4.02), Inches(10.5), Inches(0.65),
                subtitle, font_size=19, color=C_MID)

    # Píldora de duración
    pill = add_rounded_rect(slide, Inches(1.15), Inches(4.95), Inches(3.15), Inches(0.44),
                            fill_rgb=tint, border_rgb=accent, border_pt=1.0, radius=0.45)
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = duration_txt
    r.font.name = FONT_MAIN
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = accent

    add_textbox(slide, Inches(11.6), Inches(6.95), Inches(1.2), Inches(0.30),
                f"{slide_idx:02d} / {total_slides:02d}",
                font_size=10, color=C_MUTED, align=PP_ALIGN.RIGHT)
    add_notes(slide, notes)
    return slide


def add_visual_content_slide(prs, part_num, part_tag, title, subtitle, fig_filename, take_home,
                             slide_idx, total_slides, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C_BG)
    add_header(slide, part_num, part_tag, title, subtitle, slide_idx, total_slides)
    add_picture_fit(slide, FIG_DIR / fig_filename,
                    Inches(0.45), Inches(1.36), Inches(12.43), Inches(5.26))
    add_take_home(slide, part_num, take_home)
    add_notes(slide, notes)
    return slide


# ---------------------------------------------------------------------------
# Construcción de las 21 diapositivas (30 minutos exactos)
# ---------------------------------------------------------------------------
def build_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    TOTAL = 21

    # ==================================================================
    # SLIDE 01: PORTADA
    # ==================================================================
    s1 = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s1, C_BG)
    add_rect(s1, Inches(0.0), Inches(0.0), Inches(0.20), SLIDE_H, fill_rgb=PART_RGB[0])

    # Etiqueta superior
    pill = add_rounded_rect(s1, Inches(0.75), Inches(1.10), Inches(3.85), Inches(0.38),
                            fill_rgb=PART_TINT[0], border_rgb=PART_RGB[0], border_pt=1.0, radius=0.45)
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "CHARLA INTRODUCTORIA  ·  30 MINUTOS"
    r.font.name = FONT_MAIN; r.font.size = Pt(10.5); r.font.bold = True; r.font.color.rgb = PART_RGB[0]

    add_textbox(s1, Inches(0.75), Inches(1.75), Inches(6.15), Inches(1.75),
                "Cómo leer una figura\nde scRNA-seq", font_size=40, bold=True, color=C_INK, line_spacing=1.08)

    add_textbox(s1, Inches(0.75), Inches(3.55), Inches(6.00), Inches(0.75),
                "De los puntos a las conclusiones biológicas", font_size=21, color=PART_RGB[0], bold=True)

    add_rect(s1, Inches(0.75), Inches(4.42), Inches(1.40), Inches(0.05), fill_rgb=PART_RGB[4])

    # Tarjeta discreta del hilo conductor biológico
    add_rounded_rect(s1, Inches(0.75), Inches(4.78), Inches(5.80), Inches(1.42),
                     fill_rgb=C_WHITE, border_rgb=C_BORDER, border_pt=1.0, radius=0.14)
    add_textbox(s1, Inches(0.95), Inches(4.92), Inches(5.40), Inches(0.32),
                "Hilo conductor de toda la charla", font_size=11.5, bold=True, color=C_INK)
    add_textbox(
        s1, Inches(0.95), Inches(5.26), Inches(5.40), Inches(0.85),
        "Mismo dataset (piel sana vs. piel inflamada), mismo UMAP y mismos colores de inicio a fin, para añadir una capa nueva en cada diapositiva.",
        font_size=11.5, color=C_MID, line_spacing=1.22
    )

    # Ilustración UMAP limpia a la derecha
    add_picture_fit(s1, FIG_DIR / "fig00_cover_umap.png",
                    Inches(6.75), Inches(0.55), Inches(6.25), Inches(6.35))

    add_notes(s1, """[0.5 min] Bienvenida.
Objetivo de los próximos 30 minutos: aprender a leer críticamente cualquier figura moderna de secuenciación de ARN de célula única (scRNA-seq), sin necesidad de fórmulas pesadas ni detalles de química.
Usaremos exactamente el mismo experimento de piel sana vs. piel inflamada a lo largo de toda la presentación para construir intuición capa por capa.""")

    # ==================================================================
    # SLIDE 02: OBJETIVOS DE APRENDIZAJE + ARCO NARRATIVO
    # ==================================================================
    s2 = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s2, C_BG)
    add_header(s2, 0, "Objetivos y hoja de ruta",
               "Al terminar esta charla podrás responder cinco preguntas",
               "Frente a cualquier figura de scRNA-seq, estas 5 preguntas ordenan toda la interpretación",
               2, TOTAL)

    questions = [
        ("1", "¿Qué representa\ncada punto?", "Tejido → matriz\ny dimensiones", PART_RGB[1], PART_TINT[1]),
        ("2", "¿Qué tipos celulares\nestán presentes?", "UMAP, clustering\ny marcadores", PART_RGB[2], PART_TINT[2]),
        ("3", "¿Qué genes están\nexpresando?", "Feature, dot, violin\ny heatmap", PART_RGB[3], PART_TINT[3]),
        ("4", "¿Qué cambia entre\ncondiciones?", "Abundancia vs.\nexpresión diferencial", PART_RGB[4], PART_TINT[4]),
        ("5", "¿Qué conclusiones\nson realmente válidas?", "Réplicas biológicas\ny evidencia integrada", PART_RGB[5], PART_TINT[5]),
    ]

    card_w = Inches(2.28)
    gap = Inches(0.20)
    start_x = Inches(0.55)
    for idx, (num, q_txt, sub_txt, acc, tnt) in enumerate(questions):
        cx = start_x + idx * (card_w + gap)
        add_rounded_rect(s2, cx, Inches(1.48), card_w, Inches(1.92),
                         fill_rgb=C_WHITE, border_rgb=acc, border_pt=1.2, radius=0.12)
        # Círculo numerado
        badge = add_rounded_rect(s2, cx + Inches(0.14), Inches(1.60), Inches(0.36), Inches(0.36),
                                 fill_rgb=acc, radius=0.50)
        tf = badge.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = num; r.font.name = FONT_MAIN; r.font.size = Pt(12); r.font.bold = True; r.font.color.rgb = C_WHITE

        add_textbox(s2, cx + Inches(0.14), Inches(2.04), card_w - Inches(0.26), Inches(0.72),
                    q_txt, font_size=12.5, bold=True, color=C_INK, line_spacing=1.15)
        add_textbox(s2, cx + Inches(0.14), Inches(2.78), card_w - Inches(0.26), Inches(0.55),
                    sub_txt, font_size=10.5, color=C_MID, line_spacing=1.15)

    # Arco narrativo visual abajo
    add_textbox(s2, Inches(0.55), Inches(3.58), Inches(12.2), Inches(0.30),
                "El arco narrativo de los próximos 30 minutos", font_size=12.0, bold=True, color=C_MID)
    add_picture_fit(s2, FIG_DIR / "fig14_narrative_arc.png",
                    Inches(0.45), Inches(3.90), Inches(12.43), Inches(3.30))

    add_notes(s2, """[0.5 - 1 min] Mostrar las 5 preguntas clave que la audiencia podrá responder al finalizar.
Recorrer brevemente el arco narrativo de izquierda a derecha: empezamos entendiendo por qué célula única y qué medimos, luego quién está ahí, qué está haciendo, qué cambia entre condiciones (abundancia vs. expresión) y finalmente cómo juzgar la confianza biológica.""")

    # ==================================================================
    # SLIDE 03: SEPARADOR PARTE I
    # ==================================================================
    add_section_divider(
        prs, 1, "01",
        "Parte I · Del tejido a las células individuales",
        "Entender de dónde vienen los datos antes de mirar el primer gráfico",
        "6 minutos  ·  3 diapositivas",
        3, TOTAL,
        "[Transición] Comenzamos la Parte I (6 minutos): de la pregunta biológica en el tejido a la matriz de expresión."
    )

    # ==================================================================
    # SLIDE 04 (Guion Slide 1): ¿Qué estamos viendo realmente?
    # ==================================================================
    add_visual_content_slide(
        prs, 1, "Parte I · Del tejido a las células",
        "¿Qué estamos viendo realmente?",
        "Imagina abrir un paper sobre inflamación en piel y encontrar esta figura. ¿Por dónde empezarías a leerla?",
        "fig01_multipanel_paper.png",
        "Cada panel de una figura de scRNA-seq responde una pregunta biológica diferente.",
        4, TOTAL,
        """[2 min — Slide 1 del guion]
Mostrar esta figura multipanel completa SIN explicarla todavía.
Preguntar abiertamente a la audiencia: "¿Por qué panel empezarían si abrieran este paper hoy? ¿Qué les llama más la atención y qué les intimida más?"
Introducir la pregunta biológica que acompañará todo el talk: ¿Qué cambia en la piel cuando pasa de un estado sano a un estado inflamado?
Prometer que en 25 minutos volveremos a esta EXACTA figura y la leeremos con total naturalidad."""
    )

    # ==================================================================
    # SLIDE 05 (Guion Slide 2): ¿Por qué necesitamos resolución de célula única?
    # ==================================================================
    add_visual_content_slide(
        prs, 1, "Parte I · Del tejido a las células",
        "¿Por qué necesitamos resolución de célula única?",
        "En bulk RNA-seq, un gen inflamatorio sube 3× en piel inflamada — pero tres historias celulares distintas producen la misma barra",
        "fig02_bulk_vs_singlecell.png",
        "La misma señal a nivel de tejido puede surgir de cambios celulares completamente distintos.",
        5, TOTAL,
        """[2 min — Slide 2 del guion]
Comparar piel sana vs. piel inflamada en bulk RNA-seq: vemos un aumento de 3× en un gen inflamatorio (por ejemplo, S100a8).
El problema del bulk es que licúa el tejido completo y solo devuelve un promedio.
Mostrar los tres escenarios que generan exactamente el mismo 3×:
- Escenario A: llegan más células que ya expresaban el gen (reclutamiento de neutrófilos).
- Escenario B: las mismas células residentes (queratinocitos) suben su expresión interna.
- Escenario C: ambos mecanismos ocurren a la vez.
Para distinguir entre estos tres mecanismos necesitamos medir célula por célula."""
    )

    # ==================================================================
    # SLIDE 06 (Guion Slide 3): ¿Qué mide exactamente el scRNA-seq?
    # ==================================================================
    add_visual_content_slide(
        prs, 1, "Parte I · Del tejido a las células",
        "¿Qué mide exactamente el scRNA-seq?",
        "Disociamos el tejido, etiquetamos cada célula y molécula de ARN, y construimos una matriz de expresión",
        "fig03_tissue_to_matrix.png",
        "Cada célula queda representada como un vector numérico de expresión génica.",
        6, TOTAL,
        """[2 min — Slide 3 del guion]
Recorrer el esquema de izquierda a derecha sin entrar en química de secuenciación:
1. Disociación del tejido en células individuales.
2. Captura de ARN con dos etiquetas simples: cell barcode (¿de qué célula viene?) y UMI (¿cuántas moléculas originales contamos, sin duplicados de PCR?).
3. El resultado final es siempre una tabla/matriz: filas = células, columnas = genes.
Dos conceptos esenciales para leer cualquier figura:
- Un 0 NO siempre significa ausencia biológica: puede ser falta de captura (dropout).
- Normalizamos porque algunas células capturan más moléculas totales que otras; así comparamos de forma justa."""
    )

    # ==================================================================
    # SLIDE 07: SEPARADOR PARTE II
    # ==================================================================
    add_section_divider(
        prs, 2, "02",
        "Parte II · Entendiendo el paisaje celular",
        "Cómo pasamos de una tabla de miles de genes a identificar cada tipo celular",
        "8 minutos  ·  4 diapositivas",
        7, TOTAL,
        "[Transición] Pasamos a la Parte II (8 minutos): cómo se construye un UMAP, cómo leerlo con cautela y cómo identificamos quién es quién."
    )

    # ==================================================================
    # SLIDE 08 (Guion Slide 4): ¿Cómo pasan miles de genes a dos dimensiones?
    # ==================================================================
    add_visual_content_slide(
        prs, 2, "Parte II · Paisaje celular",
        "¿Cómo pasan miles de genes a dos dimensiones?",
        "Cada gen es una dimensión: de 1 gen en una línea hasta ~20,000 genes resumidos en un mapa UMAP",
        "fig04_dim_reduction.png",
        "El UMAP es una representación simplificada de las similitudes transcripcionales entre células.",
        8, TOTAL,
        """[2 min — Slide 4 del guion]
Mismas células y mismos colores en los 4 paneles:
- Con 1 gen (Krt5) en una línea 1D solo separamos queratinocitos basales.
- Con 2 genes (Krt5 vs. Cd3d) ya separamos basales y células T.
- Con 3 genes (Krt5, Cd3d, Csf1r) añadimos macrófagos, pero el ojo humano se detiene en 3D.
- Con ~20,000 genes usamos tres pasos intuitivos (sin fórmulas): PCA resume las variaciones mayores, un grafo conecta células vecinas con perfiles parecidos, y UMAP dibuja esas vecindades en 2D."""
    )

    # ==================================================================
    # SLIDE 09 (Guion Slide 5): Cómo leer un UMAP — y cómo NO leerlo
    # ==================================================================
    s9 = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s9, C_BG)
    add_header(s9, 2, "Parte II · Paisaje celular",
               "Cómo leer un UMAP — y cómo NO leerlo",
               "Cada punto es una célula: la estructura local es informativa, pero la geometría global engaña",
               9, TOTAL)

    # UMAP anotado a la izquierda
    add_picture_fit(s9, FIG_DIR / "fig05_umap_dos_donts.png",
                    Inches(0.48), Inches(1.36), Inches(7.45), Inches(5.26))

    # Dos tarjetas nativas editables a la derecha (Sí vs. No)
    rx = Inches(8.12)
    rw = Inches(4.66)

    # Tarjeta VERDE: Qué SÍ puedes interpretar
    add_rounded_rect(s9, rx, Inches(1.42), rw, Inches(2.48),
                     fill_rgb=RGBColor(0xEF, 0xFA, 0xF3), border_rgb=RGBColor(0xA7, 0xDF, 0xC0), border_pt=1.2, radius=0.08)
    add_rect(s9, rx, Inches(1.42), rw, Inches(0.42), fill_rgb=PART_RGB[2])
    add_textbox(s9, rx + Inches(0.16), Inches(1.44), rw - Inches(0.32), Inches(0.38),
                "✓   Qué SÍ puedes interpretar", font_size=13.5, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)

    yes_items = [
        "Similitud transcripcional local entre células vecinas",
        "Grupos bien definidos de células con perfiles afines",
        "Posible heterogeneidad dentro de una misma población",
        "Vecindarios locales preservados desde el espacio de expresión",
    ]
    tb_y = s9.shapes.add_textbox(rx + Inches(0.18), Inches(1.94), rw - Inches(0.32), Inches(1.88))
    tf_y = tb_y.text_frame; tf_y.word_wrap = True
    for i, item in enumerate(yes_items):
        p = tf_y.paragraphs[0] if i == 0 else tf_y.add_paragraph()
        p.space_after = Pt(6)
        p.line_spacing = 1.12
        r_b = p.add_run(); r_b.text = "•  "; r_b.font.name = FONT_MAIN; r_b.font.size = Pt(12); r_b.font.bold = True; r_b.font.color.rgb = PART_RGB[2]
        r_t = p.add_run(); r_t.text = item; r_t.font.name = FONT_MAIN; r_t.font.size = Pt(11.5); r_t.font.color.rgb = C_INK

    # Tarjeta CORAL: Qué NO puedes inferir directamente
    add_rounded_rect(s9, rx, Inches(4.06), rw, Inches(2.50),
                     fill_rgb=RGBColor(0xFF, 0xF5, 0xF3), border_rgb=RGBColor(0xF3, 0xC2, 0xB8), border_pt=1.2, radius=0.08)
    add_rect(s9, rx, Inches(4.06), rw, Inches(0.42), fill_rgb=PART_RGB[4])
    add_textbox(s9, rx + Inches(0.16), Inches(4.08), rw - Inches(0.32), Inches(0.38),
                "✗   Qué NO puedes inferir directamente", font_size=13.5, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)

    no_items = [
        "Proximidad física real dentro del tejido",
        "Distancias biológicas exactas entre grupos lejanos",
        "Dirección de desarrollo o diferenciación temporal",
        "Abundancia poblacional a partir del área visual del cluster",
    ]
    tb_n = s9.shapes.add_textbox(rx + Inches(0.18), Inches(4.58), rw - Inches(0.32), Inches(1.90))
    tf_n = tb_n.text_frame; tf_n.word_wrap = True
    for i, item in enumerate(no_items):
        p = tf_n.paragraphs[0] if i == 0 else tf_n.add_paragraph()
        p.space_after = Pt(6)
        p.line_spacing = 1.12
        r_b = p.add_run(); r_b.text = "•  "; r_b.font.name = FONT_MAIN; r_b.font.size = Pt(12); r_b.font.bold = True; r_b.font.color.rgb = PART_RGB[4]
        r_t = p.add_run(); r_t.text = item; r_t.font.name = FONT_MAIN; r_t.font.size = Pt(11.5); r_t.font.color.rgb = C_INK

    add_take_home(s9, 2, "El UMAP conserva aspectos de similitud celular local, pero su geometría tiene limitaciones claras.")
    add_notes(s9, """[2 min — Slide 5 del guion]
Explicar directamente sobre el UMAP:
- Cada punto es una célula; UMAP1 y UMAP2 NO tienen unidades biológicas directas.
- Dos células muy cercanas suelen expresar genes parecidos.
- En cambio, si el grupo A está el doble de lejos del grupo B que del C, NO significa que sea el doble de diferente.
- Tampoco indica cercanía física en la piel, ni trayectoria de desarrollo, ni abundancia por el tamaño visual de la nube (los puntos se superponen y dependen de parámetros).""")

    # ==================================================================
    # SLIDE 10 (Guion Slide 6): ¿Cómo sabemos qué célula es cuál?
    # ==================================================================
    add_visual_content_slide(
        prs, 2, "Parte II · Paisaje celular",
        "¿Cómo sabemos qué célula es cuál?",
        "Primero agrupamos por similitud (clusters) y luego asignamos identidad biológica usando combinaciones de genes marcadores",
        "fig06_clustering_annotation.png",
        "El clustering agrupa células similares; la anotación celular asigna significado biológico a esos grupos.",
        10, TOTAL,
        """[2 min — Slide 6 del guion]
Recorrer los tres UMAPs de izquierda a derecha:
1. UMAP gris: solo vemos islas de células sin nombre.
2. Clustering: un algoritmo asigna números (C0 a C5) según similitud transcripcional. Un cluster NO es automáticamente un tipo celular.
3. Anotación: revisamos combinaciones de genes marcadores canónicos (fila inferior):
   - Queratinocitos basales: Krt5, Krt14
   - Queratinocitos diferenciados: Krt1, Krt10
   - Fibroblastos: Col1a1, Dcn
   - Macrófagos: Csf1r, Adgre1
   - Células T: Cd3d, Cd3e
   - Neutrófilos: Ly6g, Csf3r
Mencionar brevemente la diferencia entre identidad celular (qué célula es) y estado celular (qué está haciendo en ese momento)."""
    )

    # ==================================================================
    # SLIDE 11 (Guion Slide 7): ¿Dónde se expresa mi gen?
    # ==================================================================
    add_visual_content_slide(
        prs, 2, "Parte II · Paisaje celular",
        "¿Dónde se expresa mi gen?",
        "Los feature plots proyectan la expresión de un gen célula por célula sobre exactamente el mismo UMAP",
        "fig07_feature_plots.png",
        "Algunos genes definen identidad celular, mientras otros revelan estados compartidos entre distintas poblaciones.",
        11, TOTAL,
        """[2 min — Slide 7 del guion]
Recorrer los 4 patrones típicos de un feature plot sobre el mismo UMAP:
1. Krt14: marcador específico de identidad (restringido a queratinocitos basales).
2. Ptprc (CD45): gen compartido por múltiples poblaciones inmunes (T, macrófagos y neutrófilos).
3. S100a8: respuesta inflamatoria presente en neutrófilos y activada en epitelio inflamado.
4. Mki67: proliferación celular — ilustra heterogeneidad DENTRO de un mismo cluster (solo un polo de basales y algunas T están dividiéndose).
Recordar la escala de color y enfatizar que el color gris (0 detectado) no prueba ausencia absoluta por efecto del dropout."""
    )

    # ==================================================================
    # SLIDE 12: SEPARADOR PARTE III
    # ==================================================================
    add_section_divider(
        prs, 3, "03",
        "Parte III · Leyendo patrones de expresión génica",
        "Aprender a interpretar los tres gráficos más comunes en cualquier paper de scRNA-seq",
        "6 minutos  ·  3 diapositivas",
        12, TOTAL,
        "[Transición] En la Parte III (6 minutos) dominaremos los tres gráficos que resumen expresión génica: dot plot, violin plot y heatmap."
    )

    # ==================================================================
    # SLIDE 13 (Guion Slide 8): Cómo leer un dot plot
    # ==================================================================
    add_visual_content_slide(
        prs, 3, "Parte III · Patrones de expresión",
        "Cómo leer un dot plot",
        "Cada punto codifica dos variables al mismo tiempo: qué porcentaje de células expresa el gen y con qué intensidad",
        "fig08_dotplot_guide.png",
        "La frecuencia de expresión (% de células) y la magnitud de expresión (nivel promedio) son dos propiedades distintas.",
        13, TOTAL,
        """[2 min — Slide 8 del guion]
Empezar por la izquierda con los 4 casos conceptuales:
- Grande y oscuro: muchas células expresan el gen y a nivel alto (ej. Krt5 en basales).
- Grande y claro: casi todas las células lo expresan, pero a nivel bajo (ej. Actb).
- Pequeño y oscuro: pocas células lo expresan, pero muy fuerte (ej. Mki67 en el subgrupo proliferativo).
- Pequeño y claro: señal escasa y débil.
Pasar a la derecha al dot plot de nuestro dataset de piel: señalar cómo los marcadores de identidad forman una diagonal limpia y cómo Mki67 aparece pequeño y oscuro. Recordar siempre mirar la leyenda (escala cruda vs. escalada por gen)."""
    )

    # ==================================================================
    # SLIDE 14 (Guion Slide 9): Cómo leer un violin plot
    # ==================================================================
    add_visual_content_slide(
        prs, 3, "Parte III · Patrones de expresión",
        "Cómo leer un violin plot",
        "El eje vertical indica nivel de expresión y el ancho muestra cuántas células se concentran en cada valor",
        "fig09_violin_guide.png",
        "Dos poblaciones con una expresión promedio similar pueden tener distribuciones biológicamente muy distintas.",
        14, TOTAL,
        """[2 min — Slide 9 del guion]
A la izquierda, desmitificar la forma del violin plot mostrando paso a paso que son los mismos datos:
1. Nube de puntos (células individuales) → 2. Histograma rotado → 3. Curva de densidad suavizada → 4. Espejado en forma de violín.
A la derecha, el mensaje más importante: dos poblaciones con la MISMA media (μ = 2.0). La población A es homogénea (todas responden igual), mientras que la B es bimodal (la mitad apagada y la mitad muy encendida). Un gráfico de barras ocultaría completamente esa heterogeneidad."""
    )

    # ==================================================================
    # SLIDE 15 (Guion Slide 10): Cómo leer un heatmap
    # ==================================================================
    add_visual_content_slide(
        prs, 3, "Parte III · Patrones de expresión",
        "Cómo leer un heatmap",
        "El escalado por fila (Z-score) y el agrupamiento revelan módulos coordinados que los valores crudos ocultan",
        "fig10_heatmap_guide.png",
        "Los heatmaps revelan programas coordinados de expresión génica; verifica siempre qué representan los colores.",
        15, TOTAL,
        """[2 min — Slide 10 del guion]
Explicar qué representan filas (genes) y columnas (aquí poblaciones agregadas; en otros papers pueden ser células individuales).
Recorrer los 4 pasos sobre exactamente la misma matriz:
1. Números crudos: imposible captar patrones de un vistazo.
2. Heatmap sin escalar: un solo gen muy abundante (Krt10) se roba toda la paleta y aplasta al resto.
3. Z-score por fila: cada gen se compara contra su propio promedio (rojo = por encima de su media, azul = por debajo). ¡Ojo: un rojo en Z-score no significa que un gen tenga más moléculas que otro gen!
4. Agrupado por módulos: emergen tres programas claros — identidad epitelial, respuesta inflamatoria y proliferación."""
    )

    # ==================================================================
    # SLIDE 16: SEPARADOR PARTE IV
    # ==================================================================
    add_section_divider(
        prs, 4, "04",
        "Parte IV · ¿Qué cambia entre condiciones?",
        "Pasar de describir las células a responder preguntas biológicas con rigor",
        "6 minutos  ·  2 diapositivas",
        16, TOTAL,
        "[Transición] Llegamos a la Parte IV (6 minutos): la parte más importante para extraer conclusiones biológicas sólidas al comparar condiciones."
    )

    # ==================================================================
    # SLIDE 17 (Guion Slide 11 — Slide estrella): ¿Hay más células o están cambiando?
    # ==================================================================
    add_visual_content_slide(
        prs, 4, "Parte IV · Slide clave",
        "¿Hay más células o están cambiando las mismas?",
        "Regresamos a piel sana vs. inflamada: la inflamación actúa simultáneamente sobre la composición y el estado celular",
        "fig11_abundance_vs_expression.png",
        "La inflamación puede remodelar tanto la composición celular (abundancia) como los estados transcripcionales (expresión).",
        17, TOTAL,
        """[3 min — Slide 11 del guion — UNA DE LAS SLIDES MÁS IMPORTANTES]
Volver explícitamente a la pregunta del inicio (Slide 2): en piel inflamada, ¿hay más células o cambian las mismas?
Recorrer ambas columnas con calma:
1. Izquierda — Abundancia diferencial: en el split UMAP y el barplot apilado vemos que los neutrófilos saltan de 5% a 20%. Aclaración vital: en scRNA-seq medimos proporciones relativas (suman 100%), no conteos absolutos; si una población crece mucho, las demás bajan en porcentaje automáticamente.
2. Derecha — Expresión diferencial: usando una ESCALA DE COLOR COMPARTIDA (imprescindible al comparar condiciones!), vemos que S100a8 se enciende fuertemente DENTRO de los queratinocitos basales (confirmado en el violin plot: de bajo a alto).
Conclusión: en este tejido ocurren ambos fenómenos a la vez."""
    )

    # ==================================================================
    # SLIDE 18 (Guion Slide 12): ¿Cuándo una diferencia es biológicamente relevante?
    # ==================================================================
    add_visual_content_slide(
        prs, 4, "Parte IV · Cambios entre condiciones",
        "¿Cuándo una diferencia es biológicamente relevante?",
        "Un volcano plot combina magnitud y confianza estadística — pero esa confianza depende de las réplicas biológicas reales",
        "fig12_volcano_replicates.png",
        "Miles de células provenientes de un solo ratón siguen representando una sola réplica biológica.",
        18, TOTAL,
        """[3 min — Slide 12 del guion]
Empezar por la derecha (Volcano plot en queratinocitos basales, Inflamada vs. Sana):
- Eje X: log2 Fold Change (izquierda = baja, derecha = sube; magnitud del cambio).
- Eje Y: -log10 p-valor ajustado (más arriba = mayor significancia estadística).
- Señalar el punto amarillo: p-valor diminuto, pero cambio minúsculo → significancia estadística NO es lo mismo que relevancia biológica.
Pasar a la izquierda (el error más común en literatura de scRNA-seq):
- 10,000 células de 1 solo ratón siguen siendo n = 1 (pseudorreplicación).
- Con 5 ratones independientes por condición usamos pseudobulk (agregamos células por animal y tipo celular) y verificamos en el panel inferior que S100a8 sube de forma consistente en los 5 ratones inflamados."""
    )

    # ==================================================================
    # SLIDE 19: SEPARADOR PARTE V
    # ==================================================================
    add_section_divider(
        prs, 5, "05",
        "Parte V · Integrando todas las piezas",
        "Aplicar lo aprendido a la misma figura compleja del inicio",
        "4 minutos  ·  recorrido + discusión",
        19, TOTAL,
        "[Transición] Parte V (4 minutos): volvemos a la figura del minuto 1 para comprobar que ahora cada panel tiene sentido."
    )

    # ==================================================================
    # SLIDE 20 (Guion Slide 13): ¿Puedes leer ahora esta figura?
    # ==================================================================
    s20 = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s20, C_BG)
    add_header(s20, 5, "Parte V · Integración",
               "¿Puedes leer ahora esta figura?",
               "Es exactamente la misma figura del inicio: ahora cada panel responde una pieza concreta de la historia",
               20, TOTAL)

    # Figura multipanel A-G con insignias coloreadas a la izquierda
    add_picture_fit(s20, FIG_DIR / "fig13_multipanel_walkthrough.png",
                    Inches(0.42), Inches(1.36), Inches(8.10), Inches(5.26))

    # Guía panel por panel + preguntas críticas a la derecha
    gx = Inches(8.64)
    gw = Inches(4.22)

    # Tarjeta superior: Tabla A-G -> Pregunta
    add_rounded_rect(s20, gx, Inches(1.40), gw, Inches(3.38),
                     fill_rgb=C_WHITE, border_rgb=C_BORDER, border_pt=1.0, radius=0.06)
    add_textbox(s20, gx + Inches(0.14), Inches(1.48), gw - Inches(0.28), Inches(0.32),
                "Guía rápida: panel → pregunta", font_size=12.0, bold=True, color=C_INK)

    panel_rows = [
        ("A", "Diseño exp.",  "¿Qué se midió? (n = 5/grupo)", PART_RGB[1]),
        ("B", "UMAP",         "¿Qué poblaciones existen?",     PART_RGB[2]),
        ("C", "Dot plot",     "¿Cómo se identificaron?",       PART_RGB[3]),
        ("D", "Feature plot", "¿Dónde se expresa S100a8?",     PART_RGB[2]),
        ("E", "Composición",  "¿Qué cambia en frecuencia?",    PART_RGB[4]),
        ("F", "Volcano plot", "¿Qué genes cambian en Q. bas.?", PART_RGB[4]),
        ("G", "Heatmap",      "¿Qué programas emergen?",       PART_RGB[3]),
    ]
    y_row = Inches(1.86)
    for letter, pname, qtxt, pcol in panel_rows:
        # Mini insignia de letra
        b = add_rounded_rect(s20, gx + Inches(0.14), y_row, Inches(0.30), Inches(0.30), fill_rgb=pcol, radius=0.25)
        tf = b.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = letter; r.font.name = FONT_MAIN; r.font.size = Pt(9.5); r.font.bold = True; r.font.color.rgb = C_WHITE

        tb = s20.shapes.add_textbox(gx + Inches(0.50), y_row - Inches(0.02), gw - Inches(0.60), Inches(0.34))
        tf2 = tb.text_frame; tf2.word_wrap = True; tf2.vertical_anchor = MSO_ANCHOR.MIDDLE
        p2 = tf2.paragraphs[0]
        r1 = p2.add_run(); r1.text = f"{pname}: "; r1.font.name = FONT_MAIN; r1.font.size = Pt(10.0); r1.font.bold = True; r1.font.color.rgb = C_INK
        r2 = p2.add_run(); r2.text = qtxt; r2.font.name = FONT_MAIN; r2.font.size = Pt(9.8); r2.font.color.rgb = C_MID
        y_row += Inches(0.405)

    # Tarjeta inferior: 4 preguntas de discusión crítica
    add_rounded_rect(s20, gx, Inches(4.88), gw, Inches(1.72),
                     fill_rgb=PART_TINT[5], border_rgb=PART_RGB[5], border_pt=1.0, radius=0.08)
    add_textbox(s20, gx + Inches(0.14), Inches(4.96), gw - Inches(0.28), Inches(0.28),
                "Discusión con la audiencia", font_size=11.0, bold=True, color=PART_RGB[5])

    disc_q = [
        "1. ¿Cuál es el hallazgo biológico principal?",
        "2. ¿Qué paneles respaldan esa conclusión?",
        "3. ¿Qué explicaciones alternativas quedan abiertas?",
        "4. ¿Qué experimento adicional necesitarías?",
    ]
    tb_d = s20.shapes.add_textbox(gx + Inches(0.14), Inches(5.26), gw - Inches(0.26), Inches(1.28))
    tf_d = tb_d.text_frame; tf_d.word_wrap = True
    for i, dq in enumerate(disc_q):
        p = tf_d.paragraphs[0] if i == 0 else tf_d.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run(); r.text = dq; r.font.name = FONT_MAIN; r.font.size = Pt(10.0); r.font.color.rgb = C_INK

    add_take_home(s20, 5, "Leer una figura de scRNA-seq significa conectar múltiples capas de evidencia para responder una pregunta biológica.")
    add_notes(s20, """[2 min recorrido + 2 min discusión — Slide 13 del guion]
Recorrer con la audiencia panel por panel (A a G):
- A: piel sana vs. inflamada con 5 ratones por grupo (réplicas biológicas).
- B y C: identificamos 6 poblaciones de piel confirmadas por marcadores canónicos.
- D: S100a8 se concentra en neutrófilos y queratinocitos activados.
- E: infiltración marcada de neutrófilos (5% → 20%).
- F y G: dentro de los queratinocitos basales se induce un programa inflamatorio y proliferativo (S100a8, Krt6a, Cxcl2, Mki67) mientras disminuyen marcadores de diferenciación terminal (Lor, Krt10).
Abrir 2 minutos de discusión con las 4 preguntas críticas (ej. validar espacialmente o por citometría los conteos absolutos).""")

    # ==================================================================
    # SLIDE 21: CIERRE — LA BRÚJULA FINAL
    # ==================================================================
    s21 = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s21, C_BG)
    add_rect(s21, Inches(0.0), Inches(0.0), Inches(0.20), SLIDE_H, fill_rgb=PART_RGB[5])

    add_textbox(s21, Inches(0.75), Inches(0.45), Inches(11.8), Inches(0.36),
                "RESUMEN FINAL · LA BRÚJULA PARA CUALQUIER FIGURA DE scRNA-seq",
                font_size=11.0, bold=True, color=PART_RGB[5], align=PP_ALIGN.CENTER)

    # Tarjeta central con la frase filosófica de cierre
    add_rounded_rect(s21, Inches(0.95), Inches(0.92), Inches(11.43), Inches(1.48),
                     fill_rgb=C_WHITE, border_rgb=PART_RGB[5], border_pt=1.5, radius=0.14)
    add_textbox(
        s21, Inches(1.20), Inches(1.06), Inches(10.93), Inches(1.22),
        "«¿Quién está ahí?   ¿Qué está haciendo?\n¿Qué cambia?   ¿Y cuánta confianza tenemos?»",
        font_size=26, bold=True, color=C_INK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22
    )

    # Arco narrativo visual
    add_picture_fit(s21, FIG_DIR / "fig14_narrative_arc.png",
                    Inches(0.55), Inches(2.62), Inches(12.23), Inches(3.05))

    # Franja sutil de alcance ("Para una segunda charla")
    add_rounded_rect(s21, Inches(0.75), Inches(5.90), Inches(11.83), Inches(1.12),
                     fill_rgb=C_SOFT_BG, border_rgb=C_BORDER, border_pt=0.9, radius=0.14)
    add_textbox(s21, Inches(0.98), Inches(6.00), Inches(11.40), Inches(0.28),
                "¿Qué dejamos deliberadamente para una segunda charla (nivel intermedio-avanzado)?",
                font_size=11.0, bold=True, color=C_MID)
    add_textbox(
        s21, Inches(0.98), Inches(6.32), Inches(11.40), Inches(0.62),
        "Química de secuenciación  ·  Métricas detalladas de QC  ·  Selección de genes altamente variables  ·  Matemática de PCA/UMAP  ·  Integración y corrección de lotes  ·  Leiden vs. Louvain  ·  Pseudotiempo y RNA velocity  ·  Comunicación célula-célula",
        font_size=10.5, color=C_MID, line_spacing=1.24
    )

    add_textbox(s21, Inches(11.6), Inches(7.10), Inches(1.2), Inches(0.28),
                f"{TOTAL:02d} / {TOTAL:02d}", font_size=10, color=C_MUTED, align=PP_ALIGN.RIGHT)

    add_notes(s21, """[0.5 min — Cierre]
Cerrar con la frase que resume toda la filosofía de la charla:
"¿Quién está ahí? ¿Qué está haciendo? ¿Qué cambia? ¿Y cuánta confianza tenemos?"
Si ante cualquier figura de un paper futuro la audiencia se hace esas cuatro preguntas en orden, podrá leer incluso figuras muy complejas con criterio científico.
Mencionar los temas que deliberadamente quedaron fuera hoy como invitación a una segunda sesión. ¡Abrir espacio para preguntas!""")

    prs.save(str(OUT_PPTX))
    print(f"[OK] Presentación generada ({len(prs.slides)} slides): {OUT_PPTX}")


if __name__ == "__main__":
    build_presentation()
