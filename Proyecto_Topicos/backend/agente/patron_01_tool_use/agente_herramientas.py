"""PATRÓN 1 · TOOL USE — El bucle de herramientas.

En cada vuelta Gemini DECIDE una de tres cosas (requisito "Decisión durante
la ejecución"):
  - pedir información al usuario  -> responde con una pregunta (sin herramientas)
  - ejecutar una operación        -> pide una herramienta con sus argumentos
  - responder                     -> responde con el resultado final

Nuestro código ejecuta la herramienta pedida, le devuelve el resultado y
repite, con un tope de vueltas (MAX_VUELTAS_LLM).
"""

from dataclasses import dataclass
from typing import List, Optional

from google.genai import types

from agente import config
from agente.comun.cliente_llm import ClienteLLM
from agente.comun.traza import Traza
from agente.patron_01_tool_use.herramientas import RegistroHerramientas


@dataclass
class ResultadoAgente:
    texto: str
    completo: bool  # False si se alcanzó el tope de vueltas
    vueltas: int


def _texto_de(respuesta: types.GenerateContentResponse) -> str:
    try:
        return (respuesta.text or "").strip()
    except Exception:
        return ""


class AgenteHerramientas:
    def __init__(
        self,
        cliente: ClienteLLM,
        registro: RegistroHerramientas,
        sistema: str,
        nombre: str = "agente",
        max_vueltas: int = config.MAX_VUELTAS_LLM,
    ):
        self.cliente = cliente
        self.registro = registro
        self.sistema = sistema
        self.nombre = nombre
        self.max_vueltas = max_vueltas

    def responder(
        self,
        mensaje: str,
        traza: Traza,
        historial: Optional[List[types.Content]] = None,
    ) -> ResultadoAgente:
        """Ejecuta el bucle de Tool use para un mensaje. Puede lanzar ErrorLLM."""
        contenidos: List[types.Content] = list(historial or [])
        contenidos.append(types.Content(role="user", parts=[types.Part.from_text(text=mensaje)]))

        for vuelta in range(1, self.max_vueltas + 1):
            respuesta = self.cliente.completar(contenidos, self.sistema, self.registro.a_gemini())
            llamadas = respuesta.function_calls or []
            traza.evento(
                "llamada_llm",
                agente=self.nombre,
                vuelta=vuelta,
                decision="ejecutar_herramientas" if llamadas else "responder",
            )

            candidato = respuesta.candidates[0].content if respuesta.candidates else None
            if candidato is not None:
                contenidos.append(candidato)  # conserva el razonamiento de Gemini entre vueltas

            if not llamadas:
                texto = _texto_de(respuesta) or "Lo siento, no pude generar una respuesta. ¿Puedes reformular tu consulta?"
                return ResultadoAgente(texto=texto, completo=True, vueltas=vuelta)

            # Gemini pidió herramientas: nuestro código las ejecuta
            partes = []
            for llamada in llamadas:
                argumentos = dict(llamada.args or {})
                resultado = self.registro.ejecutar(llamada.name, argumentos)
                traza.evento("herramienta", nombre=llamada.name, argumentos=argumentos, resultado=resultado)
                if not resultado.get("ok", True):
                    traza.evento("error", origen=llamada.name, detalle=resultado.get("error"))
                partes.append(types.Part.from_function_response(name=llamada.name, response=resultado, id=llamada.id))
            contenidos.append(types.Content(role="user", parts=partes))

        traza.evento("error", origen=self.nombre, detalle=f"tope de {self.max_vueltas} vueltas alcanzado")
        return ResultadoAgente(
            texto="No logré completar tu consulta en los pasos permitidos. ¿Puedes darme más detalles o simplificarla?",
            completo=False,
            vueltas=self.max_vueltas,
        )
