import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_perfect_8_slides_presentation():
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

    # Paleta de Alto Impacto
    CANVAS_BG = RGBColor(11, 15, 25)        # #0B0F19 Fondo Carbón Obsidiana
    CARD_BG = RGBColor(19, 26, 42)          # #131A2A Tarjeta Primaria
    CARD_BG_SUB = RGBColor(27, 37, 60)      # #1B253C Caja de Énfasis
    BORDER_MUTED = RGBColor(48, 62, 94)     # Borde estándar
    BORDER_CYAN = RGBColor(56, 189, 248)    # Cyan Eléctrico
    BORDER_EMERALD = RGBColor(52, 211, 153) # Verde Esmeralda
    BORDER_ROSE = RGBColor(251, 113, 133)   # Rosa Coral
    BORDER_AMBER = RGBColor(251, 191, 36)   # Ámbar

    TEXT_TITLE = RGBColor(255, 255, 255)    # Blanco Puro
    TEXT_BODY = RGBColor(226, 232, 240)     # Gris Claro
    TEXT_MUTED = RGBColor(160, 174, 192)    # Gris Medio
    TEXT_HILITE = RGBColor(56, 189, 248)    # Cyan
    TEXT_GREEN = RGBColor(52, 211, 153)     # Verde Éxito
    TEXT_AMBER = RGBColor(251, 191, 36)     # Ámbar
    TEXT_ROSE = RGBColor(251, 113, 133)     # Coral

    def set_canvas(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = CANVAS_BG
        bg.line.fill.background()
        return bg

    def draw_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_MUTED, line_width=1.3):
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
        b_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.3))
        tf_b = b_box.text_frame
        tf_b.word_wrap = True
        tf_b.margin_left = tf_b.margin_top = tf_b.margin_right = tf_b.margin_bottom = 0
        p_b = tf_b.paragraphs[0]
        p_b.text = badge_text.upper()
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(11)
        p_b.font.bold = True
        p_b.font.color.rgb = accent_color

        t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.66), Inches(11.733), Inches(0.58))
        tf_t = t_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(23)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE

        s_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.25), Inches(11.733), Inches(0.42))
        tf_s = s_box.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = subtitle_text
        p_s.font.name = "Segoe UI"
        p_s.font.size = Pt(12.5)
        p_s.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 1: PORTADA OFICIAL (SIN VESTIA)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_canvas(s1)

    if os.path.exists(logo_uagrm):
        s1.shapes.add_picture(logo_uagrm, Inches(0.8), Inches(0.55), height=Inches(1.25))

    ubox = s1.shapes.add_textbox(Inches(2.1), Inches(0.55), Inches(10.4), Inches(1.25))
    tf_u = ubox.text_frame
    tf_u.word_wrap = True
    p1 = tf_u.paragraphs[0]
    p1.text = "UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_BODY

    p2 = tf_u.add_paragraph()
    p2.text = "Facultad de Ingeniería en Ciencias de la Computación y Telecomunicaciones"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = TEXT_MUTED

    p3 = tf_u.add_paragraph()
    p3.text = "ELEC103 — Tópicos Avanzados de Programación  ·  Docente: MSc. Ing. Kawaida Villegas Kenji"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(11.5)
    p3.font.bold = True
    p3.font.color.rgb = TEXT_HILITE
    p3.space_before = Pt(3)

    hero_h = Inches(1.85)
    draw_card(s1, Inches(0.8), Inches(2.0), Inches(11.733), hero_h, bg_color=CARD_BG, border_color=BORDER_CYAN, line_width=1.6)
    th_box = s1.shapes.add_textbox(Inches(1.1), Inches(2.12), Inches(11.133), Inches(1.6))
    tf_th = th_box.text_frame
    tf_th.word_wrap = True

    p = tf_th.paragraphs[0]
    p.text = "ASISTENTE VIRTUAL INTELIGENTE PARA TIENDAS DE ROPA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_s = tf_th.add_paragraph()
    p_s.text = "Pipeline Especializado de NLP, Adaptación al Dominio Retail, Verificación de Inventario en Tiempo Real y Comparación de Modelos"
    p_s.font.name = "Segoe UI"
    p_s.font.size = Pt(13.5)
    p_s.font.bold = True
    p_s.font.color.rgb = TEXT_GREEN
    p_s.space_before = Pt(5)

    p_s2 = tf_th.add_paragraph()
    p_s2.text = "Atención fluida por texto o voz nativa · Consultas en milisegundos a PostgreSQL · Cero costos de APIs externas por token."
    p_s2.font.name = "Segoe UI"
    p_s2.font.size = Pt(12)
    p_s2.font.color.rgb = TEXT_BODY
    p_s2.space_before = Pt(5)

    team_data = [
        ("Carmen Aranibar", "FASE 1 & 2 + FRONTEND", "• React 18 · Voz Web Speech\n• Normalización y Tokenización Regex\n• Extracción de Entidades"),
        ("Fernando Calani", "FASE 3 & 4 — SEMÁNTICA", "• Stop Words de Negocio (+8.5% F1)\n• Lematización spaCy Transparente\n• Auditoría Visual en Frontend"),
        ("Ramiro Gonzales", "FASE 5 — CONTEXTO & API", "• Bigramas N-Gramas de Venta\n• TF-IDF Sublineal (< 5ms CPU)\n• FastAPI, PostgreSQL y 136 Tests"),
        ("Jorge Rojas", "FASE 6 — MODELO & FIABILIDAD", "• Regresión Logística (81.7% Test)\n• Regla Estricta Umbral 0.60\n• Detector OOD Fuera de Dominio (84%)")
    ]
    card_w = Inches(2.76)
    gap = Inches(0.23)
    start_x = Inches(0.8)
    team_y = Inches(4.1)
    team_h = Inches(2.7)

    for i, (name, role_badge, desc) in enumerate(team_data):
        cx = start_x + i * (card_w + gap)
        draw_card(s1, cx, team_y, card_w, team_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

        tb = s1.shapes.add_textbox(cx + Inches(0.18), team_y + Inches(0.18), card_w - Inches(0.36), team_h - Inches(0.36))
        tf = tb.text_frame
        tf.word_wrap = True

        p_r = tf.paragraphs[0]
        p_r.text = role_badge
        p_r.font.name = "Segoe UI"
        p_r.font.size = Pt(10)
        p_r.font.bold = True
        p_r.font.color.rgb = TEXT_HILITE

        p_n = tf.add_paragraph()
        p_n.text = name
        p_n.font.name = "Segoe UI"
        p_n.font.size = Pt(14)
        p_n.font.bold = True
        p_n.font.color.rgb = TEXT_TITLE
        p_n.space_before = Pt(4)

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_BODY
        p_d.space_before = Pt(8)

    f_box = s1.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(11.7), Inches(0.35))
    tf_f = f_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "Gestión 2 - 2026  ·  Santa Cruz de la Sierra, Bolivia"
    p_f.font.name = "Segoe UI"
    p_f.font.size = Pt(10)
    p_f.font.color.rgb = RGBColor(130, 148, 175)

    # =========================================================================
    # SLIDE 2: EL PROBLEMA
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_canvas(s2)
    draw_header(s2, "DIAGNÓSTICO DEL MERCADO TEXTIL",
                "EL CUELLO DE BOTELLA DEL COMERCIO MINORISTA",
                "Por qué las tiendas de moda pierden más del 60% de sus ventas en canales digitales.",
                accent_color=TEXT_ROSE)

    left_w = Inches(5.6)
    left_h = Inches(1.58)
    gap_y = Inches(0.18)
    start_y = Inches(1.8)

    pains = [
        ("Saturación en el Mostrador",
         "El 70% de las consultas son repetitivas (tallas, existencias, precios, envíos). Vendedores ocupados respondiendo WhatsApp pierden cierres de venta presenciales en mostrador."),
        ("Fuga Crítica por Espera",
         "En comercio electrónico, esperar 5 minutos es perder la venta: el cliente compra en otra pestaña. Se requiere atención inmediata 24/7 sin descanso ni demoras."),
        ("El Fracaso de Soluciones Actuales",
         "Los bots de botones rígidos aburren al cliente; las IAs genéricas son lentas, cobran suscripciones por token y alucinan inventando prendas que están agotadas.")
    ]

    for i, (p_title, p_body) in enumerate(pains):
        cur_y = start_y + i * (left_h + gap_y)
        draw_card(s2, Inches(0.8), cur_y, left_w, left_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

        ind = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), cur_y, Inches(0.12), left_h)
        ind.fill.solid()
        ind.fill.fore_color.rgb = TEXT_ROSE
        ind.line.fill.background()

        tb = s2.shapes.add_textbox(Inches(1.1), cur_y + Inches(0.15), left_w - Inches(0.4), left_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = f"0{i+1}.  {p_title}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(15.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_TITLE

        p_b = tf.add_paragraph()
        p_b.text = p_body
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(12.5)
        p_b.font.color.rgb = TEXT_BODY
        p_b.space_before = Pt(5)

    # Lado Derecho: Histograma + Explicación Grande
    right_x = Inches(6.65)
    right_w = Inches(5.883)
    right_h = Inches(5.1)
    draw_card(s2, right_x, start_y, right_w, right_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

    if os.path.exists(img_hist):
        s2.shapes.add_picture(img_hist, right_x + Inches(0.2), start_y + Inches(0.15), width=right_w - Inches(0.4))

    tb_eda = s2.shapes.add_textbox(right_x + Inches(0.3), start_y + Inches(2.85), right_w - Inches(0.6), Inches(2.15))
    tf_eda = tb_eda.text_frame
    tf_eda.word_wrap = True

    p = tf_eda.paragraphs[0]
    p.text = "EVIDENCIA TÉCNICA DEL DATASET (ANÁLISIS EXPLORATORIO)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_AMBER

    eda_points = [
        "Frases cortas y coloquiales: Mediana de 8 palabras por consulta (rango de 2 a 16 palabras).",
        "Ambigüedad léxica extrema: La palabra «tienen» aparece en 10 intenciones distintas y distorsiona clasificadores genéricos.",
        "Conclusión comercial: Procesadores de texto estándar fallan. Se requiere un pipeline adaptado quirúrgicamente al retail textil."
    ]
    for pt in eda_points:
        p_pt = tf_eda.add_paragraph()
        p_pt.text = "• " + pt
        p_pt.font.name = "Segoe UI"
        p_pt.font.size = Pt(12.5)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(8)

    # =========================================================================
    # SLIDE 3: PILAR 1 - CARMEN (FRONTEND + NORMALIZACIÓN & TOKENIZACIÓN)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_canvas(s3)
    draw_header(s3, "FASE 1 & 2 DEL PIPELINE + EXPERIENCIA DE USUARIO (CARMEN)",
                "PILAR 1: FRONTEND, NORMALIZACIÓN Y TOKENIZACIÓN",
                "Captura quirúrgica de tallas y precios sin pérdida de datos + Interfaz reactiva por voz.",
                accent_color=BORDER_CYAN)

    col_w = Inches(5.7)
    card_h = Inches(5.2)
    card_y = Inches(1.8)

    draw_card(s3, Inches(0.8), card_y, col_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_c1 = s3.shapes.add_textbox(Inches(1.05), card_y + Inches(0.25), col_w - Inches(0.5), card_h - Inches(0.5))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True

    p = tf_c1.paragraphs[0]
    p.text = "1. ARQUITECTURA FRONTEND & VOZ NATIVA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    fe_bullets = [
        ("React 18 Concurrente", "Virtual DOM concurrente que actualiza el chat en tiempo real sin congelar la pantalla durante las peticiones asíncronas de inventario."),
        ("Voz Nativa (Web Speech API)", "Reconocimiento y síntesis de voz directo en el navegador con costo cero de infraestructura (sin pagar APIs externas como Whisper)."),
        ("Esfera Reactiva 'AssistantOrb'", "Diseño CSS3 puro acelerado por GPU: ondas dinámicas que conmutan de reposo a escucha activa sin librerías pesadas."),
        ("Principio DRY (Don't Repeat Yourself)", "Backend y Frontend consumen la misma lógica centralizada en TextPreprocessor. Cero duplicación de código en producción.")
    ]
    for title, desc in fe_bullets:
        p_b = tf_c1.add_paragraph()
        p_b.text = f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(13)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_TITLE
        p_b.space_before = Pt(14)

        run = p_b.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_BODY

    draw_card(s3, Inches(6.833), card_y, col_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_c2 = s3.shapes.add_textbox(Inches(7.083), card_y + Inches(0.2), col_w - Inches(0.5), Inches(0.4))
    tf_c2 = tb_c2.text_frame
    p = tf_c2.paragraphs[0]
    p.text = "2. INGENIERÍA LINGÜÍSTICA DE DOMINIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    box1_y = card_y + Inches(0.68)
    box1_h = Inches(2.12)
    draw_card(s3, Inches(7.083), box1_y, col_w - Inches(0.5), box1_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_b1 = s3.shapes.add_textbox(Inches(7.25), box1_y + Inches(0.12), col_w - Inches(0.8), box1_h - Inches(0.24))
    tf_b1 = tb_b1.text_frame
    tf_b1.word_wrap = True

    p = tf_b1.paragraphs[0]
    p.text = "FASE 1: NORMALIZACIÓN ESTRATÉGICA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_d = tf_b1.add_paragraph()
    p_d.text = "Decisión: Conservar números, decimales, la 'ñ' y combinaciones de tallas clave."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(12)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(4)

    p_ex = tf_b1.add_paragraph()
    p_ex.text = "Entrada:  «¿Tienen Jean's Talla-M a 100Bs? 😍»\n──► Salida: «tienen jeans en talla-m a 100bs»\n──► Conserva 'talla-m' y '100bs' sin mutilar atributos críticos."
    p_ex.font.name = "Consolas"
    p_ex.font.size = Pt(11.5)
    p_ex.font.bold = True
    p_ex.font.color.rgb = TEXT_HILITE
    p_ex.space_before = Pt(6)

    box2_y = box1_y + box1_h + Inches(0.18)
    box2_h = Inches(2.12)
    draw_card(s3, Inches(7.083), box2_y, col_w - Inches(0.5), box2_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_b2 = s3.shapes.add_textbox(Inches(7.25), box2_y + Inches(0.12), col_w - Inches(0.8), box2_h - Inches(0.24))
    tf_b2 = tb_b2.text_frame
    tf_b2.word_wrap = True

    p = tf_b2.paragraphs[0]
    p.text = "FASE 2: TOKENIZACIÓN POR REGEX RETAIL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_d2 = tf_b2.add_paragraph()
    p_d2.text = "Decisión: Expresión regular propia frente a split() genérico para aislar magnitudes."
    p_d2.font.name = "Segoe UI"
    p_d2.font.size = Pt(12)
    p_d2.font.color.rgb = TEXT_BODY
    p_d2.space_before = Pt(4)

    p_ex2 = tf_b2.add_paragraph()
    p_ex2.text = "Entrada:  «100bs en talla-m»\n──► Tokens: ['100', 'bs', 'en', 'talla', 'm']  |  's/m' ──► ['s/m']\n──► Impacto: Extrae precio y talla para consultar existencias reales."
    p_ex2.font.name = "Consolas"
    p_ex2.font.size = Pt(11.5)
    p_ex2.font.bold = True
    p_ex2.font.color.rgb = TEXT_GREEN
    p_ex2.space_before = Pt(6)

    # =========================================================================
    # SLIDE 4: PILAR 2 - FERNANDO (STOP WORDS & LEMATIZACIÓN)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_canvas(s4)
    draw_header(s4, "FASE 3 & 4 DEL PIPELINE — INTELIGENCIA SEMÁNTICA (FERNANDO)",
                "PILAR 2: STOP WORDS DE NEGOCIO Y LEMATIZACIÓN",
                "El salto cuantitativo de +8.5 puntos en F1 macro y auditoría transparente para la gerencia.",
                accent_color=BORDER_EMERALD)

    left_sw_w = Inches(5.8)
    draw_card(s4, Inches(0.8), Inches(1.8), left_sw_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    if os.path.exists(img_f1):
        s4.shapes.add_picture(img_f1, Inches(0.95), Inches(1.95), width=left_sw_w - Inches(0.3))

    tb_cv = s4.shapes.add_textbox(Inches(1.05), Inches(4.15), left_sw_w - Inches(0.5), Inches(2.7))
    tf_cv = tb_cv.text_frame
    tf_cv.word_wrap = True
    p = tf_cv.paragraphs[0]
    p.text = "EVIDENCIA EXPERIMENTAL (VALIDACIÓN CRUZADA 5-FOLD):"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    f1_stats = [
        "Stop words genéricas de spaCy: 0.756 F1 Macro.",
        "Stop words calibradas al retail: 0.841 F1 Macro (+8.5 puntos de ganancia).",
        "Lema (0.841) vs Stem (0.844): Empate técnico dentro del margen de error.",
        "Decisión por Interpretabilidad: Se elige Lematización para que la gerencia vea palabras reales en la interfaz."
    ]
    for s in f1_stats:
        p_s = tf_cv.add_paragraph()
        p_s.text = "• " + s
        p_s.font.name = "Segoe UI"
        p_s.font.size = Pt(12)
        p_s.font.color.rgb = TEXT_BODY
        p_s.space_before = Pt(6)

    right_sw_x = Inches(6.85)
    right_sw_w = Inches(5.683)
    draw_card(s4, right_sw_x, Inches(1.8), right_sw_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

    tb_sw_r = s4.shapes.add_textbox(right_sw_x + Inches(0.25), Inches(1.95), right_sw_w - Inches(0.5), Inches(0.4))
    tf_sw_r = tb_sw_r.text_frame
    p = tf_sw_r.paragraphs[0]
    p.text = "DECISIONES ESTRATÉGICAS DE VOCABULARIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    csw_y = Inches(2.45)
    csw_h = Inches(2.15)
    draw_card(s4, right_sw_x + Inches(0.2), csw_y, right_sw_w - Inches(0.4), csw_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_csw = s4.shapes.add_textbox(right_sw_x + Inches(0.35), csw_y + Inches(0.12), right_sw_w - Inches(0.7), csw_h - Inches(0.24))
    tf_csw = tb_csw.text_frame
    tf_csw.word_wrap = True

    p = tf_csw.paragraphs[0]
    p.text = "FASE 3: STOP WORDS PERSONALIZADAS AL NEGOCIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    p_d = tf_csw.add_paragraph()
    p_d.text = "spaCy por defecto borra 'sin', 'no', 'cuánto', 'hay' y 'tienen'. En una tienda de ropa esto es letal."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(12)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(4)

    p_ex = tf_csw.add_paragraph()
    p_ex.text = "Caso Real:  «¿Tienen poleras sin stock?»\n──► Si eliminas 'sin' ──► El bot cree que HAY stock y vende lo que no existe.\n──► Decisión: Retener 35 palabras vitales y filtrar muletillas ('porfa', 'oye')."
    p_ex.font.name = "Consolas"
    p_ex.font.size = Pt(11)
    p_ex.font.bold = True
    p_ex.font.color.rgb = TEXT_AMBER
    p_ex.space_before = Pt(6)

    clem_y = csw_y + csw_h + Inches(0.18)
    clem_h = Inches(2.15)
    draw_card(s4, right_sw_x + Inches(0.2), clem_y, right_sw_w - Inches(0.4), clem_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_clem = s4.shapes.add_textbox(right_sw_x + Inches(0.35), clem_y + Inches(0.12), right_sw_w - Inches(0.7), clem_h - Inches(0.24))
    tf_clem = tb_clem.text_frame
    tf_clem.word_wrap = True

    p = tf_clem.paragraphs[0]
    p.text = "FASE 4: LEMATIZACIÓN FRENTE A STEMMING"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    p_d2 = tf_clem.add_paragraph()
    p_d2.text = "Decisión: Se prioriza Lematización por Interpretabilidad Comercial."
    p_d2.font.name = "Segoe UI"
    p_d2.font.size = Pt(12)
    p_d2.font.color.rgb = TEXT_BODY
    p_d2.space_before = Pt(4)

    p_ex2 = tf_clem.add_paragraph()
    p_ex2.text = "Stemming:  'compr-', 'recomiend-'  (Raíces truncadas inauditales)\nLematización:  'comprar', 'recomendar'  (Palabras reales en pantalla)\n──► Auditoría visual en vivo para el dueño de la tienda."
    p_ex2.font.name = "Consolas"
    p_ex2.font.size = Pt(11.5)
    p_ex2.font.bold = True
    p_ex2.font.color.rgb = TEXT_HILITE
    p_ex2.space_before = Pt(6)

    # =========================================================================
    # SLIDE 5: PILAR 3 - PARTE 1 (RAMIRO: N-GRAMAS Y TF-IDF SUBLINEAL)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_canvas(s5)
    draw_header(s5, "FASE 5 DEL PIPELINE — CONTEXTO & VECTORIZACIÓN (RAMIRO)",
                "PILAR 3: CAPTURA DE CONTEXTO Y EFICIENCIA EN CPU",
                "Captura de intenciones compuestas de venta y respuesta en <5ms sin costos de GPU.",
                accent_color=BORDER_CYAN)

    col5_w = Inches(5.7)

    draw_card(s5, Inches(0.8), Inches(1.8), col5_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_ng = s5.shapes.add_textbox(Inches(1.05), Inches(2.0), col5_w - Inches(0.5), card_h - Inches(0.4))
    tf_ng = tb_ng.text_frame
    tf_ng.word_wrap = True

    p = tf_ng.paragraphs[0]
    p.text = "1. EL PODER DE LOS BIGRAMAS EN VENTAS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    p_ng1 = tf_ng.add_paragraph()
    p_ng1.text = "• Limitación Crítica del Unigrama:"
    p_ng1.font.name = "Segoe UI"
    p_ng1.font.size = Pt(13)
    p_ng1.font.bold = True
    p_ng1.font.color.rgb = TEXT_TITLE
    p_ng1.space_before = Pt(14)

    p_ng1_b = tf_ng.add_paragraph()
    p_ng1_b.text = "Una palabra aislada como «stock» o «m» es completamente ambigua; no indica si el cliente busca comprar o reportar una prenda agotada."
    p_ng1_b.font.name = "Segoe UI"
    p_ng1_b.font.size = Pt(12)
    p_ng1_b.font.color.rgb = TEXT_BODY
    p_ng1_b.space_before = Pt(3)

    p_ng2 = tf_ng.add_paragraph()
    p_ng2.text = "• Solución por Bigramas `ngram_range=(1, 2)`:"
    p_ng2.font.name = "Segoe UI"
    p_ng2.font.size = Pt(13)
    p_ng2.font.bold = True
    p_ng2.font.color.rgb = TEXT_GREEN
    p_ng2.space_before = Pt(14)

    ng_examples = [
        "«sin stock»    ──► Intención inequívoca de reporte o reclamo.",
        "«talla m»      ──► Especificación directa de compra.",
        "«mas vendido»  ──► Consulta precisa de catálogo comercial."
    ]
    for ex in ng_examples:
        p_ex = tf_ng.add_paragraph()
        p_ex.text = "  ➔ " + ex
        p_ex.font.name = "Consolas"
        p_ex.font.size = Pt(11.5)
        p_ex.font.bold = True
        p_ex.font.color.rgb = TEXT_HILITE
        p_ex.space_before = Pt(6)

    p_ng3 = tf_ng.add_paragraph()
    p_ng3.text = "• Impacto Comercial:"
    p_ng3.font.name = "Segoe UI"
    p_ng3.font.size = Pt(13)
    p_ng3.font.bold = True
    p_ng3.font.color.rgb = TEXT_TITLE
    p_ng3.space_before = Pt(14)

    p_ng3_b = tf_ng.add_paragraph()
    p_ng3_b.text = "Captura dependencias asociativas complejas del lenguaje cotidiano, eliminando falsos positivos y garantizando ventas efectivas."
    p_ng3_b.font.name = "Segoe UI"
    p_ng3_b.font.size = Pt(12)
    p_ng3_b.font.color.rgb = TEXT_BODY
    p_ng3_b.space_before = Pt(3)

    draw_card(s5, Inches(6.833), Inches(1.8), col5_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_tf = s5.shapes.add_textbox(Inches(7.083), Inches(2.0), col5_w - Inches(0.5), card_h - Inches(0.4))
    tf_tf = tb_tf.text_frame
    tf_tf.word_wrap = True

    p = tf_tf.paragraphs[0]
    p.text = "2. TF-IDF SUBLINEAL & EFICIENCIA EN CPU"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    tf_points = [
        ("Amortiguación Logarítmica (`sublinear_tf=True`)", 
         "En el dataset, la palabra «tienen» aparece en el 70% de las consultas en 10 intenciones distintas. La escala sublineal amortigua términos hiper-repetidos para que resalte la necesidad real del cliente."),
        ("Inferencia Ultra Rápida (< 5 milisegundos)", 
         "El pipeline procesa y vectoriza en CPU estándar en milésimas de segundo, respondiendo al cliente de forma instantánea sin demoras perceptibles."),
        ("Cero Servidores GPU Costosos", 
         "A diferencia de los modelos LLM masivos que demandan miles de dólares en infraestructura GPU, nuestro motor opera en servidores modestos con consumo mínimo de RAM y hardware existente.")
    ]

    for title, desc in tf_points:
        p_t = tf_tf.add_paragraph()
        p_t.text = f"• {title}:"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE
        p_t.space_before = Pt(16)

        p_d = tf_tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = TEXT_BODY
        p_d.space_before = Pt(4)

    # =========================================================================
    # SLIDE 6: PILAR 3 - PARTE 2 (RAMIRO: PERSISTENCIA POSTGRESQL & 136 PRUEBAS)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_canvas(s6)
    draw_header(s6, "ARQUITECTURA DE PERSISTENCIA Y FIABILIDAD (RAMIRO)",
                "CONEXIÓN AL INVENTARIO REAL Y BLINDAJE DE PRODUCCIÓN",
                "Backend asíncrono en FastAPI conectado a PostgreSQL con 8.000 prendas y 136 pruebas.",
                accent_color=BORDER_CYAN)

    draw_card(s6, Inches(0.8), Inches(1.8), col5_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_db = s6.shapes.add_textbox(Inches(1.05), Inches(2.0), col5_w - Inches(0.5), card_h - Inches(0.4))
    tf_db = tb_db.text_frame
    tf_db.word_wrap = True

    p = tf_db.paragraphs[0]
    p.text = "1. FASTAPI Y BASE DE DATOS POSTGRESQL 16"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    db_points = [
        ("Backend Asíncrono en FastAPI", 
         "Alta concurrencia con validación estricta de datos mediante esquemas Pydantic y documentación viva interactiva en tiempo real (/docs)."),
        ("Base de Datos en PostgreSQL 16", 
         "Esquema relacional (productos, ventas y tienda) poblado con catálogo real de Amazon Fashion: 8.000 prendas y 15.000 transacciones simuladas."),
        ("Consultas Dinámicas en Tiempo Real", 
         "Cuando el cliente consulta productos más vendidos o stock de una prenda, el sistema no inventa: ejecuta queries SQL optimizadas y devuelve datos reales directamente de bodega."),
        ("Pool de Conexiones Optimizado",
         "Arquitectura orientada a alta concurrencia capaz de sostener múltiples sesiones simultáneas de chat sin degradar los tiempos de respuesta.")
    ]

    for title, desc in db_points:
        p_t = tf_db.add_paragraph()
        p_t.text = f"• {title}:"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE
        p_t.space_before = Pt(16)

        p_d = tf_db.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = TEXT_BODY
        p_d.space_before = Pt(4)

    draw_card(s6, Inches(6.833), Inches(1.8), col5_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)
    tb_ts = s6.shapes.add_textbox(Inches(7.083), Inches(2.0), col5_w - Inches(0.5), card_h - Inches(0.4))
    tf_ts = tb_ts.text_frame
    tf_ts.word_wrap = True

    p = tf_ts.paragraphs[0]
    p.text = "2. BLINDAJE HTTP Y 136 PRUEBAS AUTOMATIZADAS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    ts_points = [
        ("Control Estricto de Estados HTTP", 
         "• HTTP 422: Bloqueo inmediato de consultas vacías o mayores a 500 caracteres.\n• HTTP 400: Rechazo de archivos o formatos corruptos en importación.\n• Filtro de Idioma: Validación exclusiva para mensajes en español."),
        ("136 Pruebas Automatizadas (pytest)", 
         "Cobertura total y exhaustiva de las 5 fases del pipeline NLP, endpoints de inventario y respuestas de negocio bajo integración continua."),
        ("Garantía de Estabilidad en Producción", 
         "Cero caídas del servidor ante picos masivos de tráfico en fechas comerciales clave (Black Friday, días de rebajas o cambio de temporada textil)."),
        ("Resiliencia de Arquitectura",
         "Aislamiento de fallos que previene que un error en una consulta individual bloquee el servicio de atención del resto de compradores.")
    ]

    for title, desc in ts_points:
        p_t = tf_ts.add_paragraph()
        p_t.text = f"• {title}:"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE
        p_t.space_before = Pt(14)

        p_d = tf_ts.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = TEXT_BODY
        p_d.space_before = Pt(4)

    # =========================================================================
    # SLIDE 7: PILAR 4 - JORGE (MODELO, CERO ALUCINACIONES Y OOD)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_canvas(s7)
    draw_header(s7, "FASE 6 — MOTOR ANALÍTICO & FIABILIDAD (JORGE)",
                "PILAR 4: MODELO DE CLASIFICACIÓN Y CERO ALUCINACIONES",
                "Regresión Logística superior, umbral estricto de certeza 0.60 y detector fuera de dominio.",
                accent_color=TEXT_AMBER)

    cm_w = Inches(5.5)
    draw_card(s7, Inches(0.8), Inches(1.8), cm_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

    tb_cm_top = s7.shapes.add_textbox(Inches(1.05), Inches(1.92), cm_w - Inches(0.5), Inches(0.65))
    tf_cm_top = tb_cm_top.text_frame
    tf_cm_top.word_wrap = True
    p = tf_cm_top.paragraphs[0]
    p.text = "MATRIZ DE CONFUSIÓN (CONJUNTO DE PRUEBA)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    p_sub = tf_cm_top.add_paragraph()
    p_sub.text = "81.7% Exactitud  ·  F1 0.818 en Test  ·  84.1% Validación Cruzada"
    p_sub.font.name = "Segoe UI"
    p_sub.font.size = Pt(11.5)
    p_sub.font.bold = True
    p_sub.font.color.rgb = TEXT_HILITE
    p_sub.space_before = Pt(2)

    if os.path.exists(img_conf):
        s7.shapes.add_picture(img_conf, Inches(0.95), Inches(2.6), width=cm_w - Inches(0.3), height=Inches(4.25))

    right_m_x = Inches(6.65)
    right_m_w = Inches(5.883)
    draw_card(s7, right_m_x, Inches(1.8), right_m_w, card_h, bg_color=CARD_BG, border_color=BORDER_MUTED)

    tb_m = s7.shapes.add_textbox(right_m_x + Inches(0.25), Inches(1.95), right_m_w - Inches(0.5), Inches(0.4))
    tf_m = tb_m.text_frame
    p = tf_m.paragraphs[0]
    p.text = "BLINDAJE DE NEGOCIO & EVALUACIÓN"
    p.font.name = "Segoe UI"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TEXT_TITLE

    cm1_y = Inches(2.45)
    cm1_h = Inches(1.42)
    draw_card(s7, right_m_x + Inches(0.2), cm1_y, right_m_w - Inches(0.4), cm1_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cm1 = s7.shapes.add_textbox(right_m_x + Inches(0.35), cm1_y + Inches(0.12), right_m_w - Inches(0.7), cm1_h - Inches(0.24))
    tf_cm1 = tb_cm1.text_frame
    tf_cm1.word_wrap = True

    p = tf_cm1.paragraphs[0]
    p.text = "1. REGRESIÓN LOGÍSTICA (SUPERIOR A NAIVE BAYES)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    p_d = tf_cm1.add_paragraph()
    p_d.text = "Supera a Naive Bayes (77.7% / 0.801) con 81.7% de exactitud en prueba.\nManeja matrices dispersas TF-IDF y entrega probabilidades continuas calibradas."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(3)

    cm2_y = cm1_y + cm1_h + Inches(0.12)
    cm2_h = Inches(1.42)
    draw_card(s7, right_m_x + Inches(0.2), cm2_y, right_m_w - Inches(0.4), cm2_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cm2 = s7.shapes.add_textbox(right_m_x + Inches(0.35), cm2_y + Inches(0.12), right_m_w - Inches(0.7), cm2_h - Inches(0.24))
    tf_cm2 = tb_cm2.text_frame
    tf_cm2.word_wrap = True

    p = tf_cm2.paragraphs[0]
    p.text = "2. REGLA ESTRICTA DE PRODUCCIÓN: UMBRAL 0.60"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_HILITE

    p_d = tf_cm2.add_paragraph()
    p_d.text = "Si Confianza < 0.60 ──► Fallback: «No entendí con certeza, ¿podrías reformular?»\n──► CERO ALUCINACIONES: Jamás inventa stock ficticio ni compromete precios."
    p_d.font.name = "Consolas"
    p_d.font.size = Pt(11)
    p_d.font.bold = True
    p_d.font.color.rgb = TEXT_GREEN
    p_d.space_before = Pt(3)

    cm3_y = cm2_y + cm2_h + Inches(0.12)
    cm3_h = Inches(1.45)
    draw_card(s7, right_m_x + Inches(0.2), cm3_y, right_m_w - Inches(0.4), cm3_h, bg_color=CARD_BG_SUB, border_color=BORDER_MUTED)
    tb_cm3 = s7.shapes.add_textbox(right_m_x + Inches(0.35), cm3_y + Inches(0.12), right_m_w - Inches(0.7), cm3_h - Inches(0.24))
    tf_cm3 = tb_cm3.text_frame
    tf_cm3.word_wrap = True

    p = tf_cm3.paragraphs[0]
    p.text = "3. DETECTOR FUERA DE DOMINIO (OOD): 84% RECHAZO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_AMBER

    p_d = tf_cm3.add_paragraph()
    p_d.text = "Calibrado con 25.538 consultas reales de clientes (MASSIVE y Bitext).\nRechaza el 84% de preguntas ajenas a ropa (cocina, fútbol, política), manteniendo al asistente 100% concentrado en vender prendas."
    p_d.font.name = "Segoe UI"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = TEXT_BODY
    p_d.space_before = Pt(3)

    # =========================================================================
    # SLIDE 8: RETORNO DE INVERSIÓN (ROI) Y CIERRE COMERCIAL
    # (LLENA TOTALMENTE LAS TARJETAS CON TIPOGRAFÍA DE IMPACTO)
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
    card_roi_h = Inches(3.45)

    roi_items = [
        ("75%", "Reducción de Costos", 
         [
             "Automatiza más de 8 de cada 10 consultas repetitivas de chat sin demoras.",
             "Libera a los vendedores de mostrador para cerrar ventas presenciales.",
             "Atención comercial 24/7 sin pago de turnos nocturnos ni horas extras."
         ], BORDER_EMERALD, TEXT_GREEN),
        ("$0", "Cero Facturas de Tokens", 
         [
             "Pipeline NLP propietario optimizado para ejecutar en CPU ordinaria sin GPUs.",
             "Cero dependencia de APIs de terceros (OpenAI o Google) que cobran por palabra.",
             "Costo operativo de software = $0, protegiendo los márgenes de ganancia."
         ], BORDER_CYAN, TEXT_HILITE),
        ("< 3 min", "Despliegue con 1 Comando", 
         [
             "Arquitectura completamente dockerizada (`docker compose up --build`).",
             "Orquestación en un paso: Frontend React 18, API FastAPI y PostgreSQL 16.",
             "Sincronización inmediata con catálogos e inventarios reales de su negocio."
         ], TEXT_HILITE, TEXT_AMBER)
    ]

    for i, (big_num, title, bullets, accent, num_color) in enumerate(roi_items):
        cx = Inches(0.8) + i * (card_roi_w + card_roi_gap)
        draw_card(s8, cx, card_roi_y, card_roi_w, card_roi_h, bg_color=CARD_BG, border_color=accent, line_width=1.6)

        tb = s8.shapes.add_textbox(cx + Inches(0.22), card_roi_y + Inches(0.18), card_roi_w - Inches(0.44), card_roi_h - Inches(0.36))
        tf_r = tb.text_frame
        tf_r.word_wrap = True

        p_num = tf_r.paragraphs[0]
        p_num.text = big_num
        p_num.font.name = "Segoe UI"
        p_num.font.size = Pt(38)
        p_num.font.bold = True
        p_num.font.color.rgb = num_color

        p_t = tf_r.add_paragraph()
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_TITLE
        p_t.space_before = Pt(2)

        for b in bullets:
            p_b = tf_r.add_paragraph()
            p_b.text = "• " + b
            p_b.font.name = "Segoe UI"
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = TEXT_BODY
            p_b.space_before = Pt(6)

    # Banner Comercial de Cierre
    draw_card(s8, Inches(0.8), Inches(5.45), Inches(11.733), Inches(1.45), bg_color=CARD_BG, border_color=BORDER_CYAN, line_width=1.5)
    tb_bb = s8.shapes.add_textbox(Inches(1.1), Inches(5.55), Inches(11.133), Inches(1.25))
    tf_bb = tb_bb.text_frame
    tf_bb.word_wrap = True

    p_bb = tf_bb.paragraphs[0]
    p_bb.text = "«Ingeniero Kenji: No le ofrecemos código suelto ni un experimento de laboratorio; le entregamos un activo comercial listo para operar, facturar y garantizar existencias reales con cero alucinaciones.»"
    p_bb.font.name = "Segoe UI"
    p_bb.font.size = Pt(13.5)
    p_bb.font.bold = True
    p_bb.font.color.rgb = TEXT_HILITE

    p_bb2 = tf_bb.add_paragraph()
    p_bb2.text = "Equipo de Ingeniería: Carmen Aranibar · Fernando Calani · Ramiro Gonzales · Jorge Rojas  |  ELEC103 — UAGRM"
    p_bb2.font.name = "Segoe UI"
    p_bb2.font.size = Pt(11.5)
    p_bb2.font.color.rgb = TEXT_TITLE
    p_bb2.space_before = Pt(6)

    # Guardar en las dos ubicaciones oficiales
    out_file1 = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Proyecto_Topicos\Presentacion_Final_Oficial_8_Diapositivas.pptx"
    out_file2 = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\Presentacion_Final_Oficial_8_Diapositivas.pptx"

    prs.save(out_file1)
    prs.save(out_file2)
    print(f"Presentación guardada exitosamente en:\n1. {out_file1}\n2. {out_file2}")

if __name__ == "__main__":
    build_perfect_8_slides_presentation()
