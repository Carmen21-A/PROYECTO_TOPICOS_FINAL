import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Image Paths
    img_dir = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\extracted_images"
    logo_uagrm = os.path.join(img_dir, "image1.png")
    img_dist = os.path.join(img_dir, "image2.png")
    img_len = os.path.join(img_dir, "image3.png")
    img_words = os.path.join(img_dir, "image4.png")
    img_f1 = os.path.join(img_dir, "image5.png")
    img_conf = os.path.join(img_dir, "image6.png")
    img_ui1 = os.path.join(img_dir, "image7.png")
    img_ui2 = os.path.join(img_dir, "image8.png")
    img_pipe = os.path.join(img_dir, "pipeline_diagram.png")

    # Colors
    DARK_BG = RGBColor(11, 19, 43)        # #0B132B Deep Navy
    DARK_CARD = RGBColor(22, 33, 62)      # #16213E Navy Card
    LIGHT_BG = RGBColor(248, 250, 252)    # #F8FAFC Clean Slate 50
    WHITE = RGBColor(255, 255, 255)
    TEXT_MAIN = RGBColor(15, 23, 42)      # #0F172A Slate 900
    TEXT_MUTED = RGBColor(100, 116, 139)  # #64748B Slate 500
    PRIMARY = RGBColor(79, 70, 229)       # #4F46E5 Indigo
    PRIMARY_LIGHT = RGBColor(238, 242, 255) # Indigo 50
    CYAN = RGBColor(14, 165, 233)         # #0EA5E9 Sky Cyan
    GREEN = RGBColor(16, 185, 129)        # #10B981 Emerald Green
    GREEN_LIGHT = RGBColor(236, 253, 245) # Emerald 50
    RED = RGBColor(225, 29, 72)           # #E11D48 Rose Red
    RED_LIGHT = RGBColor(255, 241, 242)   # Rose 50
    BORDER_COLOR = RGBColor(226, 232, 240) # Slate 200

    def add_bg(slide, color):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        return shape

    def add_header(slide, tag_text, title_text, subtitle_text=None, is_dark=False):
        # Category Tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10), Inches(0.3))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = tag_text.upper()
        p_tag.font.name = "Segoe UI"
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = CYAN if is_dark else PRIMARY

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.7), Inches(0.55))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Segoe UI"
        p_title.font.size = Pt(21)
        p_title.font.bold = True
        p_title.font.color.rgb = WHITE if is_dark else TEXT_MAIN

        # Subtitle
        if subtitle_text:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.22), Inches(11.7), Inches(0.4))
            tf_sub = sub_box.text_frame
            tf_sub.word_wrap = True
            tf_sub.margin_left = tf_sub.margin_top = tf_sub.margin_right = tf_sub.margin_bottom = 0
            p_sub = tf_sub.paragraphs[0]
            p_sub.text = subtitle_text
            p_sub.font.name = "Segoe UI"
            p_sub.font.size = Pt(11.5)
            p_sub.font.color.rgb = RGBColor(203, 213, 225) if is_dark else TEXT_MUTED

    def add_card(slide, left, top, width, height, bg_color=WHITE, border_color=BORDER_COLOR, radius=None):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1.2)
        else:
            card.line.fill.background()
        return card

    # =========================================================================
    # SLIDE 1: PORTADA OFICIAL DEL PROYECTO
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    add_bg(slide1, DARK_BG)

    # UAGRM Logo
    if os.path.exists(logo_uagrm):
        slide1.shapes.add_picture(logo_uagrm, Inches(0.8), Inches(0.8), height=Inches(1.5))

    # University Header
    univ_box = slide1.shapes.add_textbox(Inches(2.3), Inches(0.8), Inches(10.2), Inches(1.5))
    tf_u = univ_box.text_frame
    tf_u.word_wrap = True
    p_u1 = tf_u.paragraphs[0]
    p_u1.text = "UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO"
    p_u1.font.name = "Segoe UI"
    p_u1.font.size = Pt(13)
    p_u1.font.bold = True
    p_u1.font.color.rgb = RGBColor(226, 232, 240)

    p_u2 = tf_u.add_paragraph()
    p_u2.text = "FACULTAD DE INGENIERÍA EN CIENCIAS DE LA COMPUTACIÓN Y TELECOMUNICACIONES"
    p_u2.font.name = "Segoe UI"
    p_u2.font.size = Pt(11)
    p_u2.font.color.rgb = RGBColor(148, 163, 184)
    p_u2.space_before = Pt(2)

    p_u3 = tf_u.add_paragraph()
    p_u3.text = "ELEC103: Tópicos Avanzados de Programación (Grupo SB) | Docente: MSc. Ing. Kawaida Villegas Kenji"
    p_u3.font.name = "Segoe UI"
    p_u3.font.size = Pt(11)
    p_u3.font.bold = True
    p_u3.font.color.rgb = CYAN
    p_u3.space_before = Pt(4)

    # Exact Official Project Title
    t_card = add_card(slide1, Inches(0.8), Inches(2.45), Inches(11.733), Inches(1.8), bg_color=DARK_CARD, border_color=PRIMARY)
    t_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.55), Inches(11.333), Inches(1.6))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True

    p_t = tf_t.paragraphs[0]
    p_t.text = "DISEÑO E IMPLEMENTACIÓN DE UN ASISTENTE VIRTUAL PARA TIENDAS DE ROPA, MEDIANTE UN PIPELINE DE NLP, ADAPTADO AL DOMINIO Y COMPARACIÓN DE MODELOS DE CLASIFICACIÓN (REGRESIÓN LOGÍSTICA Y NAIVE BAYES)"
    p_t.font.name = "Segoe UI"
    p_t.font.size = Pt(15.5)
    p_t.font.bold = True
    p_t.font.color.rgb = WHITE

    p_prop = tf_t.add_paragraph()
    p_prop.text = "Propuesta de Valor: Automatización omnicanal de consultas, verificación de existencias en tiempo real y cero alucinaciones comerciales."
    p_prop.font.name = "Segoe UI"
    p_prop.font.size = Pt(11)
    p_prop.font.color.rgb = RGBColor(148, 163, 184)
    p_prop.space_before = Pt(6)

    # 4 Team Members
    members = [
        ("Carmen Aranibar", "Frontend React 18 & Voz\nNormalización y Tokenización"),
        ("Fernando Calani", "Stop Words de Negocio (+8.5%)\nLematización e Interpretabilidad"),
        ("Ramiro Gonzales", "N-Gramas Contextuales & TF-IDF\nAPI FastAPI + PostgreSQL"),
        ("Jorge Rojas", "Regresión Logística vs Naive Bayes\nUmbral 0.60 y Detector OOD")
    ]
    card_w = Inches(2.76)
    gap = Inches(0.23)
    start_x = Inches(0.8)
    card_y = Inches(4.5)
    card_h = Inches(1.8)

    for i, (name, role) in enumerate(members):
        cur_x = start_x + i * (card_w + gap)
        add_card(slide1, cur_x, card_y, card_w, card_h, bg_color=DARK_CARD, border_color=RGBColor(51, 65, 85))
        tb = slide1.shapes.add_textbox(cur_x + Inches(0.15), card_y + Inches(0.15), card_w - Inches(0.3), card_h - Inches(0.3))
        tf_m = tb.text_frame
        tf_m.word_wrap = True
        
        p_n = tf_m.paragraphs[0]
        p_n.text = name
        p_n.font.name = "Segoe UI"
        p_n.font.size = Pt(12)
        p_n.font.bold = True
        p_n.font.color.rgb = WHITE
        
        p_r = tf_m.add_paragraph()
        p_r.text = role
        p_r.font.name = "Segoe UI"
        p_r.font.size = Pt(9.5)
        p_r.font.color.rgb = RGBColor(148, 163, 184)
        p_r.space_before = Pt(4)

    # Footer
    f_box = slide1.shapes.add_textbox(Inches(0.8), Inches(6.5), Inches(11.7), Inches(0.5))
    tf_f = f_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "Semestre 2 - 2026 | Santa Cruz de la Sierra, Bolivia"
    p_f.font.name = "Segoe UI"
    p_f.font.size = Pt(9.5)
    p_f.font.color.rgb = RGBColor(100, 116, 139)

    # =========================================================================
    # SLIDE 2: EL PROBLEMA (CON MENOS TEXTO Y BALANCE VISUAL)
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_bg(slide2, LIGHT_BG)
    add_header(slide2, "CONTEXTO DE MERCADO", 
               "EL PROBLEMA",
               "El costo de la lentitud y el error: Por qué una tienda de ropa pierde clientes todos los días.")

    # Left Column: 3 Visual Pain Cards (Concise)
    left_w = Inches(5.6)
    card_h2 = Inches(1.5)
    gap2 = Inches(0.2)
    start_y2 = Inches(1.8)

    pain_points = [
        ("Saturación en Mostrador", 
         "El 70% de las preguntas son idénticas (tallas, precios, envíos). El personal pierde tiempo de venta presencial respondiendo chats.", RED),
        ("Fuga de Clientes por Espera", 
         "El 68% de los compradores en línea abandonan si esperan más de 5 minutos. Fuera de horario, las ventas se pierden por completo.", RED),
        ("El Fracaso de Soluciones Actuales", 
         "Los bots rígidos frustran al cliente; y los LLMs genéricos son lentos, caros por token y ALUCINAN inventando stock o precios falsos.", RED)
    ]

    for i, (title, desc, accent) in enumerate(pain_points):
        cy = start_y2 + i * (card_h2 + gap2)
        add_card(slide2, Inches(0.8), cy, left_w, card_h2, bg_color=WHITE, border_color=BORDER_COLOR)
        # Accent stripe
        strp = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), cy, Inches(0.1), card_h2)
        strp.fill.solid()
        strp.fill.fore_color.rgb = accent
        strp.line.fill.background()

        tb = slide2.shapes.add_textbox(Inches(1.1), cy + Inches(0.15), left_w - Inches(0.4), card_h2 - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = f"{i+1}. {title}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(12.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_MAIN

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(4)

    # Right Column: Visual Evidence (Histogram of phrase length image3.png)
    right_x = Inches(6.7)
    right_w = Inches(5.8)
    add_card(slide2, right_x, start_y2, right_w, Inches(4.9), bg_color=WHITE, border_color=BORDER_COLOR)

    # Insert EDA Histogram Image
    if os.path.exists(img_len):
        slide2.shapes.add_picture(img_len, right_x + Inches(0.2), start_y2 + Inches(0.2), width=right_w - Inches(0.4))

    tb_desc = slide2.shapes.add_textbox(right_x + Inches(0.3), start_y2 + Inches(3.2), right_w - Inches(0.6), Inches(1.5))
    tf_desc = tb_desc.text_frame
    tf_desc.word_wrap = True
    p_h = tf_desc.paragraphs[0]
    p_h.text = "Evidencia del Análisis Exploratorio (EDA):"
    p_h.font.name = "Segoe UI"
    p_h.font.size = Pt(11)
    p_h.font.bold = True
    p_h.font.color.rgb = PRIMARY

    b_eda = [
        "Consultas cortas y directas: Mediana de apenas 8 palabras por frase (entre 2 y 16 palabras).",
        "Alta ambigüedad comercial: La palabra «tienen» aparece en 10 intenciones diferentes.",
        "Conclusión de negocio: Un bot genérico confunde las intenciones si no cuenta con un pipeline adaptado quirúrgicamente al dominio textil."
    ]
    for b in b_eda:
        p_b = tf_desc.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(3)

    # =========================================================================
    # SLIDE 3: LA SOLUCIÓN EN ACCIÓN: PRUEBA Y PIPELINE NLP
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_bg(slide3, LIGHT_BG)
    add_header(slide3, "DEMOSTRACIÓN Y FLUJO TÉCNICO", 
               "LA SOLUCIÓN EN ACCIÓN: PRUEBA Y PIPELINE NLP",
               "¿Qué se busca? Clasificar en 14 intenciones textiles y consultar inventario real en <300ms sin alucinaciones.")

    # Top: Pipeline Diagram (Image3 / pipeline_diagram.png)
    pipe_y = Inches(1.68)
    pipe_w = Inches(11.733)
    if os.path.exists(img_pipe):
        slide3.shapes.add_picture(img_pipe, Inches(0.8), pipe_y, width=pipe_w)

    # Bottom Area: Real App Test Images (image7.png and image8.png) + "Qué se busca" Card
    bot_y = Inches(3.4)
    # Image 7 (Fases 1 a 3)
    if os.path.exists(img_ui1):
        slide3.shapes.add_picture(img_ui1, Inches(0.8), bot_y, height=Inches(3.7))

    # Image 8 (Fases 4 a 6)
    if os.path.exists(img_ui2):
        slide3.shapes.add_picture(img_ui2, Inches(4.3), bot_y, height=Inches(3.7))

    # Right Card: "¿Qué se busca en la prueba?"
    card_info_x = Inches(7.8)
    card_info_w = Inches(4.733)
    add_card(slide3, card_info_x, bot_y, card_info_w, Inches(3.7), bg_color=WHITE, border_color=PRIMARY)
    
    tb_info = slide3.shapes.add_textbox(card_info_x + Inches(0.2), bot_y + Inches(0.15), card_info_w - Inches(0.4), Inches(3.4))
    tf_info = tb_info.text_frame
    tf_info.word_wrap = True

    p = tf_info.paragraphs[0]
    p.text = "¿Qué se busca en la prueba del producto?"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    test_bullets = [
        "Prueba en Vivo (<300 ms): El cliente consulta por voz o texto: «¿Cuál es el producto más vendido?».",
        "Paso a Paso Transparente: El pipeline ejecuta Normalización → Tokenización → Stop Words → Lematización con datos reales de la API.",
        "Certeza Matemática (98.5%): El clasificador detecta la intención exacta (productos_mas_vendidos) con confianza total.",
        "Conexión con Inventario Real: La consulta golpea la base de datos PostgreSQL y devuelve la prenda más vendida de inmediato.",
        "Regla de Confianza (>0.60): Si la certeza estuviera bajo el umbral, el bot responde que no entendió en vez de inventar datos."
    ]
    for b in test_bullets:
        p_b = tf_info.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(4)

    # =========================================================================
    # SLIDE 4: PILAR 1 - FRONTEND, NORMALIZACIÓN Y TOKENIZACIÓN (CARMEN)
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_bg(slide4, LIGHT_BG)
    add_header(slide4, "PILAR 1: EXPERIENCIA Y CAPTURA LINGÜÍSTICA (CARMEN)", 
               "FRONTEND, NORMALIZACIÓN Y TOKENIZACIÓN",
               "Captura quirúrgica del lenguaje de compra retail sin romper precios ni tallas.")

    col4_w = Inches(5.7)
    # Left Card: Frontend & Voice
    add_card(slide4, Inches(0.8), Inches(1.8), col4_w, Inches(5.1), bg_color=WHITE, border_color=PRIMARY)
    tb_c1 = slide4.shapes.add_textbox(Inches(1.0), Inches(1.95), col4_w - Inches(0.4), Inches(4.7))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "1. Frontend en React 18, Voz y Asistente Visual"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    b_c1 = [
        "¿Por qué React 18 y no Angular o Vue?: React 18 ofrece Virtual DOM concurrente, permitiendo actualizar el chat e inferir con la API sin congelar la pantalla. Angular agregaría sobrecarga excesiva de código innecesario.",
        "Empaquetado ultrarrápido con Vite: Carga instantánea con ES Modules nativos sin costo de servidores SSR.",
        "Voz Nativa (Web Speech API): webkitSpeechRecognition para Speech-to-Text en español y window.speechSynthesis para lectura hablada. Cero facturas de APIs externas como Whisper.",
        "Esfera Interactiva (AssistantOrb en CSS3):",
        "  • Forma 3D: border-radius: 50% con radial-gradient excéntrico (35% 30%), punto especular elíptico y onda interior en conic-gradient.",
        "  • Animación Fluida: @keyframes orbFloat y orbGlow en reposo; pulsación listeningPulse y processingPulse al hablar o procesar, ejecutadas por GPU sin recargar el procesador."
    ]
    for b in b_c1:
        p_b = tf_c1.add_paragraph()
        p_b.text = ("• " if not b.startswith("  •") else "") + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED if not b.startswith("Esfera") else TEXT_MAIN
        p_b.font.bold = b.startswith("Esfera")
        p_b.space_before = Pt(4)

    # Right Card: Normalización y Tokenización
    add_card(slide4, Inches(6.8), Inches(1.8), col4_w, Inches(5.1), bg_color=WHITE, border_color=CYAN)
    tb_c2 = slide4.shapes.add_textbox(Inches(7.0), Inches(1.95), col4_w - Inches(0.4), Inches(4.7))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "2. Normalización y Tokenización por Regex Retail"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = CYAN

    b_c2 = [
        "¿Por qué Regex adaptada al dominio?: En retail, los números son atributos comerciales críticos (tallas y precios). Los tokenizadores estándar los descartan o rompen.",
        "Al Normalizar: Se eliminan URLs, correos, menciones y emojis, pero SE CONSERVAN números, decimales ('12.50'), tallas compuestas ('s/m', 'talla-m') y la letra 'ñ'. Conservar números evita cegar al bot para cotizar.",
        "Al Tokenizar: Un split() tradicional falla ante la jerga de chat ('100bs en talla-m'). Nuestra expresión regular descompone con precisión quirúrgica:",
        "  ➔ '100bs' se separa en [100, bs]",
        "  ➔ 'talla-m' se separa en [talla, m]",
        "Impacto Comercial: Permite que el backend extraiga el precio '100' y la talla 'm' para verificar directamente en PostgreSQL.",
        "Principio DRY: Centralizado en TextPreprocessor. El backend y la API consumen exactamente la misma clase que el entrenamiento."
    ]
    for b in b_c2:
        p_b = tf_c2.add_paragraph()
        p_b.text = ("• " if not b.startswith("  ➔") else "") + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED if not b.startswith("  ➔") else PRIMARY
        p_b.font.bold = b.startswith("  ➔")
        p_b.space_before = Pt(4)

    # =========================================================================
    # SLIDE 5: PILAR 2 - STOP WORDS Y LEMATIZACIÓN (FERNANDO)
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_bg(slide5, LIGHT_BG)
    add_header(slide5, "PILAR 2: INTELIGENCIA SEMÁNTICA (FERNANDO)", 
               "STOP WORDS DE NEGOCIO Y LEMATIZACIÓN",
               "El gran salto de +8.5 puntos en F1 macro y transparencia auditable para la gerencia.")

    # Left Side: Real F1 Comparison Chart (image5.png)
    f1_w = Inches(6.0)
    add_card(slide5, Inches(0.8), Inches(1.8), f1_w, Inches(5.1), bg_color=WHITE, border_color=GREEN)
    if os.path.exists(img_f1):
        slide5.shapes.add_picture(img_f1, Inches(0.9), Inches(2.0), width=f1_w - Inches(0.2))

    tb_f1_note = slide5.shapes.add_textbox(Inches(1.0), Inches(4.3), f1_w - Inches(0.4), Inches(2.4))
    tf_f1_note = tb_f1_note.text_frame
    tf_f1_note.word_wrap = True
    p = tf_f1_note.paragraphs[0]
    p.text = "Validación Cruzada Estratificada (5 particiones):"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = GREEN

    f1_bullets = [
        "Stop Words Genéricas (spaCy): 0.756 F1 Macro.",
        "Stop Words Ajustadas al Retail: 0.841 F1 Macro (+8.5 puntos).",
        "Lema (0.841) vs Stem (0.844): Empate técnico (desviación ±0.02).",
        "Regresión Logística supera a Naive Bayes en todas las configuraciones."
    ]
    for b in f1_bullets:
        p_b = tf_f1_note.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(3)

    # Right Side: Justificación de Ingeniería para el Negocio
    right_sw_x = Inches(7.1)
    right_sw_w = Inches(5.433)
    add_card(slide5, right_sw_x, Inches(1.8), right_sw_w, Inches(5.1), bg_color=WHITE, border_color=BORDER_COLOR)

    tb_sw_exp = slide5.shapes.add_textbox(right_sw_x + Inches(0.2), Inches(1.95), right_sw_w - Inches(0.4), Inches(4.7))
    tf_sw_exp = tb_sw_exp.text_frame
    tf_sw_exp.word_wrap = True

    p = tf_sw_exp.paragraphs[0]
    p.text = "Decisiones Estratégicas de Vocabulario:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_MAIN

    bullets_sw_exp = [
        "Peligro de Stop Words Estándar: spaCy borra palabras como 'no', 'sin', 'más', 'cuánto', 'hay'. Si el sistema borra 'sin', '¿tienen poleras sin stock?' se clasifica como consulta normal.",
        "Ajuste al Dominio Retail: Retuvimos 35 palabras vitales de decisión comercial y añadimos muletillas de chat ('porfa', 'oye').",
        "Impacto en Ventas: 'productos_mas_vendidos' subió +25 puntos y 'consultar_stock' +20 puntos en F1.",
        "Lematización frente a Stemming: Aunque empatan estadísticamente, se eligió lematización con spaCy por INTERPRETABILIDAD.",
        "Auditoría para el Comprador: El dueño de la tienda puede ver palabras reales en español en el panel del frontend ('compraría' → 'comprar') en lugar de raíces truncadas artificiales.",
        "Correcciones de Chat: Diccionario custom para modismos de mensajería ('hola' → 'holar', 'recomiendas' → 'recomiendir')."
    ]
    for b in bullets_sw_exp:
        p_b = tf_sw_exp.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(4)

    # =========================================================================
    # SLIDE 6: PILAR 3 - N-GRAMAS, TF-IDF Y DATOS REALES (RAMIRO)
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_bg(slide6, LIGHT_BG)
    add_header(slide6, "PILAR 3: CONTEXTO Y VELOCIDAD (RAMIRO)", 
               "N-GRAMAS, VECTORIZACIÓN Y DATOS EN TIEMPO REAL",
               "Captura de frases compuestas de venta y conexión directa a PostgreSQL sin servidores costosos.")

    col6_w = Inches(5.7)
    # Left Card: N-Grams & TF-IDF
    add_card(slide6, Inches(0.8), Inches(1.8), col6_w, Inches(5.1), bg_color=WHITE, border_color=PRIMARY)
    tb_r1 = slide6.shapes.add_textbox(Inches(1.0), Inches(1.95), col6_w - Inches(0.4), Inches(4.7))
    tf_r1 = tb_r1.text_frame
    tf_r1.word_wrap = True
    p = tf_r1.paragraphs[0]
    p.text = "1. N-Gramas (1, 2) y TF-IDF Sublineal"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    b_r1 = [
        "Limitación de Unigramas: Una palabra aislada como 'stock' es ambigua. Los unigramas pierden el contexto asociativo.",
        "El Poder de los Bigramas: Capturan la intención semántica compuesta propia del retail: 'sin stock' (negación), 'talla m' (especificación), 'más vendido' (catálogo).",
        "TF-IDF Sublineal (sublinear_tf=True): Amortigua la influencia de términos ultra-frecuentes como 'tienen' (presente en 10 clases), permitiendo que destaquen las palabras clave.",
        "Eficiencia de Cómputo: Procesamiento en CPU en menos de 5 milisegundos. A diferencia de los LLMs, no requiere servidores GPU de cientos de dólares al mes."
    ]
    for b in b_r1:
        p_b = tf_r1.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(6)

    # Right Card: Backend FastAPI + PostgreSQL
    add_card(slide6, Inches(6.8), Inches(1.8), col6_w, Inches(5.1), bg_color=WHITE, border_color=CYAN)
    tb_r2 = slide6.shapes.add_textbox(Inches(7.0), Inches(1.95), col6_w - Inches(0.4), Inches(4.7))
    tf_r2 = tb_r2.text_frame
    tf_r2.word_wrap = True
    p = tf_r2.paragraphs[0]
    p.text = "2. FastAPI, Base de Datos y 136 Pruebas"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = CYAN

    b_r2 = [
        "Backend en FastAPI: API asíncrona de alto rendimiento validada con esquemas Pydantic y documentación OpenAPI interactiva (/docs).",
        "Conexión Real a PostgreSQL 16: Base de datos estructurada con tablas de productos, ventas y tiendas, poblada con catálogo real de Amazon Fashion (8.000 prendas y 15.000 transacciones).",
        "Control Estricto de Estados HTTP: Bloqueo de entradas corruptas (HTTP 422 para textos vacíos o >500 caracteres; HTTP 400 para formatos incorrectos).",
        "136 Pruebas Automatizadas con pytest: Cobertura total de pipeline NLP, endpoints de inventario y respuestas de negocio. Cero tolerancia a fallos en producción."
    ]
    for b in b_r2:
        p_b = tf_r2.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED
        p_b.space_before = Pt(6)

    # =========================================================================
    # SLIDE 7: PILAR 4 - MODELO Y CERO ALUCINACIONES (JORGE)
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_bg(slide7, LIGHT_BG)
    add_header(slide7, "PILAR 4: EL CEREBRO MATEMÁTICO (JORGE)", 
               "MODELO DE CLASIFICACIÓN Y CERO ALUCINACIONES",
               "Regresión Logística superior, umbral estricto de certeza y detector fuera de dominio.")

    # Left Side: Confusion Matrix Image (image6.png)
    cm_w = Inches(5.5)
    add_card(slide7, Inches(0.8), Inches(1.8), cm_w, Inches(5.1), bg_color=WHITE, border_color=PRIMARY)
    if os.path.exists(img_conf):
        slide7.shapes.add_picture(img_conf, Inches(1.0), Inches(2.0), width=cm_w - Inches(0.4))

    tb_cm_lbl = slide7.shapes.add_textbox(Inches(1.0), Inches(6.2), cm_w - Inches(0.4), Inches(0.6))
    tf_cm_lbl = tb_cm_lbl.text_frame
    p = tf_cm_lbl.paragraphs[0]
    p.text = "Matriz de Confusión: Regresión Logística (Conjunto de Prueba)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    # Right Side: Modelo, Umbral 0.60 y OOD
    right_m_x = Inches(6.6)
    right_m_w = Inches(5.933)
    add_card(slide7, right_m_x, Inches(1.8), right_m_w, Inches(5.1), bg_color=WHITE, border_color=BORDER_COLOR)

    tb_m = slide7.shapes.add_textbox(right_m_x + Inches(0.2), Inches(1.95), right_m_w - Inches(0.4), Inches(4.7))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True

    p = tf_m.paragraphs[0]
    p.text = "Evaluación Empírica y Blindaje Empresarial:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_MAIN

    bullets_m = [
        "Regresión Logística Ganadora: Exactitud 81.7% y F1 0.818 en prueba (84.1% CV), superando a Naive Bayes (77.7% / 0.801 CV).",
        "¿Por qué es superior?: Maneja de forma óptima matrices dispersas de alta dimensionalidad de TF-IDF y no asume independencia ingenua entre palabras.",
        "Regla de Oro: Umbral de Confianza 0.60:",
        "  ➔ Calibración Probabilística Real: A diferencia de Naive Bayes que polariza a 0 o 1, la Regresión Logística produce probabilidades reales.",
        "  ➔ Cero Alucinaciones: Si la confianza calculada es < 0.60, responde: «No entendí con certeza, ¿podrías reformular?». Protege la reputación del negocio.",
        "Detector Fuera de Dominio (OOD): Calibrado con 25.538 frases de Amazon MASSIVE y Bitext. RECHAZA EL 84% DE CONSULTAS AJENAS (política, tareas, deportes), enfocando el sistema exclusivamente en vender."
    ]
    for b in bullets_m:
        p_b = tf_m.add_paragraph()
        p_b.text = ("• " if not b.startswith("  ➔") else "") + b
        p_b.font.name = "Segoe UI"
        p_b.font.size = Pt(9.5)
        p_b.font.color.rgb = TEXT_MUTED if not b.startswith("  ➔") else GREEN
        p_b.font.bold = b.startswith("  ➔") or b.startswith("Regla de Oro")
        p_b.space_before = Pt(3.5)

    # =========================================================================
    # SLIDE 8: RETORNO DE INVERSIÓN (ROI) Y CIERRE COMERCIAL
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_bg(slide8, DARK_BG)
    add_header(slide8, "EL IMPACTO FINANCIERO", 
               "RETORNO DE INVERSIÓN (ROI) Y DESPLIEGUE COMERCIAL",
               "Un activo tecnológico listo para operar, facturar y fidelizar a sus clientes desde el primer minuto.", is_dark=True)

    # 3 ROI Cards
    card_roi_w = Inches(3.7)
    card_roi_gap = Inches(0.3)
    card_roi_y = Inches(1.8)
    card_roi_h = Inches(3.4)

    roi_items = [
        ("Reducción de Costos: 75%", 
         "Automatiza más de 8 de cada 10 consultas repetitivas de chat sin necesidad de contratar operadores para turnos nocturnos o fines de semana.", GREEN),
        ("Cero Facturas de Tokens", 
         "A diferencia de soluciones comerciales atadas a OpenAI o Google Cloud que cobran por cada palabra, nuestro pipeline corre en infraestructura propia con costo cero.", CYAN),
        ("Despliegue Inmediato (1 Comando)", 
         "Arquitectura completamente dockerizada (docker compose up --build). Frontend, API FastAPI y base de datos PostgreSQL listos para operar en minutos.", PRIMARY)
    ]

    for i, (title, desc, accent) in enumerate(roi_items):
        cx = Inches(0.8) + i * (card_roi_w + card_roi_gap)
        add_card(slide8, cx, card_roi_y, card_roi_w, card_roi_h, bg_color=DARK_CARD, border_color=accent)
        tb = slide8.shapes.add_textbox(cx + Inches(0.2), card_roi_y + Inches(0.25), card_roi_w - Inches(0.4), card_roi_h - Inches(0.5))
        tf_r = tb.text_frame
        tf_r.word_wrap = True

        p_t = tf_r.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = WHITE

        p_d = tf_r.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = RGBColor(203, 213, 225)
        p_d.space_before = Pt(12)

    # Bottom Pitch Banner
    bot_banner = add_card(slide8, Inches(0.8), Inches(5.5), Inches(11.733), Inches(1.4), bg_color=DARK_CARD, border_color=CYAN)
    tb_bb = slide8.shapes.add_textbox(Inches(1.1), Inches(5.6), Inches(11.133), Inches(1.2))
    tf_bb = tb_bb.text_frame
    tf_bb.word_wrap = True

    p_bb = tf_bb.paragraphs[0]
    p_bb.text = "«Ingeniero: No le ofrecemos código suelto ni un experimento de laboratorio; le entregamos un activo comercial listo para operar, facturar y garantizar la satisfacción de sus clientes con existencias reales y cero alucinaciones.»"
    p_bb.font.name = "Segoe UI"
    p_bb.font.size = Pt(12)
    p_bb.font.bold = True
    p_bb.font.color.rgb = CYAN

    p_bb2 = tf_bb.add_paragraph()
    p_bb2.text = "Equipo de Ingeniería: Aranibar Fernandez Carmen · Calani Garcia Fernando · Gonzales Terrazas Ramiro · Rojas Farell Jorge"
    p_bb2.font.name = "Segoe UI"
    p_bb2.font.size = Pt(11)
    p_bb2.font.color.rgb = WHITE
    p_bb2.space_before = Pt(6)

    out_file = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\Presentacion_Final_8_Diapositivas.pptx"
    prs.save(out_file)
    print(f"New Presentation successfully generated at: {out_file}")

if __name__ == "__main__":
    build_presentation()
