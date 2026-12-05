import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_claude_pro_presentation():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Directories and Assets
    img_dir = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\extracted_images"
    logo_uagrm = os.path.join(img_dir, "image1.png")
    img_len = os.path.join(img_dir, "image3.png")
    img_f1 = os.path.join(img_dir, "image5.png")
    img_conf = os.path.join(img_dir, "image6.png")
    img_ui1 = os.path.join(img_dir, "image7.png")
    img_ui2 = os.path.join(img_dir, "image8.png")
    img_pipe = os.path.join(img_dir, "pipeline_diagram.png")

    # Claude Pro Editorial Dark Theme Palette
    CANVAS_BG = RGBColor(10, 13, 20)       # #0A0D14 Deep Obsidian / Void
    CARD_BG = RGBColor(18, 24, 38)         # #121826 Refined Slate Navy
    CARD_BG_ELEV = RGBColor(24, 32, 50)    # #182032 Elevated Card
    BORDER = RGBColor(38, 48, 71)          # #263047 Subtle Architectural Border
    BORDER_LIGHT = RGBColor(56, 70, 102)   # #384666 Active Border
    
    TEXT_HERO = RGBColor(248, 250, 252)    # #F8FAFC Pure Crisp White
    TEXT_BODY = RGBColor(203, 213, 225)    # #CBD5E1 Slate 300
    TEXT_MUTED = RGBColor(148, 163, 184)   # #94A3B8 Slate 400
    TEXT_DIM = RGBColor(100, 116, 139)     # #64748B Slate 500

    # Accents (Curated Scandinavian / AI Keynote Palette)
    ACCENT_INDIGO = RGBColor(129, 140, 248) # #818CF8 Modern Violet
    ACCENT_CYAN = RGBColor(56, 189, 248)    # #38BDF8 Sky Cyan
    ACCENT_EMERALD = RGBColor(52, 211, 153) # #34D399 Fresh Mint Green
    ACCENT_ROSE = RGBColor(251, 113, 133)   # #FB7185 Coral Rose
    ACCENT_AMBER = RGBColor(251, 191, 36)   # #FBBF24 Warm Amber

    def set_canvas(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = CANVAS_BG
        bg.line.fill.background()
        return bg

    def draw_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER, line_width=1.0):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(line_width)
        else:
            shape.line.fill.background()
        return shape

    def draw_editorial_header(slide, tracker_tag, title_text, subtitle_text, accent_color=ACCENT_CYAN):
        # 1. Subtle top tracker pill
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10), Inches(0.3))
        tf_t = tag_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = tracker_tag.upper()
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(9.5)
        p_t.font.bold = True
        p_t.font.color.rgb = accent_color

        # 2. Main Title (High Typography Contrast)
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.733), Inches(0.55))
        tf_h = title_box.text_frame
        tf_h.word_wrap = True
        tf_h.margin_left = tf_h.margin_top = tf_h.margin_right = tf_h.margin_bottom = 0
        p_h = tf_h.paragraphs[0]
        p_h.text = title_text
        p_h.font.name = "Segoe UI"
        p_h.font.size = Pt(22)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_HERO

        # 3. Editorial Lead / Subtitle
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.22), Inches(11.733), Inches(0.38))
        tf_s = sub_box.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = subtitle_text
        p_s.font.name = "Segoe UI"
        p_s.font.size = Pt(11)
        p_s.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 1: PORTADA EJECUTIVA DE ALTO NIVEL
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_canvas(slide1)

    # University & Faculty Bar (Editorial Minimalist)
    if os.path.exists(logo_uagrm):
        slide1.shapes.add_picture(logo_uagrm, Inches(0.8), Inches(0.7), height=Inches(1.3))

    u_box = slide1.shapes.add_textbox(Inches(2.1), Inches(0.7), Inches(10.4), Inches(1.3))
    tf_u = u_box.text_frame
    tf_u.word_wrap = True
    tf_u.margin_left = tf_u.margin_top = tf_u.margin_right = tf_u.margin_bottom = 0
    
    p = tf_u.paragraphs[0]
    p.text = "UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_BODY

    p2 = tf_u.add_paragraph()
    p2.text = "Facultad de Ingeniería en Ciencias de la Computación y Telecomunicaciones"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(2)

    p3 = tf_u.add_paragraph()
    p3.text = "ELEC103 — Tópicos Avanzados de Programación (SB)  ·  Docente: MSc. Ing. Kawaida Villegas Kenji"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(10)
    p3.font.bold = True
    p3.font.color.rgb = ACCENT_CYAN
    p3.space_before = Pt(4)

    # Main Project Title Hero Card
    t_card = draw_card(slide1, Inches(0.8), Inches(2.2), Inches(11.733), Inches(2.0), bg_color=CARD_BG, border_color=BORDER_LIGHT, line_width=1.2)
    tb_title = slide1.shapes.add_textbox(Inches(1.1), Inches(2.35), Inches(11.133), Inches(1.7))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True

    p = tf_t.paragraphs[0]
    p.text = "DISEÑO E IMPLEMENTACIÓN DE UN ASISTENTE VIRTUAL PARA TIENDAS DE ROPA, MEDIANTE UN PIPELINE DE NLP, ADAPTADO AL DOMINIO Y COMPARACIÓN DE MODELOS DE CLASIFICACIÓN (REGRESIÓN LOGÍSTICA Y NAIVE BAYES)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(15.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_HERO

    p_sub = tf_t.add_paragraph()
    p_sub.text = "Transformación lingüística adaptada al retail minorista, consulta de existencias en PostgreSQL y regla de cero alucinaciones comerciales."
    p_sub.font.name = "Segoe UI"
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = ACCENT_INDIGO
    p_sub.space_before = Pt(6)

    # Team Members (4 Clean Architectural Cards)
    team = [
        ("Carmen Aranibar", "FASE 1 & 2 + FRONTEND", "React 18 · Web Speech API\nNormalización y Tokenización Regex"),
        ("Fernando Calani", "FASE 3 & 4 — SEMÁNTICA", "Stop Words de Negocio (+8.5% F1)\nLematización spaCy e Interpretabilidad"),
        ("Ramiro Gonzales", "FASE 5 — CONTEXTO & API", "Bigramas N-Gramas · TF-IDF Sublineal\nFastAPI, PostgreSQL y 136 Pruebas"),
        ("Jorge Rojas", "FASE 6 — MODELO & FIABILIDAD", "Regresión Logística vs Naive Bayes\nUmbral 0.60 y Detector OOD (84%)")
    ]
    card_w = Inches(2.76)
    gap = Inches(0.23)
    start_x = Inches(0.8)
    team_y = Inches(4.45)
    team_h = Inches(2.2)

    for i, (name, tag, desc) in enumerate(team):
        cx = start_x + i * (card_w + gap)
        draw_card(slide1, cx, team_y, card_w, team_h, bg_color=CARD_BG, border_color=BORDER)
        
        tb = slide1.shapes.add_textbox(cx + Inches(0.18), team_y + Inches(0.18), card_w - Inches(0.36), team_h - Inches(0.36))
        tf = tb.text_frame
        tf.word_wrap = True

        p_tag = tf.paragraphs[0]
        p_tag.text = tag
        p_tag.font.name = "Segoe UI"
        p_tag.font.size = Pt(8.5)
        p_tag.font.bold = True
        p_tag.font.color.rgb = ACCENT_CYAN

        p_name = tf.add_paragraph()
        p_name.text = name
        p_name.font.name = "Segoe UI"
        p_name.font.size = Pt(12)
        p_name.font.bold = True
        p_name.font.color.rgb = TEXT_HERO
        p_name.space_before = Pt(3)

        p_desc = tf.add_paragraph()
        p_desc.text = desc
        p_desc.font.name = "Segoe UI"
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = TEXT_MUTED
        p_desc.space_before = Pt(5)

    # Footer note
    f_box = slide1.shapes.add_textbox(Inches(0.8), Inches(6.8), Inches(11.7), Inches(0.4))
    tf_f = f_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "Gestión 2 - 2026  ·  Santa Cruz de la Sierra, Bolivia"
    p_f.font.name = "Segoe UI"
    p_f.font.size = Pt(9.5)
    p_f.font.color.rgb = TEXT_DIM

    # =========================================================================
    # SLIDE 2: EL PROBLEMA (EDITORIAL MINIMALIST + VISUAL EDA PROOF)
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_canvas(slide2)
    draw_editorial_header(slide2, "DIAGNÓSTICO DE MERCADO & DOLOR DE NEGOCIO", 
                          "EL PROBLEMA", 
                          "El costo del retraso y la imprecisión: cómo el comercio minorista pierde clientes en canales digitales.",
                          accent_color=ACCENT_ROSE)

    # Left: 3 Precision Pain Points (Zero fluff, strong typography)
    left_w = Inches(5.6)
    left_h = Inches(1.52)
    gap_y = Inches(0.18)
    start_y = Inches(1.8)

    pains = [
        ("Saturación en el Mostrador",
         "El 70% de las consultas son repetitivas (tallas, existencias, precios, envíos). El personal pierde tiempo de cierre presencial atendiendo WhatsApp."),
        ("Pérdida Crítica por Demora",
         "El 68% de los compradores digitales abandonan si esperan más de 5 minutos. Fuera de horario comercial, las intenciones de compra se pierden."),
        ("El Fracaso de Soluciones Actuales",
         "Los bots de menú rígido frustran al comprador; los LLMs genéricos son lentos, caros por token y ALUCINAN inventando prendas o precios inexistentes.")
    ]

    for i, (p_title, p_body) in enumerate(pains):
        cur_y = start_y + i * (left_h + gap_y)
        draw_card(slide2, Inches(0.8), cur_y, left_w, left_h, bg_color=CARD_BG, border_color=BORDER)
        
        # Red subtle indicator line
        ind = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), cur_y, Inches(0.08), left_h)
        ind.fill.solid()
        ind.fill.fore_color.rgb = ACCENT_ROSE
        ind.line.fill.background()

        tb = slide2.shapes.add_textbox(Inches(1.05), cur_y + Inches(0.15), left_w - Inches(0.35), left_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = f"0{i+1}.  {p_title}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = TEXT_HERO

        p_b = tf.add_paragraph()
        p_b.text = p_body
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(4)

    # Right: The EDA Evidence Card with Real Histogram
    right_x = Inches(6.65)
    right_w = Inches(5.883)
    right_h = Inches(4.92)
    draw_card(slide2, right_x, start_y, right_w, right_h, bg_color=CARD_BG, border_color=BORDER)

    # Insert EDA Histogram Image
    if os.path.exists(img_len):
        slide2.shapes.add_picture(img_len, right_x + Inches(0.2), start_y + Inches(0.2), width=right_w - Inches(0.4))

    tb_eda = slide2.shapes.add_textbox(right_x + Inches(0.3), start_y + Inches(3.2), right_w - Inches(0.6), Inches(1.5))
    tf_eda = tb_eda.text_frame
    tf_eda.word_wrap = True

    p = tf_eda.paragraphs[0]
    p.text = "EVIDENCIA TÉCNICA DEL DATASET (ANÁLISIS EXPLORATORIO)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    eda_points = [
        "Frases cortas y coloquiales: Mediana de 8 palabras por mensaje (rango entre 2 y 16 palabras).",
        "Ambigüedad léxica: La palabra «tienen» aparece en 10 intenciones distintas y explica la confusión común.",
        "Conclusión comercial: Un procesador general falla. Se requiere un pipeline adaptado quirúrgicamente al dominio."
    ]
    for pt in eda_points:
        p_pt = tf_eda.add_paragraph()
        p_pt.text = "• " + pt
        p_pt.font.name = "Segoe UI"
        p_pt.font.size = Pt(9.5)
        p_pt.font.color.rgb = TEXT_BODY
        p_pt.space_before = Pt(3)

    # =========================================================================
    # SLIDE 3: LA SOLUCIÓN EN ACCIÓN: PRUEBA Y PIPELINE NLP
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_canvas(slide3)
    draw_editorial_header(slide3, "ARQUITECTURA DE VALIDACIÓN Y PRUEBA EN VIVO", 
                          "LA SOLUCIÓN EN ACCIÓN: PRUEBA Y PIPELINE NLP", 
                          "¿Qué se busca? Clasificar en 14 intenciones textiles y consultar inventario real en <300ms sin alucinaciones.",
                          accent_color=ACCENT_CYAN)

    # Top: Pipeline Diagram (Image 3)
    pipe_top = Inches(1.7)
    pipe_w = Inches(11.733)
    if os.path.exists(img_pipe):
        slide3.shapes.add_picture(img_pipe, Inches(0.8), pipe_top, width=pipe_w)

    # Bottom Area: Real App Screenshots (image7 and image8) + "Qué se busca" Card
    bot_y = Inches(3.4)
    # Image 7 (Fases 1 a 3)
    if os.path.exists(img_ui1):
        slide3.shapes.add_picture(img_ui1, Inches(0.8), bot_y, height=Inches(3.7))

    # Image 8 (Fases 4 a 6)
    if os.path.exists(img_ui2):
        slide3.shapes.add_picture(img_ui2, Inches(4.35), bot_y, height=Inches(3.7))

    # Right Card: "¿Qué se busca en la prueba?"
    spec_x = Inches(7.85)
    spec_w = Inches(4.683)
    draw_card(slide3, spec_x, bot_y, spec_w, Inches(3.7), bg_color=CARD_BG, border_color=BORDER_LIGHT)

    tb_spec = slide3.shapes.add_textbox(spec_x + Inches(0.25), bot_y + Inches(0.2), spec_w - Inches(0.5), Inches(3.3))
    tf_spec = tb_spec.text_frame
    tf_spec.word_wrap = True

    p = tf_spec.paragraphs[0]
    p.text = "¿QUÉ SE EVALÚA EN ESTA PRUEBA?"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    specs = [
        ("Consulta Real del Cliente", "«¿Cuál es el producto más vendido?» por voz o texto."),
        ("Procesamiento Transparente", "La API ejecuta en tiempo real Normalización → Tokenización → Stop Words → Lematización."),
        ("Confianza Matemática 98.5%", "El clasificador detecta 'productos_mas_vendidos' con certidumbre estadística superior."),
        ("Conexión con Inventario", "Responde con datos transaccionales reales almacenados en PostgreSQL."),
        ("Regla Estricta > 0.60", "Si la probabilidad calculada es baja, pide aclaración antes que inventar una respuesta.")
    ]

    for title, desc in specs:
        p_t = tf_spec.add_paragraph()
        p_t.text = f"• {title}: "
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(9.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_HERO
        p_t.space_before = Pt(4)

        run = p_t.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 4: PILAR 1 - CARMEN (FRONTEND, NORMALIZACIÓN Y TOKENIZACIÓN)
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    set_canvas(slide4)
    draw_editorial_header(slide4, "FASE 1 & 2 DEL PIPELINE + EXPERIENCIA DE USUARIO (CARMEN)", 
                          "PILAR 1: FRONTEND, NORMALIZACIÓN Y TOKENIZACIÓN", 
                          "Captura quirúrgica del lenguaje de compra retail sin romper precios ni tallas.",
                          accent_color=ACCENT_INDIGO)

    col_w = Inches(5.7)
    card_h4 = Inches(5.1)
    card_y4 = Inches(1.8)

    # Left Card: Frontend React 18, Web Speech & AssistantOrb
    draw_card(slide4, Inches(0.8), card_y4, col_w, card_h4, bg_color=CARD_BG, border_color=BORDER)
    tb_c1 = slide4.shapes.add_textbox(Inches(1.05), card_y4 + Inches(0.2), col_w - Inches(0.5), card_h4 - Inches(0.4))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True

    p = tf_c1.paragraphs[0]
    p.text = "1. ARQUITECTURA FRONTEND & VOZ NATIVA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO

    fe_bullets = [
        ("React 18 + Vite", "Se eligió React 18 por su Virtual DOM concurrente, permitiendo actualizar el chat e interactuar con la API asíncrona sin bloquear la UI ni congelar la pantalla. Vite garantiza HMR instantáneo con módulos ES nativos."),
        ("Voz Nativa (Web Speech API)", "Sin costos ni latencias de APIs externas (Whisper). Utiliza webkitSpeechRecognition para Speech-to-Text en español y window.speechSynthesis para lectura hablada fluida."),
        ("Esfera 'AssistantOrb' (CSS3 Puro)", "Diseñada sin sobrecarga de librerías 3D:"),
        ("  • Geometría Tridimensional", "border-radius: 50% con radial-gradient excéntrico (35% 30%), punto especular elíptico y onda interior en conic-gradient."),
        ("  • Animación por Hardware GPU", "@keyframes orbFloat y orbGlow en reposo; conmuta reactivamente a listeningPulse y processingPulse al hablar o procesar.")
    ]

    for title, body in fe_bullets:
        p_b = tf_c1.add_paragraph()
        p_b.text = title if title.startswith("  •") else f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_HERO
        p_b.space_before = Pt(4)

        if not title.startswith("Esfera"):
            run = p_b.add_run()
            run.text = body if not title.startswith("  •") else f" {body}"
            run.font.bold = False
            run.font.color.rgb = TEXT_MUTED

    # Right Card: Normalización y Tokenización Regex
    draw_card(slide4, Inches(6.833), card_y4, col_w, card_h4, bg_color=CARD_BG, border_color=BORDER)
    tb_c2 = slide4.shapes.add_textbox(Inches(7.083), card_y4 + Inches(0.2), col_w - Inches(0.5), card_h4 - Inches(0.4))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True

    p = tf_c2.paragraphs[0]
    p.text = "2. NORMALIZACIÓN Y TOKENIZACIÓN POR REGEX RETAIL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    nlp_bullets = [
        ("¿Por qué Regex adaptada al retail?", "En la industria de moda, los números son atributos comerciales críticos (tallas y precios). Los tokenizadores convencionales los borran o mutilan."),
        ("Al Normalizar", "Se eliminan URLs, correos, menciones y emojis, pero SE CONSERVAN números, decimales ('12.50'), tallas compuestas ('s/m', 'talla-m') y la 'ñ'."),
        ("Al Tokenizar", "Un split() tradicional falla ante la jerga de compra ('100bs en talla-m'). Nuestra expresión regular propia descompone con precisión quirúrgica:"),
        ("  ➔ '100bs'", "Se descompone limpiamente en [100, bs]"),
        ("  ➔ 'talla-m'", "Se descompone limpiamente en [talla, m]"),
        ("Impacto Comercial", "Permite que la fase de extracción identifique de inmediato el precio 100 y la talla M para consultar en PostgreSQL."),
        ("Principio DRY", "Centralizado en TextPreprocessor: backend y API consumen exactamente la misma clase que el entorno de entrenamiento.")
    ]

    for title, body in nlp_bullets:
        p_b = tf_c2.add_paragraph()
        p_b.text = title if title.startswith("  ➔") else f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = ACCENT_CYAN if title.startswith("  ➔") else TEXT_HERO
        p_b.space_before = Pt(4)

        run = p_b.add_run()
        run.text = body if not title.startswith("  ➔") else f" — {body}"
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 5: PILAR 2 - FERNANDO (STOP WORDS Y LEMATIZACIÓN)
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_canvas(slide5)
    draw_editorial_header(slide5, "FASE 3 & 4 DEL PIPELINE — INTELIGENCIA SEMÁNTICA (FERNANDO)", 
                          "PILAR 2: STOP WORDS DE NEGOCIO Y LEMATIZACIÓN", 
                          "El gran salto de +8.5 puntos en F1 macro y transparencia auditable para la gerencia.",
                          accent_color=ACCENT_EMERALD)

    # Left: Real F1 Comparison Image Card (image5.png)
    left_sw_w = Inches(6.0)
    draw_card(slide5, Inches(0.8), Inches(1.8), left_sw_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER)
    if os.path.exists(img_f1):
        slide5.shapes.add_picture(img_f1, Inches(0.95), Inches(2.0), width=left_sw_w - Inches(0.3))

    tb_cv = slide5.shapes.add_textbox(Inches(1.05), Inches(4.3), left_sw_w - Inches(0.5), Inches(2.4))
    tf_cv = tb_cv.text_frame
    tf_cv.word_wrap = True
    p = tf_cv.paragraphs[0]
    p.text = "EVIDENCIA EXPERIMENTAL (VALIDACIÓN CRUZADA 5-FOLD):"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD

    f1_stats = [
        "Stop words genéricas de spaCy: 0.756 F1 Macro.",
        "Stop words calibradas al retail: 0.841 F1 Macro (+8.5 puntos de ganancia).",
        "Lema (0.841) vs Stem (0.844): Empate técnico dentro de la desviación (±0.02).",
        "Regresión Logística supera a Naive Bayes consistentemente en todos los tests."
    ]
    for s in f1_stats:
        p_s = tf_cv.add_paragraph()
        p_s.text = "• " + s
        p_s.font.name = "Segoe UI"
        p_s.font.size = Pt(9.5)
        p_s.font.color.rgb = TEXT_BODY
        p_s.space_before = Pt(3)

    # Right: The Business Reasoning Card
    right_sw_x = Inches(7.1)
    right_sw_w = Inches(5.433)
    draw_card(slide5, right_sw_x, Inches(1.8), right_sw_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER)

    tb_sw_r = slide5.shapes.add_textbox(right_sw_x + Inches(0.25), Inches(2.0), right_sw_w - Inches(0.5), Inches(4.7))
    tf_sw_r = tb_sw_r.text_frame
    tf_sw_r.word_wrap = True

    p = tf_sw_r.paragraphs[0]
    p.text = "DECISIONES ESTRATÉGICAS DE VOCABULARIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_HERO

    sw_decisions = [
        ("Peligro de Stop Words Estándar", "spaCy elimina 'no', 'sin', 'más', 'cuánto', 'hay'. Si borra 'sin', '¿tienen poleras sin stock?' se clasifica erróneamente como consulta normal."),
        ("Ajuste al Dominio Textil", "Se retuvieron 35 palabras vitales de decisión comercial y se agregaron muletillas de chat ('porfa', 'oye')."),
        ("Impacto en Ventas", "'productos_mas_vendidos' aumentó +25 puntos y 'consultar_stock' +20 puntos en F1."),
        ("Lematización frente a Stemming", "Aunque empatan estadísticamente, se eligió lematización con spaCy por INTERPRETABILIDAD."),
        ("Auditoría para el Comprador", "El dueño ve palabras reales en español en el frontend ('compraría' → 'comprar') en lugar de raíces truncadas artificiales."),
        ("Corrección de Modismos", "Diccionario custom para jerga de chat ('hola' → 'holar', 'recomiendas' → 'recomiendir').")
    ]

    for title, desc in sw_decisions:
        p_d = tf_sw_r.add_paragraph()
        p_d.text = f"• {title}: "
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(9.5)
        p_d.font.bold = True
        p_d.font.color.rgb = TEXT_HERO
        p_d.space_before = Pt(4)

        run = p_d.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 6: PILAR 3 - RAMIRO (N-GRAMAS, TF-IDF Y DATOS REALES)
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_canvas(slide6)
    draw_editorial_header(slide6, "FASE 5 DEL PIPELINE — CONTEXTO & PERSISTENCIA (RAMIRO)", 
                          "PILAR 3: N-GRAMAS, VECTORIZACIÓN Y DATOS EN TIEMPO REAL", 
                          "Captura de frases compuestas de venta y conexión directa a PostgreSQL sin servidores costosos.",
                          accent_color=ACCENT_CYAN)

    # 2 Architectural Columns
    draw_card(slide6, Inches(0.8), Inches(1.8), col_w, card_h4, bg_color=CARD_BG, border_color=BORDER)
    tb_r1 = slide6.shapes.add_textbox(Inches(1.05), Inches(2.0), col_w - Inches(0.5), card_h4 - Inches(0.4))
    tf_r1 = tb_r1.text_frame
    tf_r1.word_wrap = True

    p = tf_r1.paragraphs[0]
    p.text = "1. N-GRAMAS (1, 2) Y TF-IDF SUBLINEAL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO

    ng_points = [
        ("Limitación de Unigramas", "Una palabra aislada como 'stock' es ambigua (no indica si busca o reporta falta). Los unigramas pierden la dependencia asociativa."),
        ("El Poder de los Bigramas", "Capturan la semántica compuesta inherente a las ventas: 'sin stock' (negación), 'talla m' (especificación exacta), 'más vendido' (catálogo)."),
        ("TF-IDF Sublineal (sublinear_tf=True)", "Amortigua la influencia de términos hiper-repetidos como 'tienen' (presente en 10 clases), permitiendo que destaquen las palabras que verdaderamente definen la compra."),
        ("Eficiencia Extrema en CPU", "Inferencia en < 5 milisegundos. A diferencia de los LLMs, no requiere servidores GPU de cientos de dólares al mes.")
    ]

    for title, desc in ng_points:
        p_b = tf_r1.add_paragraph()
        p_b.text = f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_HERO
        p_b.space_before = Pt(6)

        run = p_b.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Card: FastAPI + PostgreSQL + 136 Tests
    draw_card(slide6, Inches(6.833), Inches(1.8), col_w, card_h4, bg_color=CARD_BG, border_color=BORDER)
    tb_r2 = slide6.shapes.add_textbox(Inches(7.083), Inches(2.0), col_w - Inches(0.5), card_h4 - Inches(0.4))
    tf_r2 = tb_r2.text_frame
    tf_r2.word_wrap = True

    p = tf_r2.paragraphs[0]
    p.text = "2. FASTAPI, BASE DE DATOS Y 136 PRUEBAS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    api_points = [
        ("Backend en FastAPI", "API asíncrona validada estrictamente con esquemas Pydantic y documentación OpenAPI interactiva (/docs)."),
        ("Base de Datos en PostgreSQL 16", "Estructura relacional (productos, ventas y tienda) poblada con catálogo real de Amazon Fashion (8.000 prendas y 15.000 ventas)."),
        ("Control de Estados HTTP", "Bloqueo de payloads corruptos (HTTP 422 para cadenas vacías o >500 caracteres; HTTP 400 para formatos incorrectos)."),
        ("136 Pruebas Automatizadas (pytest)", "Validación integral de pipeline NLP, endpoints de inventario y respuestas de negocio. Cero tolerancia a caídas en producción.")
    ]

    for title, desc in api_points:
        p_b = tf_r2.add_paragraph()
        p_b.text = f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = TEXT_HERO
        p_b.space_before = Pt(6)

        run = p_b.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 7: PILAR 4 - JORGE (MODELO, CERO ALUCINACIONES Y OOD)
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    set_canvas(slide7)
    draw_editorial_header(slide7, "FASE 6 — MOTOR ANALÍTICO & FIABILIDAD (JORGE)", 
                          "PILAR 4: MODELO DE CLASIFICACIÓN Y CERO ALUCINACIONES", 
                          "Regresión Logística superior, umbral estricto de certeza y detector fuera de dominio.",
                          accent_color=ACCENT_AMBER)

    # Left: Confusion Matrix Card (image6.png)
    cm_w = Inches(5.5)
    draw_card(slide7, Inches(0.8), Inches(1.8), cm_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER)
    if os.path.exists(img_conf):
        slide7.shapes.add_picture(img_conf, Inches(1.0), Inches(2.0), width=cm_w - Inches(0.4))

    tb_cm_txt = slide7.shapes.add_textbox(Inches(1.05), Inches(6.2), cm_w - Inches(0.5), Inches(0.6))
    tf_cm_txt = tb_cm_txt.text_frame
    p = tf_cm_txt.paragraphs[0]
    p.text = "Matriz de Confusión: Regresión Logística (Conjunto de Prueba)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO

    # Right: Model Justification, 0.60 Threshold & OOD
    right_m_x = Inches(6.65)
    right_m_w = Inches(5.883)
    draw_card(slide7, right_m_x, Inches(1.8), right_m_w, Inches(5.1), bg_color=CARD_BG, border_color=BORDER)

    tb_m = slide7.shapes.add_textbox(right_m_x + Inches(0.25), Inches(2.0), right_m_w - Inches(0.5), Inches(4.7))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True

    p = tf_m.paragraphs[0]
    p.text = "EVALUACIÓN RIGUROSA & BLINDAJE DE NEGOCIO"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_HERO

    model_points = [
        ("Regresión Logística Ganadora", "Exactitud 81.7% y F1 0.818 en prueba (84.1% CV), superando a Naive Bayes (77.7% / 0.801 CV)."),
        ("¿Por qué Regresión Logística?", "Maneja de forma óptima matrices dispersas de alta dimensionalidad de TF-IDF y no asume independencia total entre palabras como Naive Bayes."),
        ("Regla de Oro: Umbral 0.60", "A diferencia de Naive Bayes que polariza a 0 o 1, la Regresión Logística entrega probabilidades reales y calibradas."),
        ("Cero Alucinaciones", "Si la probabilidad es < 0.60, responde: «No entendí con certeza, ¿podrías reformular?». Protege la reputación de la tienda."),
        ("Detector Fuera de Dominio (OOD)", "Calibrado con 25.538 frases de Amazon MASSIVE y Bitext. RECHAZA EL 84% DE CONSULTAS AJENAS (política, cocina, deportes), concentrando el bot en vender ropa.")
    ]

    for title, desc in model_points:
        p_b = tf_m.add_paragraph()
        p_b.text = f"• {title}: "
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = ACCENT_EMERALD if "Alucinaciones" in title or "Ganadora" in title else TEXT_HERO
        p_b.space_before = Pt(4)

        run = p_b.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 8: RETORNO DE INVERSIÓN (ROI) Y CIERRE COMERCIAL
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    set_canvas(slide8)
    draw_editorial_header(slide8, "VIABILIDAD ECONÓMICA & CONCLUSIÓN", 
                          "RETORNO DE INVERSIÓN (ROI) Y DESPLIEGUE COMERCIAL", 
                          "Un activo tecnológico listo para operar, facturar y fidelizar a sus clientes desde el primer minuto.",
                          accent_color=ACCENT_EMERALD)

    # 3 Executive Metric Cards
    card_roi_w = Inches(3.7)
    card_roi_gap = Inches(0.3)
    card_roi_y = Inches(1.8)
    card_roi_h = Inches(3.4)

    roi_items = [
        ("Reducción de Costos: 75%", 
         "Automatiza más de 8 de cada 10 consultas repetitivas de chat sin necesidad de contratar operadores para turnos nocturnos o fines de semana.", ACCENT_EMERALD),
        ("Cero Facturas de Tokens", 
         "A diferencia de soluciones comerciales atadas a OpenAI o Google Cloud que cobran por cada palabra, nuestro pipeline corre en infraestructura propia con costo cero.", ACCENT_CYAN),
        ("Despliegue Inmediato (1 Comando)", 
         "Arquitectura completamente dockerizada (docker compose up --build). Frontend, API FastAPI y base de datos PostgreSQL listos para operar en minutos.", ACCENT_INDIGO)
    ]

    for i, (title, desc, accent) in enumerate(roi_items):
        cx = Inches(0.8) + i * (card_roi_w + card_roi_gap)
        draw_card(slide8, cx, card_roi_y, card_roi_w, card_roi_h, bg_color=CARD_BG, border_color=accent, line_width=1.2)
        
        tb = slide8.shapes.add_textbox(cx + Inches(0.22), card_roi_y + Inches(0.25), card_roi_w - Inches(0.44), card_roi_h - Inches(0.5))
        tf_r = tb.text_frame
        tf_r.word_wrap = True

        p_t = tf_r.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_HERO

        p_d = tf_r.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(12)

    # Bottom Commercial Closing Banner
    draw_card(slide8, Inches(0.8), Inches(5.45), Inches(11.733), Inches(1.45), bg_color=CARD_BG, border_color=ACCENT_CYAN, line_width=1.2)
    tb_bb = slide8.shapes.add_textbox(Inches(1.1), Inches(5.55), Inches(11.133), Inches(1.25))
    tf_bb = tb_bb.text_frame
    tf_bb.word_wrap = True

    p_bb = tf_bb.paragraphs[0]
    p_bb.text = "«Ingeniero: No le ofrecemos código suelto ni un experimento de laboratorio; le entregamos un activo comercial listo para operar, facturar y garantizar la satisfacción de sus clientes con existencias reales y cero alucinaciones.»"
    p_bb.font.name = "Segoe UI"
    p_bb.font.size = Pt(11.5)
    p_bb.font.bold = True
    p_bb.font.color.rgb = ACCENT_CYAN

    p_bb2 = tf_bb.add_paragraph()
    p_bb2.text = "Equipo de Ingeniería: Aranibar Fernandez Carmen · Calani Garcia Fernando · Gonzales Terrazas Ramiro · Rojas Farell Jorge"
    p_bb2.font.name = "Segoe UI"
    p_bb2.font.size = Pt(10.5)
    p_bb2.font.color.rgb = TEXT_HERO
    p_bb2.space_before = Pt(6)

    out_file = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\Presentacion_Final_Claude_Pro_8_Diapositivas.pptx"
    prs.save(out_file)
    print(f"Masterpiece Presentation saved at: {out_file}")

if __name__ == "__main__":
    build_claude_pro_presentation()
