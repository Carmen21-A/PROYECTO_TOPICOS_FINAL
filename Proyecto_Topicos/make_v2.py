# -*- coding: utf-8 -*-
"""
Generador VESTIA v2 - Fondo BLANCO, colores suaves, imagenes reales
"""

script = r"""# -*- coding: utf-8 -*-
import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# PALETA CLARA - fondo blanco, acentos suaves tipo presentacion corporativa
WHITE   = RGBColor(255, 255, 255)
OFFWH   = RGBColor(248, 249, 252)   # fondo muy suave
CARD    = RGBColor(255, 255, 255)   # tarjeta blanca
CARD2   = RGBColor(241, 245, 249)   # tarjeta gris muy suave
BORD    = RGBColor(220, 227, 235)   # borde gris claro
DARK    = RGBColor( 30,  41,  59)   # texto principal oscuro
GRAY    = RGBColor(100, 116, 139)   # texto secundario
LGRAY   = RGBColor(148, 163, 184)   # texto terciario
BLUE    = RGBColor( 59, 130, 246)   # azul suave
TEAL    = RGBColor( 20, 184, 166)   # verde azulado
PURPLE  = RGBColor(124,  58, 237)   # violeta
ROSE    = RGBColor(239,  68,  68)   # rojo suave (alerta)
AMBER   = RGBColor(245, 158,  11)   # ambar suave
GREEN   = RGBColor( 34, 197,  94)   # verde suave
INDIGO  = RGBColor( 99, 102, 241)   # indigo

IMGS = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Nueva carpeta\extracted_images"
IMG_LOGO   = os.path.join(IMGS, "image1.png")
IMG_HIST   = os.path.join(IMGS, "image3.png")
IMG_UI1    = os.path.join(IMGS, "image7.png")
IMG_UI2    = os.path.join(IMGS, "image8.png")
IMG_PIPE   = os.path.join(IMGS, "pipeline_diagram.png")
IMG_F1     = os.path.join(IMGS, "image5.png")
IMG_CONF   = os.path.join(IMGS, "image6.png")

W = Inches(13.333)
H = Inches(7.5)


def new_prs():
    prs = pptx.Presentation()
    prs.slide_width  = W
    prs.slide_height = H
    return prs

def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])

def bg_white(slide):
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    r.fill.solid()
    r.fill.fore_color.rgb = WHITE
    r.line.fill.background()

def card(slide, l, t, w, h, fill=None, border=None, bw=1.0, shadow=False):
    if fill is None:   fill   = CARD
    if border is None: border = BORD
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.color.rgb = border
    s.line.width = Pt(bw)
    return s

def line(slide, l, t, w, h, color=None):
    if color is None: color = BORD
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    r.fill.solid()
    r.fill.fore_color.rgb = color
    r.line.fill.background()

def tx(slide, l, t, w, h, text, size=12, bold=False, color=None,
       align=PP_ALIGN.LEFT, wrap=True, font="Segoe UI"):
    if color is None: color = DARK
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb

def accent_bar(slide, l, t, h, color=None):
    """Barra de acento vertical a la izquierda de una tarjeta"""
    if color is None: color = BLUE
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, Inches(0.07), h)
    r.fill.solid()
    r.fill.fore_color.rgb = color
    r.line.fill.background()

def header(slide, pretitle, title, sub, accent=None):
    if accent is None: accent = BLUE
    # Linea de acento superior
    line(slide, Inches(0.7), Inches(0.3), Inches(1.2), Pt(3), color=accent)
    tx(slide, Inches(0.7), Inches(0.38), Inches(11.9), Inches(0.3),
       pretitle, size=10, bold=True, color=accent)
    tx(slide, Inches(0.7), Inches(0.68), Inches(11.9), Inches(0.65),
       title, size=22, bold=True, color=DARK)
    tx(slide, Inches(0.7), Inches(1.33), Inches(11.9), Inches(0.3),
       sub, size=11, color=GRAY)
    line(slide, Inches(0.7), Inches(1.68), Inches(11.9), Pt(1), color=BORD)

def pill_kpi(slide, l, t, w, h, num, label, accent=None):
    if accent is None: accent = BLUE
    card(slide, l, t, w, h, fill=OFFWH, border=BORD, bw=0.8)
    line(slide, l, t, w, Pt(3), color=accent)
    tx(slide, l, t + Inches(0.22), w, Inches(0.75),
       num, size=32, bold=True, color=accent, align=PP_ALIGN.CENTER)
    tx(slide, l, t + Inches(0.95), w, Inches(0.45),
       label, size=10, color=GRAY, align=PP_ALIGN.CENTER)

def benefit_box(slide, l, t, w, h, title, body, accent=None):
    if accent is None: accent = BLUE
    card(slide, l, t, w, h, fill=OFFWH, border=BORD, bw=0.8)
    accent_bar(slide, l, t, h, color=accent)
    tx(slide, l + Inches(0.2), t + Inches(0.14), w - Inches(0.3), Inches(0.3),
       title, size=11, bold=True, color=DARK)
    tx(slide, l + Inches(0.2), t + Inches(0.46), w - Inches(0.3), h - Inches(0.56),
       body, size=10, color=GRAY, wrap=True)

def add_img(slide, path, l, t, w=None, h=None):
    if os.path.exists(path):
        if w and h:
            slide.shapes.add_picture(path, l, t, width=w, height=h)
        elif w:
            slide.shapes.add_picture(path, l, t, width=w)
        elif h:
            slide.shapes.add_picture(path, l, t, height=h)
        else:
            slide.shapes.add_picture(path, l, t)
        return True
    return False


# =============================================================================
# SLIDE 1: PORTADA + PROBLEMA
# =============================================================================
def slide1(prs):
    s = blank(prs)
    bg_white(s)

    # Banda superior de color
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, Inches(1.65))
    r.fill.solid(); r.fill.fore_color.rgb = DARK; r.line.fill.background()

    # Logo + datos institucionales
    add_img(s, IMG_LOGO, Inches(0.65), Inches(0.18), h=Inches(1.3))
    tx(s, Inches(2.1), Inches(0.25), Inches(10.5), Inches(0.4),
       "UNIVERSIDAD AUTONOMA GABRIEL RENE MORENO", size=12, bold=True, color=WHITE)
    tx(s, Inches(2.1), Inches(0.63), Inches(10.5), Inches(0.3),
       "Topicos Avanzados de Programacion  |  Docente: MSc. Ing. Kawaida Villegas Kenji  |  Gestion 2 - 2026",
       size=10, color=RGBColor(180, 200, 220))

    # Nombre del producto - prominente
    tx(s, Inches(0.7), Inches(1.9), Inches(7.5), Inches(0.75),
       "VESTIA", size=48, bold=True, color=DARK)
    line(s, Inches(0.7), Inches(2.65), Inches(3.5), Pt(3), color=BLUE)
    tx(s, Inches(0.7), Inches(2.75), Inches(7.5), Inches(0.4),
       "Asistente Virtual Inteligente para Tiendas de Ropa", size=16, color=GRAY)
    tx(s, Inches(0.7), Inches(3.2), Inches(7.5), Inches(0.35),
       "Respuesta inmediata  |  Inventario real  |  Sin alucinaciones",
       size=12, color=BLUE, bold=True)

    # Imagen del frontend - lado derecho
    add_img(s, IMG_UI1, Inches(8.1), Inches(1.75), h=Inches(4.9))

    # Tarjetas del equipo
    team = [
        ("Carmen Aranibar",  "Comprension + Frontend", BLUE),
        ("Fernando Calani",  "Filtrado Semantico",      TEAL),
        ("Ramiro Gonzales",  "Vectorizacion + API",     PURPLE),
        ("Jorge Rojas",      "Modelo + Fiabilidad",     AMBER),
    ]
    tw = Inches(1.9); tgap = Inches(0.2); ty_t = Inches(6.1)
    for i, (name, role, c) in enumerate(team):
        tl = Inches(0.7) + i * (tw + tgap)
        card(s, tl, ty_t, tw, Inches(1.05), fill=OFFWH, border=BORD, bw=0.8)
        line(s, tl, ty_t, tw, Pt(3), color=c)
        tx(s, tl + Inches(0.1), ty_t + Inches(0.14), tw - Inches(0.2), Inches(0.35),
           name, size=10, bold=True, color=DARK)
        tx(s, tl + Inches(0.1), ty_t + Inches(0.5), tw - Inches(0.2), Inches(0.45),
           role, size=9.5, color=GRAY)


# =============================================================================
# SLIDE 2: EL PROBLEMA DEL COMERCIO DIGITAL
# =============================================================================
def slide2(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "EL PROBLEMA",
           "Mientras atiende el mostrador, sus ventas digitales se escapan",
           "El cliente digital no espera. 10 minutos sin respuesta = venta perdida.",
           accent=ROSE)

    # 3 tarjetas de dolor - columna izquierda
    pains = [
        (ROSE,  "70% de las consultas son repetitivas",
                "Tallas, stock, precios, horarios. Sus vendedores las responden\nmanualmente mientras pierden cierres en el mostrador."),
        (AMBER, "Personal 24/7 destruye sus margenes",
                "Contratar agentes exclusivos para chat nocturno y de fines\nde semana elimina la rentabilidad del negocio."),
        (ROSE,  "Las IAs genericas alucinan",
                "Inventan precios que no existen. Confirman stock agotado.\nDano directo e irreversible a la reputacion comercial."),
    ]
    pw = Inches(5.8); ph = Inches(1.5); py = Inches(1.9); pgap = Inches(0.22)
    for i, (c, title, body) in enumerate(pains):
        t = py + i * (ph + pgap)
        card(s, Inches(0.7), t, pw, ph, fill=OFFWH, border=BORD, bw=0.8)
        accent_bar(s, Inches(0.7), t, ph, color=c)
        num_txt = str(i + 1).zfill(2)
        tx(s, Inches(0.95), t + Inches(0.14), Inches(0.5), Inches(0.4),
           num_txt, size=20, bold=True, color=c)
        tx(s, Inches(1.5), t + Inches(0.14), pw - Inches(1.0), Inches(0.35),
           title, size=13, bold=True, color=DARK)
        tx(s, Inches(1.5), t + Inches(0.52), pw - Inches(1.0), Inches(0.85),
           body, size=10.5, color=GRAY, wrap=True)

    # Imagen del histograma - lado derecho
    rx = Inches(6.9); rw = Inches(6.1)
    card(s, rx, Inches(1.9), rw, Inches(5.3), fill=OFFWH, border=BORD, bw=0.8)
    tx(s, rx + Inches(0.2), Inches(2.0), rw - Inches(0.4), Inches(0.3),
       "EVIDENCIA: Consultas del sector retail textil", size=11, bold=True, color=DARK)
    add_img(s, IMG_HIST, rx + Inches(0.15), Inches(2.35), w=rw - Inches(0.3))
    tx(s, rx + Inches(0.2), Inches(5.4), rw - Inches(0.4), Inches(0.55),
       "Mediana: 8 palabras por consulta  |  Lenguaje coloquial e informal  |  Alta ambiguedad lexica",
       size=10, color=GRAY)
    tx(s, rx + Inches(0.2), Inches(5.95), rw - Inches(0.4), Inches(0.4),
       "Conclusion: un pipeline de texto generico no es suficiente para este dominio.",
       size=11, bold=True, color=ROSE)


# =============================================================================
# SLIDE 3: VESTIA EN ACCION - DEMO
# =============================================================================
def slide3(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "LA SOLUCION EN VIVO",
           "VESTIA en accion: respuestas instantaneas y auditables",
           "Clasifica la intencion, consulta el inventario real y muestra cada paso del proceso.",
           accent=BLUE)

    # Imagen UI izquierda (chat)
    add_img(s, IMG_UI1, Inches(0.7), Inches(1.85), h=Inches(5.3))

    # Imagen UI derecha (pipeline panel)
    add_img(s, IMG_UI2, Inches(4.3), Inches(1.85), h=Inches(5.3))

    # Tarjeta de especificaciones - derecha
    rx = Inches(8.1); rw = Inches(4.9)
    card(s, rx, Inches(1.85), rw, Inches(5.3), fill=OFFWH, border=BORD, bw=0.8)
    tx(s, rx + Inches(0.2), Inches(2.0), rw - Inches(0.4), Inches(0.35),
       "Que ve el cliente en este demo?", size=12, bold=True, color=DARK)
    line(s, rx + Inches(0.2), Inches(2.4), rw - Inches(0.4), Pt(1), color=BORD)

    specs = [
        (BLUE,   "Consulta real por texto o voz",
                 "El cliente escribe como en WhatsApp, con errores y coloquialismos."),
        (TEAL,   "Proceso transparente y auditable",
                 "El panel lateral muestra en vivo las 6 fases del pipeline."),
        (PURPLE, "Certeza del 98.5%",
                 "El clasificador detecta la intencion con alta confianza."),
        (GREEN,  "Datos reales del inventario",
                 "Responde con informacion de PostgreSQL, no inventada."),
        (ROSE,   "Nunca adivina",
                 "Si la certeza cae < 0.60, pide aclaracion en vez de arriesgar."),
    ]
    for i, (c, title, body) in enumerate(specs):
        ty_s = Inches(2.55) + i * Inches(0.9)
        line(s, rx + Inches(0.2), ty_s, Pt(3), Inches(0.72), color=c)
        tx(s, rx + Inches(0.4), ty_s, rw - Inches(0.6), Inches(0.3),
           title, size=11, bold=True, color=DARK)
        tx(s, rx + Inches(0.4), ty_s + Inches(0.3), rw - Inches(0.6), Inches(0.45),
           body, size=10, color=GRAY, wrap=True)


# =============================================================================
# SLIDE 4: PIPELINE VISUAL (TRANSICION)
# =============================================================================
def slide4(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "COMO FUNCIONA",
           "Cuatro capas en cadena: de la pregunta del cliente a la respuesta correcta",
           "Cada capa filtra y enriquece el mensaje antes de que el sistema tome una decision.",
           accent=BLUE)

    # Imagen del pipeline del proyecto
    add_img(s, IMG_PIPE, Inches(0.7), Inches(1.9), w=Inches(11.9))

    # 4 tarjetas de descripcion debajo
    steps = [
        (BLUE,   "CAPA 1  |  Carmen",
                 "Normaliza y separa el texto crudo en unidades de significado (tokens)."),
        (TEAL,   "CAPA 2  |  Fernando",
                 "Elimina ruido y reduce cada palabra a su forma base esencial."),
        (PURPLE, "CAPA 3  |  Ramiro",
                 "Convierte el texto en vectores numericos ponderados por relevancia."),
        (AMBER,  "CAPA 4  |  Jorge",
                 "Clasifica la intencion y consulta el inventario real en tiempo real."),
    ]
    sw = Inches(2.72); sh = Inches(1.65); sgap = Inches(0.28)
    for i, (c, title, body) in enumerate(steps):
        sl = Inches(0.7) + i * (sw + sgap)
        card(s, sl, Inches(5.55), sw, sh, fill=OFFWH, border=BORD, bw=0.8)
        line(s, sl, Inches(5.55), sw, Pt(3), color=c)
        tx(s, sl + Inches(0.15), Inches(5.7), sw - Inches(0.3), Inches(0.35),
           title, size=11, bold=True, color=c)
        tx(s, sl + Inches(0.15), Inches(6.08), sw - Inches(0.3), Inches(0.9),
           body, size=10.5, color=GRAY, wrap=True)


# =============================================================================
# SLIDE 5: CARMEN - NORMALIZACION Y TOKENIZACION
# =============================================================================
def slide5(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "CAPA 1  |  CARMEN ARANIBAR",
           "Como entiende VESTIA lo que escribe un cliente real",
           "Expresiones regulares propias ajustadas al retail: captura tallas, precios y estructura sin perdida de datos.",
           accent=BLUE)

    # Imagen del frontend mostrando Normalizacion y Tokenizacion
    add_img(s, IMG_UI1, Inches(0.7), Inches(1.85), h=Inches(5.35))

    # Columna derecha: decision + ejemplos
    rx = Inches(5.0); rw = Inches(8.1)

    # Caja de decision A: Normalizacion
    card(s, rx, Inches(1.85), rw, Inches(2.5), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(1.85), rw, Pt(3), color=BLUE)
    tx(s, rx + Inches(0.2), Inches(1.98), rw - Inches(0.4), Inches(0.3),
       "NORMALIZACION - Decision de ingenieria", size=12, bold=True, color=BLUE)
    tx(s, rx + Inches(0.2), Inches(2.32), rw - Inches(0.4), Inches(0.35),
       "Entrada:  Tienen JEANS en Talla-M a 100Bs? :D https://tienda.com",
       size=11, bold=True, color=DARK, font="Consolas")
    line(s, rx + Inches(0.2), Inches(2.72), rw - Inches(0.4), Pt(1), color=BORD)
    tx(s, rx + Inches(0.2), Inches(2.78), rw - Inches(0.4), Inches(0.3),
       "Salida:   tienen jeans en talla-m a 100bs",
       size=11, bold=True, color=BLUE, font="Consolas")

    bullets_norm = [
        "Elimina: mayusculas, tildes, emojis, URLs, puntuacion",
        "Conserva: numeros (tallas y precios son datos de negocio)",
        "Conserva: la n~ (anio != ano), decimales, barras de talla (s/m)",
        "Conserva: guion entre palabras (talla-m -> separar en tokenizacion)",
    ]
    for i, b in enumerate(bullets_norm):
        tx(s, rx + Inches(0.3), Inches(3.12) + i * Inches(0.26),
           rw - Inches(0.5), Inches(0.26), "   " + b, size=10, color=GRAY)

    # Caja de decision B: Tokenizacion
    card(s, rx, Inches(4.55), rw, Inches(2.6), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(4.55), rw, Pt(3), color=TEAL)
    tx(s, rx + Inches(0.2), Inches(4.68), rw - Inches(0.4), Inches(0.3),
       "TOKENIZACION - Casos criticos del sector textil", size=12, bold=True, color=TEAL)

    rows = [
        ("Lo que escribe",   "Sin VESTIA",          "Con VESTIA"),
        ("JEANS",            "jean / jean's (roto)", "jeans (siempre igual)"),
        ("Talla-M",          "tallaim (un token raro)", "talla + m (separado)"),
        ("100Bs",            "descartado",           "100 + bs (conservado)"),
        ("s/m",              "s / m (partido)",      "s/m (una sola talla)"),
    ]
    col_xs = [rx + Inches(0.2), rx + Inches(2.4), rx + Inches(5.1)]
    col_ws = [Inches(2.0), Inches(2.5), Inches(2.8)]
    h_colors = [GRAY, ROSE, TEAL]
    for ri, row in enumerate(rows):
        ry = Inches(5.08) + ri * Inches(0.37)
        for ci, (val, cw, hc) in enumerate(zip(row, col_ws, h_colors)):
            bold_ = ri == 0
            color_ = hc if ri == 0 else (DARK if ci == 0 else (ROSE if ci == 1 else TEAL))
            tx(s, col_xs[ci], ry, cw, Inches(0.37), val,
               size=10, bold=bold_, color=color_, font="Consolas" if ri > 0 else "Segoe UI")


# =============================================================================
# SLIDE 6: FERNANDO - STOP WORDS Y LEMATIZACION
# =============================================================================
def slide6(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "CAPA 2  |  FERNANDO CALANI",
           "Como se queda solo con las palabras que importan para la venta",
           "Lista de stop words calibrada al negocio textil: +8.5 puntos en F1 macro sobre la lista generica.",
           accent=TEAL)

    # Imagen del grafico de F1 (resultado experimental real)
    card(s, Inches(0.7), Inches(1.85), Inches(6.1), Inches(5.35), fill=OFFWH, border=BORD, bw=0.8)
    tx(s, Inches(0.9), Inches(1.98), Inches(5.7), Inches(0.3),
       "Validacion cruzada 5-fold: F1 macro por configuracion", size=11, bold=True, color=DARK)
    add_img(s, IMG_F1, Inches(0.75), Inches(2.32), w=Inches(6.0))
    tx(s, Inches(0.9), Inches(5.9), Inches(5.7), Inches(0.5),
       "Lista ajustada al retail: F1 0.841  vs  Lista generica de spaCy: F1 0.756",
       size=11, bold=True, color=TEAL)
    tx(s, Inches(0.9), Inches(6.4), Inches(5.7), Inches(0.3),
       "Ganancia de +8.5 puntos solo por calibrar el vocabulario al dominio.",
       size=10.5, color=GRAY)

    # Columna derecha: decisiones
    rx = Inches(7.1); rw = Inches(5.9)

    # Caja A: Stop words
    card(s, rx, Inches(1.85), rw, Inches(2.6), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(1.85), rw, Pt(3), color=TEAL)
    tx(s, rx + Inches(0.2), Inches(1.98), rw - Inches(0.4), Inches(0.3),
       "STOP WORDS - Ajuste critico para el negocio", size=12, bold=True, color=TEAL)

    sw_data = [
        ("spaCy borraba", "Ahora se conserva", "Razon"),
        ("sin",    "sin -> conservada",    "sin stock != con stock"),
        ("no",     "no -> conservada",     "no tienen cambia la intencion"),
        ("hay",    "hay -> conservada",    "hay en talla M? = consulta de stock"),
        ("tienen", "tienen -> conservada", "senal directa de intencion"),
    ]
    cxs = [rx + Inches(0.2), rx + Inches(1.9), rx + Inches(3.4)]
    for ri, row in enumerate(sw_data):
        ry_s = Inches(2.33) + ri * Inches(0.37)
        bold_ = ri == 0
        for ci, val in enumerate(row):
            colors = ([GRAY, GRAY, GRAY] if ri == 0 else [DARK, TEAL, GRAY])
            tx(s, cxs[ci], ry_s, Inches(1.65), Inches(0.37), val,
               size=9.5, bold=bold_, color=colors[ci],
               font="Consolas" if ri > 0 else "Segoe UI")

    # Caja B: Lematizacion vs Stemming
    card(s, rx, Inches(4.6), rw, Inches(2.6), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(4.6), rw, Pt(3), color=PURPLE)
    tx(s, rx + Inches(0.2), Inches(4.73), rw - Inches(0.4), Inches(0.3),
       "LEMATIZACION vs. STEMMING - Por que se eligio el lema?", size=12, bold=True, color=PURPLE)
    tx(s, rx + Inches(0.2), Inches(5.08), rw - Inches(0.4), Inches(0.35),
       "El rendimiento es practicamente identico (lema 0.841 vs stem 0.844).",
       size=10.5, color=GRAY)
    tx(s, rx + Inches(0.2), Inches(5.44), rw - Inches(0.4), Inches(0.3),
       "Se eligio lematizacion por interpretabilidad comercial:", size=11, bold=True, color=DARK)

    comp = [
        ("Stemming:", "compr-  /  recomiend-",    "Raices ilegibles (ni el dueno las entiende)"),
        ("Lema OK:",  "comprar  /  recomendar",   "Palabras reales -> el dueno audita en pantalla"),
    ]
    for i, (modo, ejemplo, razon) in enumerate(comp):
        ry_c = Inches(5.78) + i * Inches(0.6)
        c_m = ROSE if i == 0 else GREEN
        tx(s, rx + Inches(0.2), ry_c, Inches(1.1), Inches(0.55), modo,
           size=10, bold=True, color=c_m)
        tx(s, rx + Inches(1.35), ry_c, Inches(1.9), Inches(0.55), ejemplo,
           size=10, color=DARK, font="Consolas")
        tx(s, rx + Inches(3.3), ry_c, Inches(2.4), Inches(0.55), razon,
           size=10, color=GRAY)


# =============================================================================
# SLIDE 7: RAMIRO - N-GRAMAS Y TF-IDF
# =============================================================================
def slide7(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "CAPA 3  |  RAMIRO GONZALES",
           "Como convierte VESTIA el lenguaje en numeros que la computadora puede comparar",
           "TF-IDF sublineal con bigramas  |  Inferencia < 5ms en CPU ordinaria  |  Sin GPU ni suscripcion.",
           accent=PURPLE)

    # Columna izquierda: N-gramas
    lw = Inches(5.9)
    card(s, Inches(0.7), Inches(1.85), lw, Inches(5.35), fill=OFFWH, border=BORD, bw=0.8)
    line(s, Inches(0.7), Inches(1.85), lw, Pt(3), color=PURPLE)
    tx(s, Inches(0.9), Inches(1.98), lw - Inches(0.4), Inches(0.3),
       "N-GRAMAS - Por que capturar pares de palabras?", size=12, bold=True, color=PURPLE)

    # Sub-caja: solo unigramas
    card(s, Inches(0.9), Inches(2.38), lw - Inches(0.4), Inches(1.3),
         fill=WHITE, border=RGBColor(254, 202, 202), bw=0.8)
    tx(s, Inches(1.1), Inches(2.46), lw - Inches(0.8), Inches(0.3),
       "Solo unigramas: ambiguedad critica", size=10.5, bold=True, color=ROSE)
    tx(s, Inches(1.1), Inches(2.78), lw - Inches(0.8), Inches(0.6),
       "stock   ->   puede ser consulta de compra O reporte de agotamiento\n"
       "talla   ->   no dice si busca comprar o pide informacion de tallas",
       size=10.5, color=GRAY, font="Consolas")

    # Sub-caja: con bigramas
    card(s, Inches(0.9), Inches(3.82), lw - Inches(0.4), Inches(1.75),
         fill=WHITE, border=RGBColor(187, 247, 208), bw=0.8)
    tx(s, Inches(1.1), Inches(3.9), lw - Inches(0.8), Inches(0.3),
       "Con bigramas: intencion inequivoca", size=10.5, bold=True, color=GREEN)
    bigrams = [
        ('"sin stock"',    "->  reporte de agotamiento"),
        ('"talla m"',      "->  especificacion de compra"),
        ('"mas vendido"',  "->  consulta de catalogo"),
        ('"envio gratis"', "->  consulta de logistica"),
    ]
    for i, (bg_t, intent) in enumerate(bigrams):
        tx(s, Inches(1.1), Inches(4.28) + i * Inches(0.3),
           lw - Inches(0.8), Inches(0.3),
           bg_t + "   " + intent, size=10.5, color=DARK, font="Consolas")

    tx(s, Inches(0.9), Inches(5.68), lw - Inches(0.4), Inches(0.35),
       "ngram_range=(1,2): vocabulario final de 892 terminos,\n+40% son bigramas de intencion de venta.",
       size=10, color=GRAY)

    # Columna derecha: TF-IDF
    rx = Inches(6.9); rw = Inches(6.1)
    card(s, rx, Inches(1.85), rw, Inches(5.35), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(1.85), rw, Pt(3), color=AMBER)
    tx(s, rx + Inches(0.2), Inches(1.98), rw - Inches(0.4), Inches(0.3),
       "TF-IDF - Cuanto pesa cada palabra en cada intencion?", size=12, bold=True, color=AMBER)

    # Tabla de pesos visual
    tx(s, rx + Inches(0.2), Inches(2.35), rw - Inches(0.4), Inches(0.28),
       "Termino             | precio | stock  | horario", size=10, bold=True, color=GRAY, font="Consolas")
    line(s, rx + Inches(0.2), Inches(2.65), rw - Inches(0.4), Pt(1), color=BORD)
    heat_rows = [
        ("costar         ", "ALTO  ", "bajo  ", "bajo  ", [AMBER, LGRAY, LGRAY]),
        ("talla m        ", "bajo  ", "ALTO  ", "bajo  ", [LGRAY, PURPLE, LGRAY]),
        ("jean negro     ", "bajo  ", "medio ", "bajo  ", [LGRAY, TEAL, LGRAY]),
        ("abren          ", "bajo  ", "bajo  ", "ALTO  ", [LGRAY, LGRAY, BLUE]),
    ]
    for ri, (term, v1, v2, v3, colors_h) in enumerate(heat_rows):
        ry_h = Inches(2.72) + ri * Inches(0.5)
        tx(s, rx + Inches(0.2), ry_h, Inches(1.6), Inches(0.45),
           term, size=10, color=DARK, font="Consolas")
        for ci, (val, c_h) in enumerate(zip([v1, v2, v3], colors_h)):
            bold_v = val.startswith("ALTO")
            tx(s, rx + Inches(1.85) + ci * Inches(1.4), ry_h, Inches(1.35), Inches(0.45),
               val, size=10, bold=bold_v, color=c_h, font="Consolas")

    line(s, rx + Inches(0.2), Inches(4.73), rw - Inches(0.4), Pt(1), color=BORD)

    # Explicacion sublinear
    card(s, rx + Inches(0.2), Inches(4.85), rw - Inches(0.4), Inches(1.2),
         fill=WHITE, border=BORD, bw=0.8)
    tx(s, rx + Inches(0.4), Inches(4.95), rw - Inches(0.8), Inches(0.3),
       "sublinear_tf = True - Por que?", size=11, bold=True, color=AMBER)
    tx(s, rx + Inches(0.4), Inches(5.28), rw - Inches(0.8), Inches(0.65),
       "'tienen' aparece en el 70% de las consultas de 10 intenciones distintas."
       " Sin amortiguacion logaritmica domina la clasificacion y la distorsiona."
       " Con ella, resalta la intencion real del cliente.",
       size=10, color=GRAY, wrap=True)

    # KPI eficiencia
    card(s, rx, Inches(6.2), rw, Inches(0.68), fill=RGBColor(240, 253, 244), border=GREEN, bw=1.0)
    tx(s, rx + Inches(0.2), Inches(6.3), rw - Inches(0.4), Inches(0.4),
       "< 5 ms en CPU ordinaria  |  Sin GPU  |  Sin costo por consulta",
       size=12, bold=True, color=GREEN, align=PP_ALIGN.CENTER)


# =============================================================================
# SLIDE 8: JORGE - MODELO + CIERRE
# =============================================================================
def slide8(prs):
    s = blank(prs)
    bg_white(s)
    header(s, "CAPA 4  |  JORGE ROJAS  +  CIERRE",
           "Como decide VESTIA: y como garantiza que nunca inventa nada",
           "Regresion Logistica  |  F1 Macro 0.84 CV  |  0.82 Test  |  Umbral estricto de certeza 0.60.",
           accent=AMBER)

    # Imagen de la matriz de confusion (resultado real del proyecto)
    card(s, Inches(0.7), Inches(1.85), Inches(5.5), Inches(5.35), fill=OFFWH, border=BORD, bw=0.8)
    tx(s, Inches(0.9), Inches(1.98), Inches(5.1), Inches(0.3),
       "Matriz de confusion: Regresion Logistica (Test)", size=11, bold=True, color=DARK)
    add_img(s, IMG_CONF, Inches(0.75), Inches(2.32), h=Inches(4.6))

    # Columna derecha
    rx = Inches(6.5); rw = Inches(6.5)

    # 4 KPIs
    kpis = [
        ("81.7%", "Exactitud Test",   BLUE),
        ("0.82",  "F1 Macro Test",    TEAL),
        ("0.84",  "F1 CV 5-fold",     PURPLE),
        ("14",    "Intenciones",      AMBER),
    ]
    kw = Inches(1.45); kgap = Inches(0.18)
    for i, (num, lbl, c) in enumerate(kpis):
        kl = rx + i * (kw + kgap)
        pill_kpi(s, kl, Inches(1.85), kw, Inches(1.5), num, lbl, accent=c)

    # Caja: flujo de decision
    card(s, rx, Inches(3.52), rw, Inches(1.65), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(3.52), rw, Pt(3), color=BLUE)
    tx(s, rx + Inches(0.2), Inches(3.65), rw - Inches(0.4), Inches(0.3),
       "Regla de produccion: umbral de certeza", size=12, bold=True, color=BLUE)
    tx(s, rx + Inches(0.2), Inches(4.0), rw - Inches(0.4), Inches(0.35),
       "Confianza >= 0.60  ->  Responde con datos reales del inventario",
       size=11, bold=True, color=GREEN, font="Consolas")
    tx(s, rx + Inches(0.2), Inches(4.38), rw - Inches(0.4), Inches(0.35),
       "Confianza < 0.60   ->  Pide aclaracion. JAMAS inventa datos.",
       size=11, bold=True, color=ROSE, font="Consolas")

    # Caja: propuesta de valor final
    card(s, rx, Inches(5.3), rw, Inches(0.9), fill=OFFWH, border=BORD, bw=0.8)
    line(s, rx, Inches(5.3), rw, Pt(3), color=DARK)
    tx(s, rx + Inches(0.2), Inches(5.44), rw - Inches(0.4), Inches(0.35),
       "Su negocio necesita un vendedor que atienda las 24 hs,", size=12, bold=True, color=DARK)
    tx(s, rx + Inches(0.2), Inches(5.78), rw - Inches(0.4), Inches(0.35),
       "nunca invente un precio y nunca confirme stock inexistente.", size=12, color=GRAY)

    # Cierre
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, rx, Inches(6.3), rw, Inches(0.9))
    r.fill.solid(); r.fill.fore_color.rgb = DARK; r.line.fill.background()
    tx(s, rx, Inches(6.42), rw, Inches(0.6),
       "VESTIA: su vendedor mas puntual. El que nunca inventa y nunca duerme.",
       size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)


# MAIN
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
    out = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Proyecto_Topicos\VESTIA_Blanco_Imagenes.pptx"
    prs.save(out)
    print("Guardado en: " + out)

if __name__ == "__main__":
    main()
"""

out = r"D:\U-Materias\semestre II - 2 2026\TOPICOS\Proyecto_Topicos\generate_vestia_v2.py"
with open(out, "w", encoding="utf-8") as f:
    f.write(script)
print("Generado:", out)
