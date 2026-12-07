"""Asistente de compra de AURA_BOUTIQUE: une los dos patrones.

Flujo de cada mensaje:
  1. Validar la entrada (vacía o demasiado larga -> se rechaza sin llamar a nada).
  2. PATRÓN 7 · Router: clasificar con el modelo del primer parcial y elegir ruta.
  3. PATRÓN 1 · Tool use: el especialista elegido usa sus herramientas con Gemini,
     o se responde un texto fijo (conversación, fuera de alcance, servicio caído).
  4. Guardar la traza en backend/logs/agente.jsonl y devolver el resultado.
"""

import threading
import uuid
from collections import OrderedDict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from google.genai import types

from agente import config
from agente.comun.cliente_llm import ClienteLLM, ErrorLLM
from agente.comun.traza import Traza
from agente.patron_01_tool_use.agente_herramientas import AgenteHerramientas
from agente.patron_01_tool_use.herramientas import RegistroHerramientas
from agente.patron_07_router_especialistas.especialistas import ESPECIALISTAS, respuesta_fija
from agente.patron_07_router_especialistas.router import Router, Ruta

MAX_SESIONES = 200  # conversaciones guardadas en memoria


@dataclass
class Sesion:
    """Memoria corta de una conversación: últimos turnos y última ruta."""

    turnos: List[Tuple[str, str]] = field(default_factory=list)  # (cliente, asistente)
    ruta_anterior: str = ""

    def agregar(self, mensaje: str, respuesta: str, ruta: str) -> None:
        self.turnos.append((mensaje, respuesta))
        self.turnos = self.turnos[-(config.MAX_TURNOS_HISTORIAL // 2):]
        self.ruta_anterior = ruta

    def como_contenidos(self) -> List[types.Content]:
        contenidos = []
        for cliente, asistente in self.turnos:
            contenidos.append(types.Content(role="user", parts=[types.Part.from_text(text=cliente)]))
            contenidos.append(types.Content(role="model", parts=[types.Part.from_text(text=asistente)]))
        return contenidos

    def como_texto(self) -> str:
        return "\n".join(f"Cliente: {c}\nAsistente: {a[:300]}" for c, a in self.turnos[-2:])


def validar_mensaje(mensaje: Any) -> Tuple[Optional[str], Optional[str]]:
    """Devuelve (mensaje_limpio, error)."""
    if not isinstance(mensaje, str) or not mensaje.strip():
        return None, "Escribe tu consulta para que pueda ayudarte."
    limpio = " ".join(mensaje.split())
    if len(limpio) > config.MAX_LARGO_MENSAJE:
        return None, f"Tu mensaje es demasiado largo (máximo {config.MAX_LARGO_MENSAJE} caracteres)."
    return limpio, None


class AsistenteCompra:
    def __init__(self):
        self.sesiones: "OrderedDict[str, Sesion]" = OrderedDict()
        # FastAPI atiende las peticiones en varios hilos: la memoria compartida va con candado
        self._candado = threading.Lock()

    def _sesion(self, sesion_id: Optional[str]) -> Tuple[str, Sesion]:
        sesion_id = sesion_id or uuid.uuid4().hex[:12]
        with self._candado:
            if sesion_id not in self.sesiones:
                self.sesiones[sesion_id] = Sesion()
                while len(self.sesiones) > MAX_SESIONES:
                    self.sesiones.popitem(last=False)
            self.sesiones.move_to_end(sesion_id)
            return sesion_id, self.sesiones[sesion_id]

    def reiniciar(self, sesion_id: str) -> None:
        with self._candado:
            self.sesiones.pop(sesion_id, None)

    def atender(self, mensaje: Any, sesion_id: Optional[str] = None, mostrar: bool = False) -> Dict[str, Any]:
        sesion_id, sesion = self._sesion(sesion_id)
        traza = Traza(str(mensaje)[: config.MAX_LARGO_MENSAJE + 50], mostrar=mostrar)
        ruta: Optional[Ruta] = None
        cliente: Optional[ClienteLLM] = None

        # 1. Validación de la entrada
        limpio, error = validar_mensaje(mensaje)
        if error:
            traza.evento("error", origen="validacion", detalle=error)
            texto, estado = error, "entrada_invalida"
        else:
            try:
                cliente = ClienteLLM()
                # 2. Router (patrón 7)
                ruta = Router(cliente).decidir(limpio, traza, sesion.como_texto(), sesion.ruta_anterior)
                especialista = ESPECIALISTAS.get(ruta.especialista)
                if especialista:
                    # 3. Especialista con sus herramientas (patrón 1)
                    agente = AgenteHerramientas(
                        cliente, RegistroHerramientas(especialista.herramientas), especialista.sistema,
                        nombre=f"especialista_{especialista.nombre}",
                    )
                    resultado = agente.responder(limpio, traza, historial=sesion.como_contenidos())
                    texto = resultado.texto
                    estado = "respondido" if resultado.completo else "tope_alcanzado"
                else:
                    texto = respuesta_fija(ruta.especialista, ruta.intencion)
                    estado = "servicio_no_disponible" if ruta.especialista == "servicio_no_disponible" else "respondido"
            except ErrorLLM as e:
                traza.evento("error", origen="gemini", detalle=str(e))
                texto = ("El asistente no puede responder en este momento porque el servicio de lenguaje (Gemini) "
                         "no está disponible. Inténtalo de nuevo en unos minutos.")
                estado = "error_llm"
            sesion.agregar(limpio, texto, ruta.especialista if ruta else "")

        # 4. Registro (también cuando hubo errores)
        llamadas_llm = cliente.llamadas if cliente else 0
        modelos = sorted(set(cliente.modelos_usados)) if cliente else []
        traza.evento("respuesta", estado=estado, texto=texto)
        traza.resultado = {
            "sesion_id": sesion_id,
            "estado": estado,
            "ruta": ruta.a_dict() if ruta else None,
            "herramientas": traza.herramientas_usadas(),
            "llamadas_llm": llamadas_llm,
            "modelos_gemini": modelos,
            "respuesta": texto,
        }
        datos = traza.guardar()
        return {
            "sesion_id": sesion_id,
            "respuesta": texto,
            "estado": estado,
            "ruta": ruta.a_dict() if ruta else None,
            "herramientas": traza.herramientas_usadas(),
            "llamadas_llm": llamadas_llm,
            "modelos_gemini": modelos,
            "traza_id": datos["id"],
            "duracion_seg": datos["duracion_seg"],
            "eventos": datos["eventos"],
        }
