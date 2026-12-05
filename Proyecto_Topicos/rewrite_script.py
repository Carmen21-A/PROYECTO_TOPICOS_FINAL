# -*- coding: utf-8 -*-
import sys
import io

# Rewrite the entire generator cleanly
script = u"""# -*- coding: utf-8 -*-
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BG    = RGBColor(10,  14,  23)
CARD  = RGBColor(18,  25,  42)
CARD2 = RGBColor(25,  35,  58)
DGRAY = RGBColor(71,  85, 105)
MGRAY = RGBColor(148,163, 184)
LGRAY = RGBColor(226,232, 240)
WHITE = RGBColor(255,255, 255)
CYAN  = RGBColor(56, 189, 248)
GREEN = RGBColor(52, 211, 153)
AMBER = RGBColor(251,191,  36)
ROSE  = RGBColor(251,113, 133)

W = Inches(13.333)
H = Inches(7.5)


def new_prs():
    prs = pptx.Presentation()
    prs.slide_width  = W
    prs.slide_height = H
    return prs

def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])

def bg(slide):
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    r.fill.solid()
    r.fill.fore_color.rgb = BG
    r.line.fill.background()

def rect(slide, l, t, w, h, fill=None, border=None, bw=1.0, rounded=True):
    if fill is None: fill = CARD
    if border is None: border = DGRAY
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(kind, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if border:
        s.line.color.rgb = border
        s.line.width = Pt(bw)
    else:
        s.line.fill.background()
    return s

def tx(slide, l, t, w, h, text, size=14, bold=False, color=None,
       align=PP_ALIGN.LEFT, wrap=True, name="Segoe UI"):
    if color is None: color = WHITE
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = name
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb

def hline(slide, y, color=None):
    if color is None: color = DGRAY
    ln = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                Inches(0.8), y, Inches(11.733), Pt(0.8))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()

def header(slide, badge, title, sub, accent=None):
    if accent is None: accent = CYAN
    tx(slide, Inches(0.8), Inches(0.33), Inches(11.5), Inches(0.28),
       badge.upper(), size=9, bold=True, color=accent)
    tx(slide, Inches(0.8), Inches(0.60), Inches(11.5), Inches(0.60),
       title, size=20, bold=True, color=WHITE)
    tx(slide, Inches(0.8), Inches(1.22), Inches(11.5), Inches(0.35),
       sub, size=11, color=MGRAY)
    hline(slide, Inches(1.60))

def pill(slide, l, t, w, h, label, num, color=None):
    if color is None: color = CYAN
    rect(slide, l, t, w, h, fill=CARD2, border=color, bw=1.5)
    tx(slide, l, t + Inches(0.15), w, Inches(0.9),
       num, size=36, bold=True, color=color, align=PP_ALIGN.CENTER)
    tx(slide, l, t + Inches(0.95), w, Inches(0.55),
       label, size=11, bold=False, color=LGRAY, align=PP_ALIGN.CENTER)

def step_box(slide, l, t, w, h, icon, title, body, accent=None):
    if accent is None: accent = CYAN
    rect(slide, l, t, w, h, fill=CARD2, border=accent, bw=1.3)
    if icon:
        tx(slide, l + Inches(0.12), t + Inches(0.14), Inches(0.6), Inches(0.5),
           icon, size=20, align=PP_ALIGN.CENTER)
        body_x = l + Inches(0.75)
        body_w = w - Inches(0.9)
    else:
        body_x = l + Inches(0.15)
        body_w = w - Inches(0.3)
    tx(slide, body_x, t + Inches(0.14), body_w, Inches(0.32),
       title, size=11, bold=True, color=WHITE)
    tx(slide, body_x, t + Inches(0.46), body_w, h - Inches(0.6),
       body, size=10, color=LGRAY, wrap=True)

def chip(slide, l, t, text, color=None):
    if color is None: color = GREEN
    rect(slide, l, t, Inches(1.1), Inches(0.4), fill=CARD2, border=color, bw=1.2, rounded=True)
    tx(slide, l, t, Inches(1.1), Inches(0.4), text,
       size=11, bold=True, color=color, align=PP_ALIGN.CENTER)


# =============================================================================
# SLIDE 1: PORTADA + PROBLEMA
# =============================================================================
def slide1(prs):
    s = blank(prs)
    bg(s)

    tx(s, Inches(0.8), Inches(0.28), Inches(11.5), Inches(0.3),
       "UNIVERSIDAD AUTONOMA GABRIEL RENE MORENO  |  Topicos Avanzados de Programacion",
       size=10, color=MGRAY)
    tx(s, Inches(0.8), Inches(0.52), Inches(11.5), Inches(0.28),
       "Docente: MSc. Ing. Kawaida Villegas Kenji  |  Gestion 2 - 2026",
       size=9.5, bold=True, color=CYAN)

    rect(s, Inches(0.8), Inches(1.0), Inches(11.733), Inches(1.75),
         fill=RGBColor(14, 20, 36), border=ROSE, bw=1.5)
    tx(s, Inches(1.1), Inches(1.1), Inches(11.1), Inches(0.42),
       "Mientras atiende el mostrador...", size=13, color=ROSE, bold=True)
    tx(s, Inches(1.1), Inches(1.52), Inches(11.1), Inches(0.72),
       "Tienen en talla M?   Cuanto cuesta?   Aceptan QR?   Cuanto tarda el envio?",
       size=16, bold=True, color=WHITE)

    tx(s, Inches(0.8), Inches(2.88), Inches(11.733), Inches(0.5),
       "10 minutos sin respuesta = cliente perdido para siempre.",
       size=18, bold=True, color=AMBER, align=PP_ALIGN.CENTER)

    pains = [
        ("70%", "Consultas\nRepetitivas",
         "Vendedores pierden ventas\\npresenciales por responder\\nWhatsApp sin parar."),
        ("24/7", "Personal No\\nEs la Solucion",
         "Contratar agentes para\\natender chats destruye\\nlos margenes de ganancia."),
        ("IA\\nGenerica", "Alucina\\ny Cobra",
         "Inventan precios y confirman\\nstock agotado. Dano directo\\na la reputacion comercial."),
    ]
    pw = Inches(3.6); ph = Inches(2.65); gap = Inches(0.37); px = Inches(0.8)
    for i, (num, title, body) in enumerate(pains):
        cx = px + i * (pw + gap)
        rect(s, cx, Inches(3.5), pw, ph, fill=CARD2, border=ROSE, bw=1.2)
        tx(s, cx, Inches(3.57), pw, Inches(0.75), num,
           size=26, bold=True, color=ROSE, align=PP_ALIGN.CENTER)
        tx(s, cx + Inches(0.2), Inches(4.3), pw - Inches(0.4), Inches(0.55),
           title, size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        tx(s, cx + Inches(0.2), Inches(4.85), pw - Inches(0.4), Inches(1.1),
           body.replace("\\n", "\\n"), size=10.5, color=LGRAY, wrap=True, align=PP_ALIGN.CENTER)

    tx(s, Inches(0.8), Inches(6.42), Inches(11.733), Inches(0.65),
       "VESTIA - La solucion definitiva al dilema del comercio digital textil.",
       size=15, bold=True, color=CYAN, align=PP_ALIGN.CENTER)


# =============================================================================
# SLIDE 2: VESTIA - PILAR COMERCIAL (KPIs + BENEFICIOS)
# =============================================================================
def slide2(prs):
    s = blank(prs)
    bg(s)
    header(s, "VESTIA - ASISTENTE VIRTUAL INTELIGENTE PARA TIENDAS DE ROPA",
           "RESPUESTA INMEDIATA  |  DATOS REALES  |  CERO ALUCINACIONES",
           "14 intenciones de compra clasificadas  |  Inventario en tiempo real  |  Sin costos de APIs externas.",
           accent=CYAN)

    kpis = [
        (Inches(0.8),  "< 300 ms",  "Respuesta\\nal cliente",   CYAN),
        (Inches(3.95), "14",        "Intenciones\\nde compra",  GREEN),
        (Inches(7.1),  "1,120",     "Consultas de\\nentrenamiento", AMBER),
        (Inches(10.25),"0",         "Alucinaciones\\nen produccion", ROSE),
    ]
    kw = Inches(2.75); kh = Inches(1.65)
    for l, num, lbl, c in kpis:
        pill(s, l, Inches(1.78), kw, kh, lbl.replace("\\n", "\\n"), num, color=c)

    benefits = [
        (CYAN,  "Texto o Voz Nativa",
                "Atiende por WhatsApp, web y voz\\nsin costo de APIs externas."),
        (GREEN, "Inventario en Tiempo Real",
                "Consulta PostgreSQL en vivo.\\nNunca confirma stock falso."),
        (ROSE,  "Detector Anti-Alucinacion",
                "Si la confianza es baja, deriva.\\nJamas inventa datos."),
        (AMBER, "Sin GPU - Sin Suscripcion",
                "CPU ordinaria. < 5 ms.\\nSin pago por consulta."),
        (CYAN,  "Multi-canal",
                "Un solo motor para todos\\ntus canales de venta digital."),
        (GREEN, "Panel Auditable",
                "El dueno ve como se procesa\\ncada mensaje en pantalla."),
    ]
    bw = Inches(3.6); bh = Inches(1.65); bg_gap = Inches(0.37)
    for i, (c, title, body) in enumerate(benefits):
        col = i % 3; row = i // 3
        l = Inches(0.8) + col * (bw + bg_gap)
        t = Inches(3.72) + row * (bh + Inches(0.18))
        step_box(s, l, t, bw, bh, "", title, body.replace("\\n", "\\n"), accent=c)


# =============================================================================
# SLIDE 3: DEMO EN VIVO
# =============================================================================
def slide3(prs):
    s = blank(prs)
    bg(s)

    rect(s, Inches(2.5), Inches(1.5), Inches(8.333), Inches(2.0),
         fill=RGBColor(14, 24, 44), border=CYAN, bw=2.0)
    tx(s, Inches(2.5), Inches(1.6), Inches(8.333), Inches(0.72),
       "V E S T I A", size=46, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    tx(s, Inches(2.5), Inches(2.32), Inches(8.333), Inches(0.9),
       "Asistente Virtual Inteligente para Tiendas de Ropa",
       size=14, color=CYAN, align=PP_ALIGN.CENTER)

    tx(s, Inches(0.8), Inches(3.78), Inches(11.733), Inches(0.5),
       "DEMO EN VIVO", size=20, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    tx(s, Inches(2.0), Inches(4.35), Inches(9.333), Inches(0.42),
       "Escriba o diga una consulta como lo haria cualquier cliente...",
       size=14, color=LGRAY, align=PP_ALIGN.CENTER)

    examples = [
        "Tienen jeans en talla 32?",
        "Cuanto cuesta la polera negra?",
        "Hasta que hora atienden?",
        "Aceptan QR?",
    ]
    chip_w = Inches(2.65); chip_h = Inches(0.52); chip_gap = Inches(0.22)
    total_w = len(examples) * chip_w + (len(examples)-1) * chip_gap
    start_x = (W - total_w) / 2
    for i, ex in enumerate(examples):
        l = start_x + i * (chip_w + chip_gap)
        rect(s, l, Inches(5.1), chip_w, chip_h, fill=CARD2, border=CYAN, bw=1.0)
        tx(s, l, Inches(5.1), chip_w, chip_h, ex,
           size=9.5, color=LGRAY, align=PP_ALIGN.CENTER)

    tx(s, Inches(0.8), Inches(6.75), Inches(11.733), Inches(0.4),
       "El sistema identifica la intencion, consulta el inventario y responde con datos reales - en milisegundos.",
       size=11, color=MGRAY, align=PP_ALIGN.CENTER)


# =============================================================================
# SLIDE 4: PIPELINE VISUAL (TRANSICION)
# =============================================================================
def slide4(prs):
    s = blank(prs)
    bg(s)
    header(s, "ARQUITECTURA DE VESTIA - CUATRO CAPAS EN CADENA",
           "Como logra precision quirurgica sin inventar nada",
           "Cada capa filtra, enriquece y transforma el mensaje del cliente antes de dar una respuesta.",
           accent=CYAN)

    steps = [
        ("CAPA 1\\nComprension",   "Normaliza y tokeniza\\nel texto crudo.\\n(Carmen)",       CYAN),
        ("CAPA 2\\nFiltrado",      "Elimina ruido, reduce\\ncada palabra a su raiz.\\n(Fernando)", GREEN),
        ("CAPA 3\\nRepresentacion","Convierte el texto en\\nvectores numericos.\\n(Ramiro)",   AMBER),
        ("CAPA 4\\nDecision",      "Clasifica la intencion\\ny consulta inventario.\\n(Jorge)", ROSE),
    ]
    bw = Inches(2.4); bh = Inches(3.6); gap = Inches(0.5)
    total = len(steps) * bw + (len(steps)-1) * gap
    sx = (W - total) / 2
    ty = Inches(2.0)

    icons = ["LIMPIEZA", "FILTRO", "NUMEROS", "CEREBRO"]
    for i, ((title, body, color), icon) in enumerate(zip(steps, icons)):
        l = sx + i * (bw + gap)
        rect(s, l, ty, bw, bh, fill=CARD2, border=color, bw=2.0)
        tx(s, l, ty + Inches(0.2), bw, Inches(0.4), icon,
           size=11, bold=True, color=color, align=PP_ALIGN.CENTER)
        tx(s, l, ty + Inches(0.65), bw, Inches(0.75),
           title.replace("\\n", "\\n"), size=13, bold=True, color=color, align=PP_ALIGN.CENTER)
        tx(s, l + Inches(0.15), ty + Inches(1.45), bw - Inches(0.3), Inches(1.9),
           body.replace("\\n", "\\n"), size=11, color=LGRAY, align=PP_ALIGN.CENTER, wrap=True)
        if i < len(steps) - 1:
            ax = l + bw + Inches(0.08)
            ay = ty + bh / 2 - Inches(0.18)
            tx(s, ax, ay, Inches(0.42), Inches(0.4), "->",
               size=18, bold=True, color=MGRAY, align=PP_ALIGN.CENTER)

    rect(s, Inches(0.8), Inches(5.85), Inches(11.733), Inches(0.75),
         fill=RGBColor(14, 24, 44), border=GREEN, bw=1.5)
    tx(s, Inches(0.8), Inches(5.9), Inches(11.733), Inches(0.65),
       "Resultado: Respuesta correcta + datos del inventario real, en menos de 300 ms.",
       size=15, bold=True, color=GREEN, align=PP_ALIGN.CENTER)


# =============================================================================
# SLIDE 5: CARMEN - NORMALIZACION Y TOKENIZACION
# =============================================================================
def slide5(prs):
    s = blank(prs)
    bg(s)
    header(s, "CAPA 1 - COMPRENSION DEL LENGUAJE  |  CARMEN ARANIBAR",
           "Como entiende VESTIA lo que escribe un cliente real",
           "Expresiones regulares ajustadas al dominio del retail textil - captura tallas, precios y estructura del mensaje.",
           accent=CYAN)

    lx = Inches(0.8); lw = Inches(5.9); ty = Inches(1.75)

    # Entrada cruda
    rect(s, lx, ty, lw, Inches(0.75), fill=RGBColor(40, 15, 20), border=ROSE, bw=1.3)
    tx(s, lx + Inches(0.15), ty + Inches(0.08), lw - Inches(0.3), Inches(0.3),
       "LO QUE LLEGA:", size=10, bold=True, color=ROSE)
    tx(s, lx + Inches(0.15), ty + Inches(0.38), lw - Inches(0.3), Inches(0.33),
       "Tienen JEANS en Talla-M a 100Bs? :D https://tienda.com",
       size=11, bold=True, color=WHITE, name="Consolas")

    tx(s, lx, ty + Inches(0.78), lw, Inches(0.3),
       "v  NORMALIZACION  v",
       size=10, bold=True, color=CYAN, align=PP_ALIGN.CENTER)

    # Normalizado
    rect(s, lx, ty + Inches(1.1), lw, Inches(0.72), fill=CARD2, border=CYAN, bw=1.2)
    tx(s, lx + Inches(0.15), ty + Inches(1.15), lw - Inches(0.3), Inches(0.28),
       "NORMALIZADO:", size=10, bold=True, color=CYAN)
    tx(s, lx + Inches(0.15), ty + Inches(1.43), lw - Inches(0.3), Inches(0.33),
       "tienen jeans en talla-m a 100bs",
       size=11, bold=True, color=WHITE, name="Consolas")

    tx(s, lx, ty + Inches(1.85), lw, Inches(0.3),
       "v  TOKENIZACION  v",
       size=10, bold=True, color=GREEN, align=PP_ALIGN.CENTER)

    # Tokens
    rect(s, lx, ty + Inches(2.18), lw, Inches(0.9), fill=CARD2, border=GREEN, bw=1.2)
    tx(s, lx + Inches(0.15), ty + Inches(2.22), lw - Inches(0.3), Inches(0.28),
       "TOKENS:", size=10, bold=True, color=GREEN)
    chips_list = ["tienen", "jeans", "talla", "m", "100", "bs"]
    cw = Inches(0.85); cx_ = lx + Inches(0.15)
    for i, c_text in enumerate(chips_list):
        chip(s, cx_ + i * (cw + Inches(0.06)), ty + Inches(2.52), c_text, color=GREEN)

    # Tabla comparativa
    table_y = ty + Inches(3.3)
    rect(s, lx, table_y, lw, Inches(2.8), fill=CARD, border=DGRAY, bw=1.0)

    col_xs = [lx + Inches(0.1), lx + Inches(1.75), lx + Inches(3.45)]
    col_ws = [Inches(1.6), Inches(1.65), Inches(2.4)]
    headers_t = ["Lo que escribe", "Sin VESTIA", "Con VESTIA"]
    hcolors = [MGRAY, ROSE, GREEN]
    for cx_, cw_, ht, hc in zip(col_xs, col_ws, headers_t, hcolors):
        tx(s, cx_, table_y + Inches(0.1), cw_, Inches(0.3), ht,
           size=9.5, bold=True, color=hc)

    rows = [
        ("JEANS",        "jean / jean's (roto)",  "jeans (siempre igual)"),
        ("Talla-M",      "tallaim (token roto)",   "talla + m (separado)"),
        ("100Bs",        "descartado",             "100 + bs (conservado)"),
        (":D http://...", "contamina el modelo",   "eliminado silenciosamente"),
    ]
    row_h = Inches(0.56)
    for ri, (a, b, c) in enumerate(rows):
        ry = table_y + Inches(0.44) + ri * row_h
        vals = [a, b, c]
        vcolors = [WHITE, ROSE, GREEN]
        for cx_, cw_, v, vc in zip(col_xs, col_ws, vals, vcolors):
            tx(s, cx_, ry, cw_, row_h - Inches(0.06), v,
               size=9, color=vc, name="Consolas")

    # Columna derecha
    rx = Inches(7.0); rw = Inches(6.133)

    rect(s, rx, Inches(1.75), rw, Inches(2.1), fill=CARD2, border=CYAN, bw=1.3)
    tx(s, rx + Inches(0.2), Inches(1.85), rw - Inches(0.4), Inches(0.3),
       "NORMALIZACION - Por que regex propias?", size=12, bold=True, color=CYAN)
    norm_bullets = [
        "Mayusculas, tildes, emojis y URLs: eliminados",
        "Numeros conservados -> 100 Bs y talla 32 son datos de negocio",
        "La 'n~' se preserva -> 'anio' != 'ano' (semantica correcta)",
        "Apostrofo eliminado -> jean's = jeans (consistencia)",
        "s/m respetado como unidad de talla unica",
    ]
    for i, b in enumerate(norm_bullets):
        tx(s, rx + Inches(0.2), Inches(2.18) + i * Inches(0.33),
           rw - Inches(0.4), Inches(0.33), "   " + b, size=10.5, color=LGRAY)

    rect(s, rx, Inches(4.0), rw, Inches(2.1), fill=CARD2, border=GREEN, bw=1.3)
    tx(s, rx + Inches(0.2), Inches(4.1), rw - Inches(0.4), Inches(0.3),
       "TOKENIZACION - Los casos dificiles del retail", size=12, bold=True, color=GREEN)
    tok_rows_data = [
        ("Entrada",    "->", "Tokens resultantes"),
        ("talla-m",   "->", "[ talla ]  [ m ]"),
        ("s/m",        "->", "[ s/m ]  (una sola unidad)"),
        ("100bs",      "->", "[ 100 ]  [ bs ]"),
        ("12.50",      "->", "[ 12.50 ]  (decimal intacto)"),
    ]
    for i, (a, arr, c_text) in enumerate(tok_rows_data):
        ry = Inches(4.42) + i * Inches(0.32)
        bold_a = i == 0
        color_a = MGRAY if i == 0 else WHITE
        color_c = MGRAY if i == 0 else GREEN
        tx(s, rx + Inches(0.2), ry, Inches(1.6), Inches(0.32), a,
           size=10, bold=bold_a, color=color_a, name="Consolas")
        tx(s, rx + Inches(1.85), ry, Inches(0.4), Inches(0.32), arr,
           size=10, color=MGRAY)
        tx(s, rx + Inches(2.3), ry, Inches(3.6), Inches(0.32), c_text,
           size=10, bold=bold_a, color=color_c, name="Consolas")

    rect(s, rx, Inches(6.25), rw, Inches(0.68), fill=RGBColor(14, 30, 24), border=GREEN, bw=1.5)
    tx(s, rx + Inches(0.2), Inches(6.33), rw - Inches(0.4), Inches(0.52),
       "Resultado: Las capas siguientes reciben tokens limpios, coherentes y sin ruido.",
       size=11, bold=True, color=GREEN)


# =============================================================================
# SLIDE 6: FERNANDO - STOP WORDS Y LEMATIZACION
# =============================================================================
def slide6(prs):
    s = blank(prs)
    bg(s)
    header(s, "CAPA 2 - FILTRADO SEMANTICO  |  FERNANDO CALANI",
           "Como se queda solo con las palabras que importan para la venta",
           "Lista de stop words calibrada al negocio textil  ->  +8.5 puntos en F1 macro.",
           accent=GREEN)

    lx = Inches(0.8); lw = Inches(5.9); ty = Inches(1.75)
    cw_chip = Inches(0.78); cx_ = lx + Inches(0.15)

    # Tokens de entrada
    rect(s, lx, ty, lw, Inches(1.05), fill=CARD2, border=CYAN, bw=1.2)
    tx(s, lx + Inches(0.15), ty + Inches(0.1), lw - Inches(0.3), Inches(0.3),
       "TOKENS QUE LLEGAN (desde capa 1):", size=10, bold=True, color=CYAN)
    all_chips_data = [
        ("tienen", False), ("jeans", True), ("en", False),
        ("talla", True), ("m", True), ("a", False), ("100", True), ("bs", True),
    ]
    for i, (c_text, keep) in enumerate(all_chips_data):
        c_color = GREEN if keep else ROSE
        chip(s, cx_ + i * (cw_chip + Inches(0.06)), ty + Inches(0.52), c_text, color=c_color)

    tx(s, lx, ty + Inches(1.1), lw, Inches(0.28),
       "v  FILTRO STOP WORDS  v   (verde = conserva  |  rojo = elimina)",
       size=9.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER)

    rect(s, lx, ty + Inches(1.4), lw, Inches(0.72), fill=CARD2, border=GREEN, bw=1.2)
    tx(s, lx + Inches(0.15), ty + Inches(1.46), lw - Inches(0.3), Inches(0.28),
       "RESULTADO - Solo contenido de negocio:", size=10, bold=True, color=GREEN)
    keep_chips_list = ["tienen", "jeans", "talla", "m", "100", "bs"]
    for i, c_text in enumerate(keep_chips_list):
        chip(s, cx_ + i * (cw_chip + Inches(0.06)), ty + Inches(1.76), c_text, color=GREEN)

    tx(s, lx, ty + Inches(2.16), lw, Inches(0.28),
       "v  LEMATIZACION  v",
       size=10, bold=True, color=AMBER, align=PP_ALIGN.CENTER)

    rect(s, lx, ty + Inches(2.47), lw, Inches(0.9), fill=CARD2, border=AMBER, bw=1.2)
    tx(s, lx + Inches(0.15), ty + Inches(2.52), lw - Inches(0.3), Inches(0.28),
       "LEMAS - Forma base de cada palabra:", size=10, bold=True, color=AMBER)
    lema_pairs_data = [
        ("tienen", "tener"), ("jeans", "jean"),
        ("talla", "talla"), ("100", "100"), ("bs", "bs"),
    ]
    for i, (orig, lema) in enumerate(lema_pairs_data):
        col_l = cx_ + i * Inches(1.1)
        tx(s, col_l, ty + Inches(2.82), Inches(1.1), Inches(0.2),
           orig, size=8.5, color=MGRAY, align=PP_ALIGN.CENTER, name="Consolas")
        tx(s, col_l, ty + Inches(2.98), Inches(1.1), Inches(0.2),
           lema, size=10, bold=True, color=AMBER, align=PP_ALIGN.CENTER, name="Consolas")

    rect(s, lx, Inches(5.6), lw, Inches(0.75), fill=RGBColor(14, 30, 24), border=GREEN, bw=1.5)
    tx(s, lx + Inches(0.15), Inches(5.68), lw - Inches(0.3), Inches(0.6),
       "Cuanto cuesta?  y  A que precio esta?\\nLlevan al mismo lema -> el modelo las ve como UNA sola consulta.",
       size=11, bold=True, color=GREEN)

    # Columna derecha
    rx = Inches(7.0); rw = Inches(6.133)

    rect(s, rx, Inches(1.75), rw, Inches(2.3), fill=CARD2, border=GREEN, bw=1.3)
    tx(s, rx + Inches(0.2), Inches(1.85), rw - Inches(0.4), Inches(0.32),
       "STOP WORDS - Ajuste critico para el retail", size=12, bold=True, color=GREEN)

    sw_rows_data = [
        ("BORRABA (spaCy)", "AHORA SE CONSERVA", "POR QUE IMPORTA"),
        ("sin",    "sin -> conservada",    "sin stock != con stock"),
        ("no",     "no -> conservada",     "no tienen cambia todo"),
        ("hay",    "hay -> conservada",    "hay en talla M? = stock"),
        ("tienen", "tienen -> conservada", "senal directa de intencion"),
    ]
    for i, (a, b, c) in enumerate(sw_rows_data):
        ry = Inches(2.2) + i * Inches(0.38)
        bold_ = i == 0
        ca = MGRAY if i == 0 else ROSE
        cb = MGRAY if i == 0 else GREEN
        cc = MGRAY if i == 0 else LGRAY
        tx(s, rx + Inches(0.2), ry, Inches(1.7), Inches(0.38), a,
           size=9, bold=bold_, color=ca, name="Consolas")
        tx(s, rx + Inches(1.95), ry, Inches(1.7), Inches(0.38), b,
           size=9, bold=bold_, color=cb, name="Consolas")
        tx(s, rx + Inches(3.7), ry, Inches(2.3), Inches(0.38), c,
           size=9, bold=bold_, color=cc, name="Consolas")

    rect(s, rx, Inches(4.25), rw, Inches(0.6), fill=RGBColor(10, 28, 18), border=GREEN, bw=1.5)
    tx(s, rx + Inches(0.2), Inches(4.3), rw - Inches(0.4), Inches(0.5),
       "Stop words genericas: F1 0.756  ->  Calibradas al retail: F1 0.841  ( +8.5 puntos )",
       size=12, bold=True, color=GREEN)

    rect(s, rx, Inches(5.0), rw, Inches(1.95), fill=CARD2, border=AMBER, bw=1.3)
    tx(s, rx + Inches(0.2), Inches(5.1), rw - Inches(0.4), Inches(0.32),
       "LEMATIZACION vs. STEMMING - Por que se eligio el lema?", size=12, bold=True, color=AMBER)
    comp_rows_data = [
        ("Stemming",         "compr-  /  recomiend-",  "Raices ilegibles en pantalla"),
        ("Lematizacion OK",  "comprar  /  recomendar", "Palabras reales -> auditoria visual"),
    ]
    for i, (modo, ejemplo, razon) in enumerate(comp_rows_data):
        ry = Inches(5.47) + i * Inches(0.6)
        c_modo = ROSE if i == 0 else GREEN
        tx(s, rx + Inches(0.2), ry, Inches(1.4), Inches(0.55), modo,
           size=10, bold=True, color=c_modo)
        tx(s, rx + Inches(1.65), ry, Inches(2.1), Inches(0.55), ejemplo,
           size=10, color=WHITE, name="Consolas")
        tx(s, rx + Inches(3.8), ry, Inches(2.2), Inches(0.55), razon,
           size=10, color=LGRAY)


# =============================================================================
# SLIDE 7: RAMIRO - N-GRAMAS Y TF-IDF
# =============================================================================
def slide7(prs):
    s = blank(prs)
    bg(s)
    header(s, "CAPA 3 - REPRESENTACION MATEMATICA  |  RAMIRO GONZALES",
           "Como convierte VESTIA el lenguaje en algo que una computadora puede medir",
           "TF-IDF sublineal con bigramas  |  Inferencia < 5ms en CPU ordinaria  |  Sin GPU.",
           accent=AMBER)

    lx = Inches(0.8); lw = Inches(5.9)
    rx = Inches(7.0); rw = Inches(6.133)

    # Columna izquierda: N-gramas
    rect(s, lx, Inches(1.75), lw, Inches(5.6), fill=CARD, border=DGRAY, bw=1.0)
    tx(s, lx + Inches(0.2), Inches(1.85), lw - Inches(0.4), Inches(0.35),
       "N-GRAMAS - Capturar el contexto de compra", size=13, bold=True, color=AMBER)

    rect(s, lx + Inches(0.2), Inches(2.3), lw - Inches(0.4), Inches(1.3),
         fill=CARD2, border=ROSE, bw=1.1)
    tx(s, lx + Inches(0.35), Inches(2.38), Inches(2.5), Inches(0.3),
       "Solo unigramas -- LIMITADO", size=11, bold=True, color=ROSE)
    unigrams_list = ["talla", "m", "sin", "stock", "mas", "vendido"]
    for i, u in enumerate(unigrams_list):
        chip(s, lx + Inches(0.35) + i * Inches(0.84), Inches(2.72), u, color=ROSE)
    tx(s, lx + Inches(0.35), Inches(3.16), lw - Inches(0.7), Inches(0.3),
       "Ambiguo: stock solo no dice si el cliente busca comprar o reportar agotamiento.",
       size=9.5, color=MGRAY)

    rect(s, lx + Inches(0.2), Inches(3.6), lw - Inches(0.4), Inches(1.65),
         fill=CARD2, border=GREEN, bw=1.1)
    tx(s, lx + Inches(0.35), Inches(3.68), Inches(2.5), Inches(0.3),
       "Unigramas + Bigramas -- DECISIVO", size=11, bold=True, color=GREEN)
    bigrams_data = [
        ("sin stock", "reporte"), ("talla m", "compra"),
        ("mas vendido", "catalogo"), ("envio gratis", "logistica"),
    ]
    for i, (bg_text, intent) in enumerate(bigrams_data):
        brow = i // 2; bcol = i % 2
        bl = lx + Inches(0.35) + bcol * Inches(2.75)
        bt = Inches(4.02) + brow * Inches(0.58)
        rect(s, bl, bt, Inches(2.5), Inches(0.45),
             fill=RGBColor(14, 30, 18), border=GREEN, bw=0.8, rounded=True)
        tx(s, bl, bt, Inches(2.5), Inches(0.45),
           '"' + bg_text + '"  ->  ' + intent,
           size=10, bold=True, color=GREEN, align=PP_ALIGN.CENTER, name="Consolas")

    tx(s, lx + Inches(0.2), Inches(5.35), lw - Inches(0.4), Inches(0.3),
       "ngram_range=(1, 2): captura dependencias asociativas del lenguaje cotidiano de compra.",
       size=10, color=LGRAY)

    rect(s, lx, Inches(5.78), lw, Inches(0.68), fill=RGBColor(20, 20, 10), border=AMBER, bw=1.5)
    tx(s, lx + Inches(0.2), Inches(5.86), lw - Inches(0.4), Inches(0.52),
       "Vocabulario final: 892 terminos. Mas del 40% son bigramas de intencion de venta.",
       size=11, bold=True, color=AMBER)

    # Columna derecha: TF-IDF
    rect(s, rx, Inches(1.75), rw, Inches(5.6), fill=CARD, border=DGRAY, bw=1.0)
    tx(s, rx + Inches(0.2), Inches(1.85), rw - Inches(0.4), Inches(0.35),
       "TF-IDF - Cuanto pesa cada palabra para cada intencion?",
       size=13, bold=True, color=AMBER)

    # Mini heatmap texto
    tx(s, rx + Inches(0.2), Inches(2.3), rw - Inches(0.4), Inches(0.3),
       "Termino             consultar_precio   consultar_stock   horario",
       size=9, bold=True, color=MGRAY, name="Consolas")
    heatmap_rows = [
        ("costar         ", "ALTO  IIIII", "bajo  I    ", "bajo  I    ", [AMBER, DGRAY, DGRAY]),
        ("talla m        ", "bajo  I    ", "ALTO  IIIII", "bajo  I    ", [DGRAY, GREEN, DGRAY]),
        ("jean negro     ", "bajo  I    ", "medio III  ", "bajo  I    ", [DGRAY, GREEN, DGRAY]),
        ("abren          ", "bajo  I    ", "bajo  I    ", "ALTO  IIIII", [DGRAY, DGRAY, CYAN]),
    ]
    for ri, (term, v1, v2, v3, colors_row) in enumerate(heatmap_rows):
        ry = Inches(2.65) + ri * Inches(0.55)
        tx(s, rx + Inches(0.2), ry, Inches(1.5), Inches(0.5), term,
           size=9, color=MGRAY, name="Consolas")
        tx(s, rx + Inches(1.7), ry, Inches(1.4), Inches(0.5), v1,
           size=9, color=colors_row[0], name="Consolas")
        tx(s, rx + Inches(3.1), ry, Inches(1.4), Inches(0.5), v2,
           size=9, color=colors_row[1], name="Consolas")
        tx(s, rx + Inches(4.5), ry, Inches(1.4), Inches(0.5), v3,
           size=9, color=colors_row[2], name="Consolas")

    rect(s, rx + Inches(0.2), Inches(4.85), rw - Inches(0.4), Inches(1.1),
         fill=CARD2, border=AMBER, bw=1.1)
    tx(s, rx + Inches(0.35), Inches(4.95), rw - Inches(0.7), Inches(0.3),
       "sublinear_tf = True - Amortiguacion logaritmica", size=11, bold=True, color=AMBER)
    tx(s, rx + Inches(0.35), Inches(5.28), rw - Inches(0.7), Inches(0.6),
       ("'tienen' aparece en el 70% de las consultas y en 10 intenciones distintas."
        " Sin amortiguacion, domina la clasificacion. Con ella, resalta la intencion real."),
       size=10, color=LGRAY, wrap=True)

    rect(s, rx, Inches(6.1), rw, Inches(0.75), fill=RGBColor(10, 20, 10), border=GREEN, bw=1.5)
    tx(s, rx + Inches(0.2), Inches(6.18), rw - Inches(0.4), Inches(0.6),
       "< 5 ms en CPU ordinaria  |  Sin servidores GPU  |  Sin costo por consulta.",
       size=13, bold=True, color=GREEN)


# =============================================================================
# SLIDE 8: JORGE - MODELO + CIERRE DE VENTA
# =============================================================================
def slide8(prs):
    s = blank(prs)
    bg(s)
    header(s, "CAPA 4 - MOTOR DE DECISION  |  JORGE ROJAS",
           "Como decide VESTIA - y como evita inventar una sola respuesta",
           "Regresion Logistica  |  F1 Macro 0.84 CV  |  0.82 Test  |  Umbral de certeza 0.60.",
           accent=ROSE)

    lx = Inches(0.8); lw = Inches(5.4)
    rx = Inches(6.5); rw = Inches(6.633)

    # Columna izquierda: flujo de decision
    rect(s, lx, Inches(1.75), lw, Inches(5.6), fill=CARD, border=DGRAY, bw=1.0)
    tx(s, lx + Inches(0.2), Inches(1.85), lw - Inches(0.4), Inches(0.35),
       "FLUJO DE DECISION EN PRODUCCION", size=12, bold=True, color=ROSE)

    flow_data = [
        (CYAN,  "1. Huella numerica TF-IDF"),
        (AMBER, "2. Regresion Logistica entrenada\\n   con 1,120 consultas y 14 intenciones"),
        (WHITE, "3. Probabilidad por clase  ->  top-3"),
    ]
    fy = Inches(2.3)
    for i, (c, txt) in enumerate(flow_data):
        rect(s, lx + Inches(0.3), fy + i * Inches(0.95), lw - Inches(0.6), Inches(0.78),
             fill=CARD2, border=c, bw=1.3)
        tx(s, lx + Inches(0.5), fy + i * Inches(0.95) + Inches(0.12),
           lw - Inches(1.0), Inches(0.6), txt, size=11, bold=True, color=c)
        if i < 2:
            tx(s, lx + Inches(0.3), fy + i * Inches(0.95) + Inches(0.8),
               lw - Inches(0.6), Inches(0.2), "v",
               size=14, color=MGRAY, align=PP_ALIGN.CENTER)

    by = Inches(5.25)
    rect(s, lx + Inches(0.3), by, lw - Inches(0.6), Inches(0.45),
         fill=CARD2, border=MGRAY, bw=1.0)
    tx(s, lx + Inches(0.3), by + Inches(0.05), lw - Inches(0.6), Inches(0.38),
       "Confianza >= 0.60?", size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    rect(s, lx + Inches(0.3), Inches(5.84), Inches(2.1), Inches(0.78),
         fill=RGBColor(12, 30, 18), border=GREEN, bw=1.3)
    tx(s, lx + Inches(0.35), Inches(5.9), Inches(2.0), Inches(0.68),
       "SI\\nResponde con datos\\nreales del inventario.",
       size=9.5, bold=True, color=GREEN)

    rect(s, lx + Inches(2.7), Inches(5.84), Inches(2.1), Inches(0.78),
         fill=RGBColor(30, 12, 18), border=ROSE, bw=1.3)
    tx(s, lx + Inches(2.75), Inches(5.9), Inches(2.0), Inches(0.68),
       "NO\\nPide aclaracion.\\nJamas inventa datos.",
       size=9.5, bold=True, color=ROSE)

    # Columna derecha
    kpis_model = [
        (Inches(0.0), "81.7%",  "Exactitud\\nen Test",      CYAN),
        (Inches(1.65),"0.82",   "F1 Macro\\nen Test",        GREEN),
        (Inches(3.3), "0.84",   "F1 Macro\\nCV 5-fold",      AMBER),
        (Inches(4.95),"14",     "Intenciones\\nclasificadas",ROSE),
    ]
    kw = Inches(1.4); kh = Inches(1.5)
    for rel_l, num, lbl, c in kpis_model:
        pill(s, rx + rel_l, Inches(1.75), kw, kh, lbl, num, color=c)

    vals_data = [
        (CYAN,  "Respuesta Inmediata",
                "En menos de 300 ms. Sin esperas.\\nSin turnos. Sin personal adicional."),
        (GREEN, "Datos Reales, Siempre",
                "Consulta PostgreSQL en vivo.\\nNunca confirma un stock inexistente."),
        (ROSE,  "Anti-Alucinacion",
                "Si la certeza es baja, pide aclaracion.\\nJamas inventa precios ni existencias."),
    ]
    vw = Inches(2.0); vh = Inches(1.65); vg = Inches(0.18)
    for i, (c, title, body) in enumerate(vals_data):
        vl = rx + i * (vw + vg)
        step_box(s, vl, Inches(3.42), vw, vh, "", title, body, accent=c)

    rect(s, rx, Inches(5.25), rw, Inches(1.1), fill=RGBColor(10, 20, 36), border=CYAN, bw=2.0)
    tx(s, rx + Inches(0.25), Inches(5.35), rw - Inches(0.5), Inches(0.42),
       "VESTIA: su vendedor mas puntual.", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    tx(s, rx + Inches(0.25), Inches(5.78), rw - Inches(0.5), Inches(0.42),
       "El que nunca inventa y nunca duerme.",
       size=14, color=CYAN, align=PP_ALIGN.CENTER)

    team_data = [
        ("Carmen Aranibar",   "Comprension del lenguaje + Frontend",  CYAN),
        ("Fernando Calani",   "Filtrado semantico de precision",       GREEN),
        ("Ramiro Gonzales",   "Representacion matematica + API",       AMBER),
        ("Jorge Rojas",       "Motor de decision + Anti-alucinacion",  ROSE),
    ]
    tw = Inches(1.5); tg = Inches(0.17)
    for i, (name, role, c) in enumerate(team_data):
        tl = rx + i * (tw + tg)
        rect(s, tl, Inches(6.5), tw, Inches(0.72), fill=CARD2, border=c, bw=1.0)
        tx(s, tl, Inches(6.54), tw, Inches(0.3), name,
           size=8.5, bold=True, color=c, align=PP_ALIGN.CENTER)
        tx(s, tl, Inches(6.82), tw, Inches(0.32), role,
           size=7.5, color=MGRAY, align=PP_ALIGN.CENTER, wrap=True)


# =============================================================================
# MAIN
# =============================================================================
def main():
    prs = new_prs()
    slide1(prs)
    slide2(prs)
    slide3(prs)
    slide4(prs)
    slide5(prs)
    slide6(prs)
    slide7(prs)
    slide8(prs)

    out = r"D:\\U-Materias\\semestre II - 2 2026\\TOPICOS\\Proyecto_Topicos\\VESTIA_Presentacion_Venta_Final.pptx"
    prs.save(out)
    print("Guardado en: " + out)

if __name__ == "__main__":
    main()
"""

out_path = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Proyecto_Topicos\generate_vestia_venta_final.py"
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(script)
print("Script rewritten OK")
