"""Rutas del agente de IA "Asistente de compra" (segundo parcial).

Endpoints:
    - POST /agente/chat       Envía un mensaje al agente (Router + especialistas + Tool use).
    - POST /agente/reiniciar  Borra la memoria de una conversación.
    - GET  /agente/estado     Configuración del agente (sin secretos) para diagnóstico.

Las rutas se declaran con "def" (no "async def") a propósito: FastAPI las ejecuta
en un hilo aparte, y así el agente puede llamar por HTTP a POST /predict de este
mismo servidor sin bloquearlo.
"""

from typing import Any, Dict, List, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from agente import config
from agente.asistente_compra import AsistenteCompra

router = APIRouter(prefix="/agente", tags=["Agente IA (segundo parcial)"])

# Una sola instancia: guarda en memoria las conversaciones activas
_asistente = AsistenteCompra()


class MensajeAgenteRequest(BaseModel):
    # El límite fino (500 caracteres) lo valida el agente para que quede registrado
    mensaje: str = Field(..., max_length=4000, description="Mensaje del cliente.")
    sesion_id: Optional[str] = Field(None, max_length=64, description="Conversación a continuar.")


class ReiniciarRequest(BaseModel):
    sesion_id: str = Field(..., max_length=64)


class RespuestaAgente(BaseModel):
    sesion_id: str
    respuesta: str
    estado: str
    ruta: Optional[Dict[str, Any]]
    herramientas: List[str]
    llamadas_llm: int
    modelos_gemini: List[str]
    traza_id: str
    duracion_seg: float
    eventos: List[Dict[str, Any]]


@router.post("/chat", response_model=RespuestaAgente, summary="Conversar con el agente de compra")
def chat_agente(solicitud: MensajeAgenteRequest) -> Dict[str, Any]:
    return _asistente.atender(solicitud.mensaje, sesion_id=solicitud.sesion_id)


@router.post("/reiniciar", summary="Empezar una conversación nueva")
def reiniciar_agente(solicitud: ReiniciarRequest) -> Dict[str, str]:
    _asistente.reiniciar(solicitud.sesion_id)
    return {"estado": "reiniciado"}


@router.get("/estado", summary="Configuración del agente")
def estado_agente() -> Dict[str, Any]:
    return {
        "gemini_configurado": bool(config.GEMINI_API_KEY),
        "modelo": config.GEMINI_MODELO,
        "modelos_respaldo": config.GEMINI_MODELOS_RESPALDO,
        "servicio_prediccion": f"{config.URL_SERVICIO_PREDICCION}/predict",
        "patrones": ["1. Tool use", "7. Router y especialistas"],
        "limites": {
            "max_largo_mensaje": config.MAX_LARGO_MENSAJE,
            "max_vueltas_llm": config.MAX_VUELTAS_LLM,
            "max_llamadas_herramientas": config.MAX_LLAMADAS_HERRAMIENTAS,
            "umbral_ruta_directa": config.UMBRAL_RUTA_DIRECTA,
            "timeout_prediccion_s": config.TIMEOUT_PREDICCION_S,
        },
    }
