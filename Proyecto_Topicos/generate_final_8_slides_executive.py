import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_executive_sales_presentation():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Rutas de recursos
    img_dir = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\extracted_images"
    logo_uagrm = os.path.join(img_dir, "image1.png")
    img_hist = os.path.join(img_dir, "image3.png")
    img_f1 = os.path.join(img_dir, "image5.png")
    img_conf = os.path.join(img_dir, "image6.png")
    img_ui1 = os.path.join(img_dir, "image7.png")
    img_ui2 = os.path.join(img_dir, "image8.png")
    img_pipe = os.path.join(img_dir, "pipeline_diagram.png")

    # Paleta Visual Profesional de Alto Impacto (Dark Keynote)
    CANVAS_BG = RGBColor(11, 15, 25)        # #0B0F19 Fondo Carbón Obsidiana
    CARD_BG = RGBColor(19, 26, 42)          # #131A2A Tarjeta Primaria
    CARD_BG_SUB = RGBColor(27, 36, 58)      # #1B243A Caja de Ejemplo / Énfasis
    BORDER_MUTED = RGBColor(40, 52, 79)     # Borde sutil
    BORDER_CYAN = RGBColor(56, 189, 248)    # Borde activo Cyan
    BORDER_EMERALD = RGBColor(52, 211, 153) # Borde activo Esmeralda
    BORDER_ROSE = RGBColor(251, 113, 133)   # Borde alerta Coral

    TEXT_TITLE = RGBColor(255, 255, 255)    # Blanco Puro
    TEXT_BODY = RGBColor(226, 232, 240)     # Gris Claro
    TEXT_MUTED = RGBColor(148, 163, 184)    # Gris Medio
    TEXT_HILITE = RGBColor(56, 189, 248)    # Cyan Eléctrico
    TEXT_GREEN = RGBColor(52, 211, 153)     # Verde Éxito
    TEXT_AMBER = RGBColor(251, 191, 36)     # Ámbar
    TEXT_ROSE = RGBColor(251, 113, 133)     # Rojo / Alerta

    def set_canvas(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = CANVAS_BG
        bg.line.fill.background()
        return bg

    def draw_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_MUTED, line_width=1.0):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(line_width)
        else:
            shape.line.fill.background()
        return shape

    def draw_header(slide, badge_text, title_text, subtitle_text, accent_color=BORDER_CYAN):
        # Badge Superior
        b_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(10), Inches(0.28))
        tf_b = b_box.text_frame
        tf_b.word_wrap = True
        tf_b.margin_left = tf_b.margin_top = tf_b.margin_right = tf_b.margin_bottom = 0
        p_b = tf_b.paragraphs[0]
        p_b.text = badge_text.upper()
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = accent_color

        # Título Principal
        t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.66), Inches(11.733), Inches(0.55))
        tf_t = t_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(21)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE

        # Subtítulo Guía
        s_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.22), Inches(11.733), Inches(0.42))
        tf_s = s_box.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = subtitle_text
        p_s.font.name = "Segoe UI"
        p_s.font.size = Pt(11)
        p_s.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 1: PORTADA EJECUTIVA / VESTIA
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_canvas(s1)

    if os.path.exists(logo_uagrm):
        s1.shapes.add_picture(logo_uagrm, Inches(0.8), Inches(0.65), height=Inches(1.25))

    ubox = s1.shapes.add_textbox(Inches(2.05), Inches(0.65), Inches(10.4), Inches(1.25))
    tf_u = ubox.text_frame
    tf_u.word_wrap = True
    p1 = tf_u.paragraphs[0]
    p1.text = "UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_BODY

    p2 = tf_u.add_paragraph()
    p2.text = "Facultad de Ingeniería en Ciencias de la Computación y Telecomunicaciones"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MUTED

    p3 = tf_u.add_paragraph()
    p3.text = "ELEC103 — Tópicos Avanzados de Programación  ·  Docente: MSc. Ing. Kawaida Villegas Kenji"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(10)
    p3.font.bold = True
    p3.font.color.rgb = TEXT_HILITE

    # Tarjeta Hero VESTIA
    draw_card(s1, Inches(0.8), Inches(2.15), Inches(11.733), Inches(2.1), bg_color=CARD_BG, border_color=BORDER_CYAN, line_width=1.4)
    th_box = s1.shapes.add_textbox(Inches(1.1), Inches(2.3), Inches(11.133), Inches(1.8))
    tf_th = th_box.text_frame
    tf_th.word_wrap = True

    p = tf_th.paragraphs[0]
    p.text = "VESTIA: ASISTENTE VIRTUAL INTELIGENTE PARA TIENDAS DE ROPA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_s = tf_th.add_paragraph()
    p_s.text = "Pipeline Propietario de NLP Adaptado al Retail Minorista con Verificación de Inventario en Tiempo Real y Blindaje contra Alucinaciones."
    p_s.font.name = "Segoe UI"
    p_s.font.size = Pt(12)
    p_s.font.color.rgb = TEXT_GREEN
    p_s.space_before = Pt(6)

    p_s2 = tf_th.add_paragraph()
    p_s2.text = "Atención fluida por texto o voz nativa · Consultas en milisegundos a PostgreSQL · Cero costos de APIs externas por token."
    p_s2.font.name = "Segoe UI"
    p_s2.font.size = Pt(10)
    p_s2.font.color.rgb = TEXT_MUTED
    p_s2.space_before = Pt(4)

    # 4 Tarjetas del Equipo con Roles Comerciales
    team_data = [
        ("Carmen Aranibar", "FASE 1 & 2 + FRONTEND", "React 18 · Voz Nativa Web Speech\nNormalización y Tokenización Regex"),
        ("Fernando Calani", "FASE 3 & 4 — SEMÁNTICA", "Stop Words de Negocio (+8.5% F1)\nLematización spaCy e Interpretabilidad"),
        ("Ramiro Gonzales", "FASE 5 — CONTEXTO & API", "Bigramas N-Gramas · TF-IDF Sublineal\nFastAPI, PostgreSQL y 136 Pruebas"),
        ("Jorge Rojas", "FASE 6 — MODELO & FIABILIDAD", "Regresión Logística vs Naive Bayes\nUmbral 0.60 y Detector OOD (84%)")
    ]
    card_w = Inches(2.76)
    gap = Inches(0.23)
    start_x = Inches(0.8)
    team_y = Inches(4.5)
    team_h = Inches(2.2)

    for i, (name, role_badge, desc) in enumerate(team_data):
        cx = start_x + i * (card_w + gap)
        draw_card(s1, cx, team_y, card_w, team_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

        tb = s1.shapes.add_textbox(cx + Inches(0.18), team_y + Inches(0.18), card_w - Inches(0.36), team_h - Inches(0.36))
        tf = tb.text_frame
        tf.word_wrap = True

        p_r = tf.paragraphs[0]
        p_r.text = role_badge
        p_r.font.name = "Segoe UI"
        p_r.font.size = Pt(8.5)
        p_r.font.bold = True
        p_r.font.color.rgb = TEXT_HILITE

        p_n = tf.add_paragraph()
        p_n.text = name
        p_n.font.name = "Segoe UI"
        p_n.font.size = Pt(12)
        p_n.font.bold = True
        p_n.font.color.rgb = TEXT_TITLE
        p_n.space_before = Pt(3)

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(5)

    f_box = s1.shapes.add_textbox(Inches(0.8), Inches(6.85), Inches(11.7), Inches(0.35))
    tf_f = f_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "Gestión 2 - 2026  ·  Santa Cruz de la Sierra, Bolivia"
    p_f.font.name = "Segoe UI"
    p_f.font.size = Pt(9)
    p_f.font.color.rgb = RGBColor(100, 116, 139)

    # =========================================================================
    # SLIDE 2: EL PROBLEMA DEL COMERCIO DIGITAL (DOLOR DE NEGOCIO)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_canvas(s2)
    draw_header(s2, "DIAGNÓSTICO DEL MERCADO TEXTIL",
                "EL CUELLO DE BOTELLA DEL COMERCIO MINORISTA",
                "Por qué las tiendas de moda pierden más del 60% de sus ventas en canales digitales.",
                accent_color=TEXT_ROSE)

    left_w = Inches(5.6)
    left_h = Inches(1.52)
    gap_y = Inches(0.18)
    start_y = Inches(1.8)

    pains = [
        ("Saturación en el Mostrador",
         "El 70% de las consultas son repetitivas (tallas, stock, precios, envíos). Vendedores ocupados respondiendo WhatsApp pierden cierres de venta presenciales."),
        ("Fuga Crítica por Espera",
         "En el comercio digital, esperar 5 minutos es perder al cliente. El comprador se va con la competencia si no recibe respuesta inmediata 24/7."),
        ("El Fracaso de Soluciones Actuales",
         "Bots de botones rígidos aburren al cliente; y las IAs genéricas son lentas, cobran suscripciones por token y alucinan inventando stock o precios inexistentes.")
    ]

    for i, (p_title, p_body) in enumerate(pains):
        cur_y = start_y + i * (left_h + gap_y)
        draw_card(s2, Inches(0.8), cur_y, left_w, left_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

        ind = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), cur_y, Inches(0.08), left_h)
        ind.fill.solid()
        ind.fill.fore_color.rgb = TEXT_ROSE
        ind.line.fill.background()

        tb = s2.shapes.add_textbox(Inches(1.05), cur_y + Inches(0.14), left_w - Inches(0.35), left_h - Inches(0.28))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = f"0{i+1}.  {p_title}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = TEXT_TITLE

        p_b = tf.add_paragraph()
        p_b.text = p_body
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(4)

    # Lado Derecho: Evidencia de Dataset
    right_x = Inches(6.65)
    right_w = Inches(5.883)
    right_h = Inches(4.92)
    draw_card(s2, right_x, start_y, right_w, right_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

    if os.path.exists(img_hist):
        s2.shapes.add_picture(img_hist, right_x + Inches(0.2), start_y + Inches(0.2), width=right_w - Inches(0.4))

    tb_eda = s2.shapes.add_textbox(right_x + Inches(0.3), start_y + Inches(3.2), right_w - Inches(0.6), Inches(1.5))
    tf_eda = tb_eda.text_frame
    tf_eda.word_wrap = True

    p = tf_eda.paragraphs[0]
    p.text = "EVIDENCIA TÉCNICA DEL DATASET (ANÁLISIS EXPLORATORIO)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_AMBER

    eda_points = [
        "Frases cortas y coloquiales: Mediana de 8 palabras por consulta (rango de 2 a 16 palabras).",
        "Ambigüedad léxica extrema: La palabra «tienen» aparece en 10 intenciones distintas y distorsiona modelos estándar.",
        "Conclusión comercial: Procesadores de texto genéricos colapsan. Se requiere un pipeline adaptado quirúrgicamente al retail textil."
    ]
    for pt in eda_points:
        p_pt = tf_eda.add_paragraph()
        p_pt.text = "• " + pt
        p_pt.font.name = "Segoe UI"
        p_pt.font.size = Pt(9.5)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(3)

    # =========================================================================
    # SLIDE 3: LA SOLUCIÓN EN ACCIÓN: VESTIA (DEMO & ARQUITECTURA)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_canvas(s3)
    draw_header(s3, "LA SOLUCIÓN EN VIVO — PRODUCTO FINAL",
                "VESTIA EN ACCIÓN: RESPUESTAS INSTANTÁNEAS Y AUDITABLES",
                "Clasificación supervisada en 14 intenciones textiles y consulta a base de datos en <300ms sin alucinaciones.",
                accent_color=BORDER_CYAN)

    pipe_top = Inches(1.72)
    pipe_w = Inches(11.733)
    if os.path.exists(img_pipe):
        s3.shapes.add_picture(img_pipe, Inches(0.8), pipe_top, width=pipe_w)

    bot_y = Inches(3.45)
    # Capturas de la app
    if os.path.exists(img_ui1):
        s3.shapes.add_picture(img_ui1, Inches(0.8), bot_y, height=Inches(3.65))

    if os.path.exists(img_ui2):
        s3.shapes.add_picture(img_ui2, Inches(4.35), bot_y, height=Inches(3.65))

    spec_x = Inches(7.85)
    spec_w = Inches(4.683)
    draw_card(s3, spec_x, bot_y, spec_w, Inches(3.65), bg_color=CARD_BG, border_color=BORDER_CYAN)

    tb_spec = s3.shapes.add_textbox(spec_x + Inches(0.25), bot_y + Inches(0.2), spec_w - Inches(0.5), Inches(3.25))
    tf_spec = tb_spec.text_frame
    tf_spec.word_wrap = True

    p = tf_spec.paragraphs[0]
    p.text = "¿QUÉ COMPRUEBA EL CLIENTE EN ESTA PRUEBA?"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    specs = [
        ("Consulta Real del Comprador", "«¿Cuál es el producto más vendido?» por voz nativa o texto."),
        ("Procesamiento Transparente", "El panel auditable muestra la transformación exacta en las 5 fases lingüísticas."),
        ("Certeza Matemática 98.5%", "El clasificador detecta 'productos_mas_vendidos' con total certidumbre estadística."),
        ("Conexión con Inventario", "Devuelve datos reales de productos almacenados en PostgreSQL."),
        ("Regla Estricta > 0.60", "Si la probabilidad es dudosa, pide aclaración en vez de inventar existencias.")
    ]

    for title, desc in specs:
        p_t = tf_spec.add_paragraph()
        p_t.text = f"• {title}: "
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(9.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE
        p_t.space_before = Pt(4)

        run = p_t.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 4: PILAR 1 - CARMEN (FRONTEND + FASE 1 & 2 LINGÜÍSTICA)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_canvas(s4)
    draw_header(s4, "INGENIERÍA LINGÜÍSTICA RETAIL & EXPERIENCIA DE COMPRA (CARMEN)",
                "PILAR 1: FRONTEND, NORMALIZACIÓN Y TOKENIZACIÓN",
                "Captura quirúrgica de tallas y precios sin pérdida de información para la venta.",
                accent_color=BORDER_CYAN)

    col_w = Inches(5.7)
    card_h = Inches(5.1)
    card_y = Inches(1.8)

    # Tarjeta Izquierda: Frontend y Voz Nativa
    draw_card(s4, Inches(0.8), card_y, col_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_c1 = s4.shapes.add_textbox(Inches(1.05), card_y + Inches(0.2), col_w - Inches(0.5), card_h - Inches(0.4))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True

    p = tf_c1.paragraphs[0]
    p.text = "1. ARQUITECTURA FRONTEND & VOZ NATIVA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    fe_bullets = [
        ("React 18 Concurrente", "Virtual DOM concurrente que actualiza el chat en tiempo real sin congelar la pantalla durante las peticiones asíncronas."),
        ("Voz Nativa (Web Speech API)", "Reconocimiento y síntesis de voz en el navegador con costo cero de infraestructura (sin pagar APIs externas como Whisper)."),
        ("Esfera Reactiva 'AssistantOrb'", "Diseño con CSS3 puro acelerado por GPU: ondas dinámicas que conmutan de reposo a escucha activa sin recargar la interfaz."),
        ("Panel Educativo Integrado", "Permite al usuario y al dueño auditar paso a paso cómo se normaliza y tokeniza su consulta.")
    ]
    for title, desc in fe_bullets:
        p_b = tf_c1.add_paragraph()
        p_b.text = f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_TITLE
        p_b.space_before = Pt(5)

        run = p_b.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Tarjeta Derecha: Cajas de Decisión y Ejemplos Tipo Diapositiva 5
    draw_card(s4, Inches(6.833), card_y, col_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_c2 = s4.shapes.add_textbox(Inches(7.083), card_y + Inches(0.2), col_w - Inches(0.5), Inches(0.4))
    tf_c2 = tb_c2.text_frame
    p = tf_c2.paragraphs[0]
    p.text = "2. FASES 1 & 2: INGENIERÍA LINGÜÍSTICA DE DOMINIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    # Subcaja 1: Normalización Estratégica
    box1_y = card_y + Inches(0.65)
    box1_h = Inches(1.85)
    draw_card(s4, Inches(7.083), box1_y, col_w - Inches(0.5), box1_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_b1 = s4.shapes.add_textbox(Inches(7.2), box1_y + Inches(0.1), col_w - Inches(0.75), box1_h - Inches(0.2))
    tf_b1 = tb_b1.text_frame
    tf_b1.word_wrap = True

    p = tf_b1.paragraphs[0]
    p.text = "FASE 1: NORMALIZACIÓN ESTRATÉGICA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_d = tf_b1.add_paragraph()
    p_d.text = "Decisión: Conservar números, decimales, la 'ñ' y combinaciones de tallas clave."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(2)

    # Mini cajita de ejemplo
    p_ex = tf_b1.add_paragraph()
    p_ex.text = "Ejemplo Retail:  «¿Tienen Jean's Talla-M a 100Bs? 😍»\n──► Salida:  «tienen jeans en talla-m a 100bs» (Conserva 'talla-m' y '100bs')"
    p_ex.font.name = "Consolas"
    p_ex.font.size = Pt(8.5)
    p_ex.font.bold = True
    p_ex.font.color.rgb = TEXT_HILITE
    p_ex.space_before = Pt(4)

    # Subcaja 2: Tokenización por Expresiones Regulares
    box2_y = box1_y + box1_h + Inches(0.15)
    box2_h = Inches(2.25)
    draw_card(s4, Inches(7.083), box2_y, col_w - Inches(0.5), box2_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_b2 = s4.shapes.add_textbox(Inches(7.2), box2_y + Inches(0.1), col_w - Inches(0.75), box2_h - Inches(0.2))
    tf_b2 = tb_b2.text_frame
    tf_b2.word_wrap = True

    p = tf_b2.paragraphs[0]
    p.text = "FASE 2: TOKENIZACIÓN POR REGEX RETAIL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_d2 = tf_b2.add_paragraph()
    p_d2.text = "Decisión: Expresión regular propia frente a split() genérico para aislar magnitudes."
    p_d2.font.name = "Segoe UI"
    p_d2.font.size = Pt(9)
    p_d2.font.color.rgb = TEXT_BODY
    p_d2.space_before = Pt(2)

    p_ex2 = tf_b2.add_paragraph()
    p_ex2.text = "Ejemplo Retail:  «100bs en talla-m»\n──► Tokens:  ['100', 'bs', 'en', 'talla', 'm']\n──► 's/m' se preserva como token único: ['s/m']"
    p_ex2.font.name = "Consolas"
    p_ex2.font.size = Pt(8.5)
    p_ex2.font.bold = True
    p_ex2.font.color.rgb = TEXT_GREEN
    p_ex2.space_before = Pt(4)

    p_imp = tf_b2.add_paragraph()
    p_imp.text = "Impacto Comercial: Permite extraer de inmediato precio y talla para consultar el inventario sin errores tipográficos."
    p_imp.font.name = "Segoe UI"
    p_imp.font.size = Pt(8.5)
    p_imp.font.color.rgb = TEXT_MUTED
    p_imp.space_before = Pt(3)

    # =========================================================================
    # SLIDE 5: PILAR 2 - FERNANDO (STOP WORDS & LEMATIZACIÓN)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_canvas(s5)
    draw_header(s5, "DEPURACIÓN SEMÁNTICA DE ALTA PRECISIÓN (FERNANDO)",
                "PILAR 2: STOP WORDS DE NEGOCIO Y LEMATIZACIÓN",
                "El salto cuantitativo de +8.5 puntos en F1 macro y auditoría transparente para la gerencia.",
                accent_color=BORDER_EMERALD)

    # Lado Izquierdo: Gráfico Experimental F1 Real (image5.png)
    left_sw_w = Inches(5.8)
    draw_card(s5, Inches(0.8), Inches(1.8), left_sw_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER_MUTED)
    if os.path.exists(img_f1):
        s5.shapes.add_picture(img_f1, Inches(0.95), Inches(2.0), width=left_sw_w - Inches(0.3))

    tb_cv = s5.shapes.add_textbox(Inches(1.05), Inches(4.35), left_sw_w - Inches(0.5), Inches(2.3))
    tf_cv = tb_cv.text_frame
    tf_cv.word_wrap = True
    p = tf_cv.paragraphs[0]
    p.text = "EVIDENCIA EXPERIMENTAL (VALIDACIÓN CRUZADA 5-FOLD):"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    f1_stats = [
        "Stop words genéricas de spaCy: 0.756 F1 Macro.",
        "Stop words calibradas al retail: 0.841 F1 Macro (+8.5 puntos de ganancia).",
        "Lema (0.841) vs Stem (0.844): Empate técnico dentro del desvío.",
        "Decisión por Interpretabilidad: Se elige Lematización para que la gerencia vea palabras reales en el frontend."
    ]
    for s in f1_stats:
        p_s = tf_cv.add_paragraph()
        p_s.text = "• " + s
        p_s.font.name = "Segoe UI"
        p_s.font.size = Pt(9.5)
        p_s.font.color.rgb = TEXT_BODY
        p_s.space_before = Pt(3)

    # Lado Derecho: Cajas Estilo Diapositiva 5
    right_sw_x = Inches(6.85)
    right_sw_w = Inches(5.683)
    draw_card(s5, right_sw_x, Inches(1.8), right_sw_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER_MUTED)

    tb_sw_r = s5.shapes.add_textbox(right_sw_x + Inches(0.25), Inches(1.95), right_sw_w - Inches(0.5), Inches(0.4))
    tf_sw_r = tb_sw_r.text_frame
    p = tf_sw_r.paragraphs[0]
    p.text = "DECISIONES ESTRATÉGICAS DE VOCABULARIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    # Caja Stop Words de Negocio
    csw_y = Inches(2.45)
    csw_h = Inches(2.05)
    draw_card(s5, right_sw_x + Inches(0.2), csw_y, right_sw_w - Inches(0.4), csw_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_csw = s5.shapes.add_textbox(right_sw_x + Inches(0.3), csw_y + Inches(0.1), right_sw_w - Inches(0.6), csw_h - Inches(0.2))
    tf_csw = tb_csw.text_frame
    tf_csw.word_wrap = True

    p = tf_csw.paragraphs[0]
    p.text = "FASE 3: STOP WORDS PERSONALIZADAS AL NEGOCIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    p_d = tf_csw.add_paragraph()
    p_d.text = "spaCy por defecto borra 'sin', 'no', 'cuánto', 'hay' y 'tienen'.\nEn un negocio, si borras 'sin', arruinas la consulta."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(2)

    p_ex = tf_csw.add_paragraph()
    p_ex.text = "Caso Real:  «¿Tienen poleras sin stock?»\n──► Si eliminas 'sin' ──► El bot vende ropa que NO existe en depósito.\n──► Decisión: Retener 35 palabras vitales y filtrar muletillas ('porfa', 'oye')."
    p_ex.font.name = "Consolas"
    p_ex.font.size = Pt(8.5)
    p_ex.font.bold = True
    p_ex.font.color.rgb = TEXT_AMBER
    p_ex.space_before = Pt(3)

    # Caja Lematización vs Stemming
    clem_y = csw_y + csw_h + Inches(0.15)
    clem_h = Inches(2.05)
    draw_card(s5, right_sw_x + Inches(0.2), clem_y, right_sw_w - Inches(0.4), clem_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_clem = s5.shapes.add_textbox(right_sw_x + Inches(0.3), clem_y + Inches(0.1), right_sw_w - Inches(0.6), clem_h - Inches(0.2))
    tf_clem = tb_clem.text_frame
    tf_clem.word_wrap = True

    p = tf_clem.paragraphs[0]
    p.text = "FASE 4: LEMATIZACIÓN FRENTE A STEMMING"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    p_d2 = tf_clem.add_paragraph()
    p_d2.text = "Decisión: Se prioriza Lematización por Interpretabilidad Comercial."
    p_d2.font.name = "Segoe UI"
    p_d2.font.size = Pt(9)
    p_d2.font.color.rgb = TEXT_BODY
    p_d2.space_before = Pt(2)

    p_ex2 = tf_clem.add_paragraph()
    p_ex2.text = "Stemming:  'compr-', 'recomiend-'  (Raíces truncadas inauditales)\nLematización:  'comprar', 'recomendar'  (Palabras reales en el frontend)\n──► Permite auditoría visual en vivo para el dueño de la tienda."
    p_ex2.font.name = "Consolas"
    p_ex2.font.size = Pt(8.5)
    p_ex2.font.bold = True
    p_ex2.font.color.rgb = TEXT_HILITE
    p_ex2.space_before = Pt(3)

    # =========================================================================
    # SLIDE 6: PILAR 3 - RAMIRO (N-GRAMAS, TF-IDF Y PERSISTENCIA)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_canvas(s6)
    draw_header(s6, "CAPTURA DE CONTEXTO & PERSISTENCIA EN TIEMPO REAL (RAMIRO)",
                "PILAR 3: N-GRAMAS, VECTORIZACIÓN Y ARQUITECTURA DE DATOS",
                "Captura de frases compuestas de compra y conexión directa a PostgreSQL sin servidores costosos.",
                accent_color=BORDER_CYAN)

    # Columna Izquierda: N-Gramas y TF-IDF (Tipo Diapositiva 5/7)
    draw_card(s6, Inches(0.8), Inches(1.8), col_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_r1 = s6.shapes.add_textbox(Inches(1.05), Inches(2.0), col_w - Inches(0.5), Inches(0.4))
    tf_r1 = tb_r1.text_frame
    p = tf_r1.paragraphs[0]
    p.text = "1. N-GRAMAS (1, 2) Y TF-IDF SUBLINEAL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    # Subcaja Bigramas
    cbg_y = Inches(2.45)
    cbg_h = Inches(2.05)
    draw_card(s6, Inches(1.05), cbg_y, col_w - Inches(0.5), cbg_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cbg = s6.shapes.add_textbox(Inches(1.15), cbg_y + Inches(0.1), col_w - Inches(0.7), cbg_h - Inches(0.2))
    tf_cbg = tb_cbg.text_frame
    tf_cbg.word_wrap = True

    p = tf_cbg.paragraphs[0]
    p.text = "EL PODER DE LOS BIGRAMAS EN VENTAS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_d = tf_cbg.add_paragraph()
    p_d.text = "Unigrama aislado: «stock» es ambiguo (no indica intención)."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(2)

    p_ex = tf_cbg.add_paragraph()
    p_ex.text = "Bigramas Clave:  «sin stock», «talla m», «más vendido»\n──► ngram_range(1, 2) captura la intención compuesta de compra\n──► Resuelve dependencias críticas sin perder sentido comercial."
    p_ex.font.name = "Consolas"
    p_ex.font.size = Pt(8.5)
    p_ex.font.bold = True
    p_ex.font.color.rgb = TEXT_GREEN
    p_ex.space_before = Pt(3)

    # Subcaja TF-IDF
    ctf_y = cbg_y + cbg_h + Inches(0.15)
    ctf_h = Inches(2.05)
    draw_card(s6, Inches(1.05), ctf_y, col_w - Inches(0.5), ctf_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_ctf = s6.shapes.add_textbox(Inches(1.15), ctf_y + Inches(0.1), col_w - Inches(0.7), ctf_h - Inches(0.2))
    tf_ctf = tb_ctf.text_frame
    tf_ctf.word_wrap = True

    p = tf_ctf.paragraphs[0]
    p.text = "TF-IDF SUBLINEAL & EFICIENCIA EN CPU"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    p_d2 = tf_ctf.add_paragraph()
    p_d2.text = "sublinear_tf=True: Amortigua términos hiperfrecuentes como 'tienen' (presente en 10 clases), permitiendo resaltar la necesidad real del cliente."
    p_d2.font.name = "Segoe UI"
    p_d2.font.size = Pt(9)
    p_d2.font.color.rgb = TEXT_BODY
    p_d2.space_before = Pt(2)

    p_ex2 = tf_ctf.add_paragraph()
    p_ex2.text = "Inferencia < 5ms en CPU ordinaria.\n──► Cero requerimiento de costosos servidores GPU de miles de dólares."
    p_ex2.font.name = "Consolas"
    p_ex2.font.size = Pt(8.5)
    p_ex2.font.bold = True
    p_ex2.font.color.rgb = TEXT_AMBER
    p_ex2.space_before = Pt(4)

    # Columna Derecha: FastAPI + PostgreSQL + Tests
    draw_card(s6, Inches(6.833), Inches(1.8), col_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_r2 = s6.shapes.add_textbox(Inches(7.083), Inches(2.0), col_w - Inches(0.5), card_h - Inches(0.4))
    tf_r2 = tb_r2.text_frame
    tf_r2.word_wrap = True

    p = tf_r2.paragraphs[0]
    p.text = "2. FASTAPI, POSTGRESQL Y 136 PRUEBAS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    api_points = [
        ("Backend Asíncrono en FastAPI", "Alta concurrencia con validación estricta Pydantic y documentación viva en /docs."),
        ("Base de Datos en PostgreSQL 16", "Poblada con catálogo real de Amazon Fashion (8.000 prendas y 15.000 transacciones simuladas) para responder existencias y precios reales."),
        ("Blindaje de Entradas HTTP", "Bloqueo inmediato de cargas inválidas (HTTP 422 para consultas vacías o mayores a 500 caracteres, HTTP 400 para formatos erróneos)."),
        ("136 Pruebas Automatizadas (pytest)", "Cobertura total del pipeline y endpoints de inventario. Garantiza estabilidad ininterrumpida incluso en días de liquidación o Black Friday.")
    ]

    for title, desc in api_points:
        p_b = tf_r2.add_paragraph()
        p_b.text = f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_TITLE
        p_b.space_before = Pt(6)

        run = p_b.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 7: PILAR 4 - JORGE (MODELO, CERO ALUCINACIONES Y OOD)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_canvas(s7)
    draw_header(s7, "MOTOR ANALÍTICO & FIABILIDAD DE PRODUCCIÓN (JORGE)",
                "PILAR 4: MODELO DE CLASIFICACIÓN Y CERO ALUCINACIONES",
                "Regresión Logística superior, umbral estricto de certeza 0.60 y detector de consultas ajenas.",
                accent_color=TEXT_AMBER)

    # Lado Izquierdo: Matriz de Confusión Real (image6.png)
    cm_w = Inches(5.5)
    draw_card(s7, Inches(0.8), Inches(1.8), cm_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER_MUTED)
    if os.path.exists(img_conf):
        s7.shapes.add_picture(img_conf, Inches(0.95), Inches(1.95), width=cm_w - Inches(0.3))

    tb_cm_txt = s7.shapes.add_textbox(Inches(1.05), Inches(6.25), cm_w - Inches(0.5), Inches(0.55))
    tf_cm_txt = tb_cm_txt.text_frame
    p = tf_cm_txt.paragraphs[0]
    p.text = "Matriz de Confusión: 81.7% Exactitud / F1 0.818 en Test (84.1% CV)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    # Lado Derecho: Cajas Estilo Diapositiva 5
    right_m_x = Inches(6.65)
    right_m_w = Inches(5.883)
    draw_card(s7, right_m_x, Inches(1.8), right_m_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER_MUTED)

    tb_m = s7.shapes.add_textbox(right_m_x + Inches(0.25), Inches(1.95), right_m_w - Inches(0.5), Inches(0.4))
    tf_m = tb_m.text_frame
    p = tf_m.paragraphs[0]
    p.text = "BLINDAJE DE NEGOCIO & EVALUACIÓN"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    # Caja 1: Regresión Logística
    cm1_y = Inches(2.45)
    cm1_h = Inches(1.3)
    draw_card(s7, right_m_x + Inches(0.2), cm1_y, right_m_w - Inches(0.4), cm1_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cm1 = s7.shapes.add_textbox(right_m_x + Inches(0.3), cm1_y + Inches(0.08), right_m_w - Inches(0.6), cm1_h - Inches(0.16))
    tf_cm1 = tb_cm1.text_frame
    tf_cm1.word_wrap = True

    p = tf_cm1.paragraphs[0]
    p.text = "1. REGRESIÓN LOGÍSTICA (SUPERIOR A NAIVE BAYES)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    p_d = tf_cm1.add_paragraph()
    p_d.text = "Supera a Naive Bayes (77.7% / 0.801) con 81.7% exactitud.\nManeja matrices dispersas TF-IDF y entrega probabilidades continuas reales."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(8.5)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(2)

    # Caja 2: Umbral 0.60
    cm2_y = cm1_y + cm1_h + Inches(0.12)
    cm2_h = Inches(1.35)
    draw_card(s7, right_m_x + Inches(0.2), cm2_y, right_m_w - Inches(0.4), cm2_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cm2 = s7.shapes.add_textbox(right_m_x + Inches(0.3), cm2_y + Inches(0.08), right_m_w - Inches(0.6), cm2_h - Inches(0.16))
    tf_cm2 = tb_cm2.text_frame
    tf_cm2.word_wrap = True

    p = tf_cm2.paragraphs[0]
    p.text = "2. REGLA ESTRICTA DE PRODUCCIÓN: UMBRAL 0.60"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    p_d = tf_cm2.add_paragraph()
    p_d.text = "Si Confianza < 0.60 ──► Dispara fallback: «No entendí con certeza, ¿podrías reformular?»\n──► CERO ALUCINACIONES: Jamás inventa stock ni compromete precios."
    p_d.font.name = "Consolas"
    p_d.font.size = Pt(8.5)
    p_d.font.bold = True
    p_d.font.color.rgb = TEXT_GREEN
    p_d.space_before = Pt(2)

    # Caja 3: Detector OOD
    cm3_y = cm2_y + cm2_h + Inches(0.12)
    cm3_h = Inches(1.45)
    draw_card(s7, right_m_x + Inches(0.2), cm3_y, right_m_w - Inches(0.4), cm3_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cm3 = s7.shapes.add_textbox(right_m_x + Inches(0.3), cm3_y + Inches(0.08), right_m_w - Inches(0.6), cm3_h - Inches(0.16))
    tf_cm3 = tb_cm3.text_frame
    tf_cm3.word_wrap = True

    p = tf_cm3.paragraphs[0]
    p.text = "3. DETECTOR FUERA DE DOMINIO (OOD): 84% RECHAZO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_AMBER

    p_d = tf_cm3.add_paragraph()
    p_d.text = "Calibrado con 25.538 consultas reales (Amazon MASSIVE y Bitext).\nRechaza el 84% de preguntas ajenas a ropa (cocina, fútbol, política), manteniendo al asistente 100% concentrado en vender prendas."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(8.5)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(2)

    # =========================================================================
    # SLIDE 8: RETORNO DE INVERSIÓN (ROI) Y CIERRE COMERCIAL
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_canvas(s8)
    draw_header(s8, "VIABILIDAD ECONÓMICA & CIERRE DE NEGOCIO",
                "RETORNO DE INVERSIÓN (ROI) Y DESPLIEGUE INMEDIATO",
                "Un activo tecnológico rentable, escalable y listo para operar desde el primer minuto.",
                accent_color=BORDER_EMERALD)

    card_roi_w = Inches(3.7)
    card_roi_gap = Inches(0.3)
    card_roi_y = Inches(1.8)
    card_roi_h = Inches(3.4)

    roi_items = [
        ("Reducción de Costos: 75%", 
         "Automatiza más de 8 de cada 10 consultas repetitivas de chat sin necesidad de contratar operadores para turnos nocturnos o fines de semana.", BORDER_EMERALD),
        ("Cero Facturas de Tokens", 
         "A diferencia de soluciones atadas a OpenAI o Google Cloud que cobran por palabra, nuestro pipeline corre en infraestructura propia con costo recurrente cero.", BORDER_CYAN),
        ("Despliegue con 1 Comando", 
         "Arquitectura completamente dockerizada (docker compose up --build). Frontend, API FastAPI y base de datos PostgreSQL listos para operar en minutos.", TEXT_HILITE)
    ]

    for i, (title, desc, accent) in enumerate(roi_items):
        cx = Inches(0.8) + i * (card_roi_w + card_roi_gap)
        draw_card(s8, cx, card_roi_y, card_roi_w, card_roi_h, bg_color=CARD_BG, border_color=accent, line_width=1.2)

        tb = s8.shapes.add_textbox(cx + Inches(0.22), card_roi_y + Inches(0.25), card_roi_w - Inches(0.44), card_roi_h - Inches(0.5))
        tf_r = tb.text_frame
        tf_r.word_wrap = True

        p_t = tf_r.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE

        p_d = tf_r.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(12)

    # Banner Comercial de Cierre
    draw_card(s8, Inches(0.8), Inches(5.45), Inches(11.733), Inches(1.45), bg_color=CARD_BG, border_color=BORDER_CYAN, line_width=1.2)
    tb_bb = s8.shapes.add_textbox(Inches(1.1), Inches(5.55), Inches(11.133), Inches(1.25))
    tf_bb = tb_bb.text_frame
    tf_bb.word_wrap = True

    p_bb = tf_bb.paragraphs[0]
    p_bb.text = "«Ingeniero: No le ofrecemos código suelto ni un experimento de laboratorio; le entregamos un activo comercial listo para operar, facturar y garantizar la satisfacción de sus clientes con existencias reales y cero alucinaciones.»"
    p_bb.font.name = "Segoe UI"
    p_bb.font.size = Pt(11.5)
    p_bb.font.bold = True
    p_bb.font.color.rgb = TEXT_HILITE

    p_bb2 = tf_bb.add_paragraph()
    p_bb2.text = "Equipo de Ingeniería: Carmen Aranibar · Fernando Calani · Ramiro Gonzales · Jorge Rojas  |  ELEC103 — UAGRM"
    p_bb2.font.name = "Segoe UI"
    p_bb2.font.size = Pt(10)
    p_bb2.font.color.rgb = TEXT_TITLE
    p_bb2.space_before = Pt(6)

    # Guardar en las dos ubicaciones
    out_file1 = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Proyecto_Topicos\Presentacion_VESTIA_8_Diapositivas_Venta.pptx"
    out_file2 = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\Presentacion_VESTIA_8_Diapositivas_Venta.pptx"

    prs.save(out_file1)
    prs.save(out_file2)
    print(f"Presentación guardada exitosamente en:\n1. {out_file1}\n2. {out_file2}")

if __name__ == "__main__":
    build_executive_sales_presentation()
