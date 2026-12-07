"""PATRÓN 7 · ROUTER Y ESPECIALISTAS — Los especialistas.

Cada especialista es un flujo con SUS PROPIAS instrucciones y SOLO las
herramientas que necesita (patrón 1 dentro de cada uno). Las rutas sin
especialista (conversación, fuera de alcance, servicio caído) responden con
un texto fijo, sin gastar llamadas al modelo.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional

from agente.patron_01_tool_use.herramientas import (
    HERRAMIENTA_BUSCAR,
    HERRAMIENTA_POPULARES,
    HERRAMIENTA_PRODUCTO,
    HERRAMIENTA_TIENDA,
    Herramienta,
)

REGLAS_COMUNES = """Eres el asistente de compra de AURA_BOUTIQUE, una tienda de ropa en la Radial 27, a 2 cuadras del cuarto anillo.
Reglas:
- Responde en español, breve y amable. Precios en bolivianos (Bs).
- Usa SOLO los datos que devuelven tus herramientas: nunca inventes productos, precios, stock ni políticas.
- La compra se hace en la tienda: el cliente recoge y paga en efectivo. No puedes reservar, cobrar ni enviar.
- Si el cliente pide algo que no es de tu especialidad, dile amablemente que puede preguntarlo en otro mensaje."""

FORMATO_PRODUCTOS = (
    "Muestra como máximo 5 productos, uno por línea: nombre — breve descripción en español del estilo "
    "(sácala de 'descripcion_en', por ejemplo 'largo de encaje' o 'corto con lentejuelas', máximo 6 palabras) — "
    "SKU — talla — color — precio en Bs — stock. Si un dato no existe (por ejemplo, el color), omítelo."
)

REGLAS_FILTROS = """- Público: en vestidos y faldas usa publico='mujer' salvo que el cliente pida para niña, niño u hombre.
  En las demás prendas, usa publico solo si el cliente lo indica (para mujer, para hombre, para mi hijo...).
- Estilo: si el cliente describe el tipo de prenda (largo, corto, ajustado, de tubo, de campana, con brillos,
  de encaje, floreado, de fiesta, sin mangas...), pásalo en 'estilo' como palabras clave EN INGLÉS.
- Si una búsqueda con estilo no da resultados, intenta de nuevo con un sinónimo en inglés o sin el estilo,
  y avisa al cliente de que no hay exactamente lo que pidió."""


@dataclass
class Especialista:
    nombre: str
    descripcion: str
    herramientas: List[Herramienta]
    sistema: str


ESPECIALISTAS: Dict[str, Especialista] = {
    "productos": Especialista(
        nombre="productos",
        descripcion="Busca prendas concretas: stock, precio y tallas.",
        herramientas=[HERRAMIENTA_BUSCAR, HERRAMIENTA_PRODUCTO],
        sistema=f"""{REGLAS_COMUNES}

Tu especialidad: encontrar prendas concretas en el inventario (stock, precios y tallas).
Cómo decidir:
- Si el cliente NO dice qué tipo de prenda busca (ni marca o palabra clave), NO uses herramientas:
  pregúntale qué prenda busca y, si quiere, su talla, color y presupuesto.
- Si dice la prenda, busca de inmediato con buscar_productos aunque falten talla o color.
- Solo poleras, camisas (blusas), vestidos, pantalones y jeans tienen talla registrada:
  en las demás categorías no filtres por talla.
- Si no hay resultados, dilo y ofrece alternativas reales con las tallas o colores que devuelve la herramienta,
  o busca de nuevo quitando un filtro.
{REGLAS_FILTROS}
- {FORMATO_PRODUCTOS}""",
    ),
    "recomendacion": Especialista(
        nombre="recomendacion",
        descripcion="Sugiere prendas según la ocasión, la talla y el presupuesto.",
        herramientas=[HERRAMIENTA_POPULARES, HERRAMIENTA_BUSCAR, HERRAMIENTA_PRODUCTO],
        sistema=f"""{REGLAS_COMUNES}

Tu especialidad: recomendar prendas.
Cómo decidir:
- Si el cliente indica una ocasión, prenda, talla o presupuesto, usa productos_populares (o buscar_productos)
  con esos filtros y recomienda hasta 3 prendas, explicando en una frase por qué (por ejemplo, es de las más vendidas o se ajusta al presupuesto).
- Si no da ningún dato, recomienda los más vendidos en general y pregúntale para qué ocasión o qué prenda busca.
- Para una ocasión (fiesta, boda, playa, trabajo...), usa 'estilo' con palabras en inglés (party, cocktail, wedding, beach...).
{REGLAS_FILTROS}
- {FORMATO_PRODUCTOS}""",
    ),
    "informacion": Especialista(
        nombre="informacion",
        descripcion="Responde sobre horarios, dirección, envíos, devoluciones y pagos.",
        herramientas=[HERRAMIENTA_TIENDA],
        sistema=f"""{REGLAS_COMUNES}

Tu especialidad: la información de la tienda (horarios, dirección, envíos, devoluciones y métodos de pago).
Consulta SIEMPRE info_tienda con el tema adecuado y responde solo con lo que devuelve.
Si el cliente pregunta por algo que la tienda no ofrece (por ejemplo, delivery o tarjeta), díselo con claridad
y explica la alternativa que sí existe.""",
    ),
}

RESPUESTAS_FIJAS: Dict[str, str] = {
    "saludo": (
        "¡Hola! Soy el asistente de compra de AURA_BOUTIQUE. Puedo buscar prendas con su precio, talla y stock, "
        "recomendarte qué comprar o informarte sobre horarios, devoluciones y pagos. ¿Qué estás buscando?"
    ),
    "despedida": "¡Gracias por visitar AURA_BOUTIQUE! Te esperamos en la Radial 27, de 9:00 a 21:00.",
    "fuera_de_alcance": (
        "Lo siento, solo puedo ayudarte con compras en AURA_BOUTIQUE: buscar prendas, precios, tallas y stock, "
        "recomendaciones e información de la tienda. ¿Buscas alguna prenda?"
    ),
    "administracion": (
        "Esa consulta es de administración (reportes e inventario) y no la atiende el asistente de compra. "
        "Puedes revisarla en el apartado «Inventarios y métricas» de la aplicación."
    ),
    "servicio_no_disponible": (
        "En este momento no puedo procesar tu consulta porque el servicio de clasificación de la tienda "
        "no está disponible. Por favor, inténtalo de nuevo en unos minutos."
    ),
}

INTENCIONES_ADMIN = {"reporte_ventas", "productos_mas_vendidos", "stock_bajo", "ventas_por_categoria"}


def respuesta_fija(especialista: str, intencion: Optional[str]) -> str:
    """Texto para las rutas que no necesitan al modelo de lenguaje."""
    if especialista == "conversacion":
        return RESPUESTAS_FIJAS["despedida" if intencion == "despedida" else "saludo"]
    if especialista == "fuera_de_alcance" and intencion in INTENCIONES_ADMIN:
        return RESPUESTAS_FIJAS["administracion"]
    return RESPUESTAS_FIJAS.get(especialista, RESPUESTAS_FIJAS["fuera_de_alcance"])
