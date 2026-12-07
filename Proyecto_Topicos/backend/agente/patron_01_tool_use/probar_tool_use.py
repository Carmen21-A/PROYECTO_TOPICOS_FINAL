"""Demostración por consola del PATRÓN 1 · TOOL USE.

Uso (desde Proyecto_Topicos/backend, con la API levantada en otra terminal):
    python -m agente.patron_01_tool_use.probar_tool_use "tienen jeans azules talla 32?"

Muestra cada paso: llamadas a Gemini, herramientas pedidas con sus argumentos
y resultados. La traza completa se guarda en backend/logs/agente.jsonl.
"""

import sys

from agente.comun.cliente_llm import ClienteLLM, ErrorLLM
from agente.comun.traza import Traza
from agente.patron_01_tool_use.agente_herramientas import AgenteHerramientas
from agente.patron_01_tool_use.herramientas import TODAS, RegistroHerramientas

SISTEMA = """Eres el asistente de compra de AURA_BOUTIQUE, una tienda de ropa.
Responde en español, breve y amable. Precios en bolivianos (Bs).
Usa SIEMPRE las herramientas para obtener datos: nunca inventes productos, precios, stock ni políticas.
Si para buscar te falta un dato imprescindible (por ejemplo, qué tipo de prenda quiere), pregúntaselo al cliente en lugar de adivinar.
Cuando muestres productos, incluye nombre, SKU, talla, color, precio y stock."""


def main() -> None:
    mensaje = " ".join(sys.argv[1:]) or "tienen jeans azules talla 32?"
    print(f"Usuario: {mensaje}\n")
    traza = Traza(mensaje, mostrar=True)
    agente = AgenteHerramientas(ClienteLLM(), RegistroHerramientas(TODAS), SISTEMA, nombre="tool_use_demo")
    try:
        resultado = agente.responder(mensaje, traza)
        traza.evento("respuesta", texto=resultado.texto, completo=resultado.completo)
        print(f"\nAgente: {resultado.texto}")
    except ErrorLLM as e:
        traza.evento("error", origen="gemini", detalle=str(e))
        print(f"\nAgente: el asistente no está disponible en este momento ({e}).")
    datos = traza.guardar()
    print(f"\nTraza {datos['id']} guardada · {agente.cliente.llamadas} llamadas a Gemini · "
          f"herramientas: {traza.herramientas_usadas()} · {datos['duracion_seg']} s")


if __name__ == "__main__":
    main()
