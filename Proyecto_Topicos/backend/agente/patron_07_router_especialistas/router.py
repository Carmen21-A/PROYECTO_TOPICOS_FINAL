"""PATRÓN 7 · ROUTER Y ESPECIALISTAS — El router.

Decide a qué especialista va cada mensaje usando el RESULTADO REAL del
clasificador del primer parcial (POST /predict):

  1. Llama a la herramienta clasificar_intencion (patrón 1).
  2. Suma las probabilidades del top 3 que apuntan al mismo especialista
     (ej.: consultar_tallas 0.32 + consultar_stock 0.30 = productos 0.62).
  3. Puntaje >= UMBRAL_RUTA_DIRECTA  -> el código deriva directamente.
     Puntaje menor (caso dudoso)     -> Gemini decide la ruta viendo el
     resultado del clasificador y la conversación, y puede declarar la
     consulta fuera de alcance.
  4. Si el servicio de predicción falla -> ruta "servicio_no_disponible".
"""

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional

from agente import config
from agente.comun.cliente_llm import ClienteLLM
from agente.comun.traza import Traza
from agente.patron_01_tool_use.herramientas import clasificar_intencion

# Intenciones del primer parcial -> especialista que las atiende
ESPECIALISTA_POR_INTENCION: Dict[str, str] = {
    "consultar_stock": "productos",
    "consultar_precio": "productos",
    "consultar_tallas": "productos",
    "recomendar_productos": "recomendacion",
    "envios": "informacion",
    "devoluciones": "informacion",
    "horarios_ubicacion": "informacion",
    "metodos_pago": "informacion",
    "saludo": "conversacion",
    "despedida": "conversacion",
    # Intenciones de administrador: no son del asistente de compra
    "reporte_ventas": "fuera_de_alcance",
    "productos_mas_vendidos": "fuera_de_alcance",
    "stock_bajo": "fuera_de_alcance",
    "ventas_por_categoria": "fuera_de_alcance",
}

RUTAS = ["productos", "recomendacion", "informacion", "conversacion", "fuera_de_alcance"]

MAX_PALABRAS_CONVERSACION = 4  # más palabras: aunque el modelo diga "saludo", decide Gemini

SISTEMA_ROUTER = """Eres el router del asistente de compra de AURA_BOUTIQUE, una tienda de ropa.
Recibes el mensaje del cliente, la conversación reciente y la clasificación de un modelo de machine learning
que en este caso tiene POCA confianza. Elige el especialista que debe atender el mensaje:
- productos: busca prendas concretas, stock, precios o tallas (también si responde a una pregunta del asistente con una talla, color o presupuesto).
- recomendacion: pide sugerencias o ideas de qué comprar.
- informacion: horarios, dirección, envíos, devoluciones o formas de pago de la tienda.
- conversacion: solo saluda, agradece o se despide.
- fuera_de_alcance: no tiene relación con comprar ropa en la tienda (deportes, tareas, otros productos, etc.) o es una consulta de administración (reportes de ventas).
Usa la clasificación como pista, pero decide por el significado del mensaje."""

ESQUEMA_DECISION = {
    "type": "object",
    "properties": {
        "especialista": {"type": "string", "enum": RUTAS},
        "motivo": {"type": "string", "description": "Una frase breve que justifica la elección."},
    },
    "required": ["especialista", "motivo"],
}


@dataclass
class Ruta:
    especialista: str  # productos | recomendacion | informacion | conversacion | fuera_de_alcance | servicio_no_disponible
    metodo: str        # clasificador | gemini_desambigua | servicio_caido
    intencion: Optional[str] = None
    probabilidad: Optional[float] = None
    puntajes: Dict[str, float] = field(default_factory=dict)
    motivo: str = ""

    def a_dict(self) -> Dict[str, Any]:
        return asdict(self)


def puntajes_por_especialista(top3: List[Dict[str, Any]]) -> Dict[str, float]:
    """Suma las probabilidades del top 3 agrupadas por especialista."""
    puntajes: Dict[str, float] = {}
    for item in top3:
        destino = ESPECIALISTA_POR_INTENCION.get(item["intencion"], "fuera_de_alcance")
        puntajes[destino] = round(puntajes.get(destino, 0.0) + float(item["probabilidad"]), 4)
    return dict(sorted(puntajes.items(), key=lambda kv: kv[1], reverse=True))


class Router:
    def __init__(self, cliente: ClienteLLM):
        self.cliente = cliente

    def decidir(self, mensaje: str, traza: Traza, conversacion: str = "", ruta_anterior: str = "") -> Ruta:
        # 1. Resultado real del clasificador del primer parcial
        clasificacion = clasificar_intencion(mensaje)
        traza.evento("herramienta", nombre="clasificar_intencion", argumentos={"texto": mensaje}, resultado=clasificacion)
        if not clasificacion.get("ok"):
            traza.evento("error", origen="servicio_prediccion", detalle=clasificacion.get("error"))
            ruta = Ruta("servicio_no_disponible", "servicio_caido", motivo=clasificacion.get("error", ""))
            traza.evento("ruta", **ruta.a_dict())
            return ruta

        # 2. Puntaje por especialista
        puntajes = puntajes_por_especialista(clasificacion["top3"])
        mejor, puntaje = next(iter(puntajes.items()))
        base = dict(intencion=clasificacion["intencion"], probabilidad=clasificacion["probabilidad"], puntajes=puntajes)

        # Un saludo largo suele traer una pregunta ("hola, ¿tienen jeans talla 32?"):
        # solo se responde con el saludo fijo si el mensaje es corto
        saludo_con_pedido = mejor == "conversacion" and len(mensaje.split()) > MAX_PALABRAS_CONVERSACION

        # 3a. Confianza suficiente: decide el código
        if puntaje >= config.UMBRAL_RUTA_DIRECTA and not saludo_con_pedido:
            ruta = Ruta(mejor, "clasificador", motivo=f"puntaje {puntaje} >= {config.UMBRAL_RUTA_DIRECTA}", **base)
            traza.evento("ruta", **ruta.a_dict())
            return ruta

        # 3b. Caso dudoso: decide Gemini con el resultado del clasificador
        consulta = (
            f"Mensaje del cliente: {mensaje!r}\n"
            f"Conversación reciente:\n{conversacion or '(ninguna)'}\n"
            f"Especialista del turno anterior: {ruta_anterior or '(ninguno)'}\n"
            f"Clasificación del modelo (top 3): {clasificacion['top3']}\n"
            f"Puntaje por especialista: {puntajes}"
        )
        decision = self.cliente.completar_json(consulta, SISTEMA_ROUTER, ESQUEMA_DECISION)
        traza.evento("llamada_llm", agente="router", decision=decision)
        especialista = decision.get("especialista")
        if especialista not in RUTAS:
            especialista = "fuera_de_alcance"
        ruta = Ruta(especialista, "gemini_desambigua", motivo=str(decision.get("motivo", "")), **base)
        traza.evento("ruta", **ruta.a_dict())
        return ruta
