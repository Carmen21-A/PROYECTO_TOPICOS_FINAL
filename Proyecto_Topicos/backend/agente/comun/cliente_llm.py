"""Una sola forma de llamar a Gemini en todo el agente.

Centraliza la clave, el modelo, el tiempo límite y los reintentos, y convierte
cualquier fallo de Gemini en ErrorLLM para que el agente responda con claridad.
"""

import json
import time
from typing import Any, Dict, List, Optional

from google import genai
from google.genai import errors, types

from agente import config


SEGUNDOS_PAUSA_MODELO_AGOTADO = 60
_AGOTADO_HASTA: Dict[str, float] = {}  # modelo -> instante hasta el que no se usa


class ErrorLLM(Exception):
    """Gemini no respondió (sin clave, sin cuota, saturado o sin conexión)."""


class ClienteLLM:
    def __init__(self, modelo: Optional[str] = None):
        if not config.GEMINI_API_KEY:
            raise ErrorLLM("Falta GEMINI_API_KEY en backend/.env")
        self.modelo = modelo or config.GEMINI_MODELO
        self._cliente = genai.Client(
            api_key=config.GEMINI_API_KEY,
            http_options=types.HttpOptions(timeout=config.TIMEOUT_LLM_S * 1000),
        )
        self.llamadas = 0  # cuántas veces se llamó al modelo (para el registro)
        self.modelos_usados: List[str] = []  # modelo que respondió en cada llamada exitosa

    def completar(
        self,
        contenidos: List[types.Content],
        sistema: str,
        herramientas: Optional[List[types.Tool]] = None,
    ) -> types.GenerateContentResponse:
        """Envía la conversación a Gemini y devuelve su respuesta.

        El modo automático de herramientas del SDK queda desactivado: Gemini solo
        PIDE una herramienta y nuestro código decide si la ejecuta (Tool use).
        """
        ajustes = types.GenerateContentConfig(
            system_instruction=sistema,
            tools=herramientas or None,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
            temperature=0.2,
        )
        return self._generar(contenidos, ajustes)

    def completar_json(self, texto: str, sistema: str, esquema: Dict[str, Any]) -> Dict[str, Any]:
        """Pide a Gemini una respuesta en JSON que cumpla el esquema (sin herramientas)."""
        ajustes = types.GenerateContentConfig(
            system_instruction=sistema,
            response_mime_type="application/json",
            response_json_schema=esquema,
            temperature=0,
        )
        contenidos = [types.Content(role="user", parts=[types.Part.from_text(text=texto)])]
        respuesta = self._generar(contenidos, ajustes)
        try:
            return json.loads(respuesta.text)
        except (TypeError, ValueError) as e:
            raise ErrorLLM(f"Gemini no devolvió un JSON válido: {respuesta.text!r}") from e

    def _generar(self, contenidos: List[types.Content], ajustes: types.GenerateContentConfig):
        """Prueba los modelos en orden: el principal y luego los de respaldo.

        - 429 (cuota agotada): el modelo se marca como agotado unos segundos y se
          pasa al siguiente de inmediato (esperar no sirve: el límite es por minuto/día).
        - 504 o tiempo agotado: se pasa al siguiente modelo de inmediato.
        - 500/502/503 (saturado): se reintenta el mismo modelo con una espera corta.
        """
        ultimo_error = "sin modelos disponibles"
        for modelo in self._modelos_disponibles():
            for intento in range(config.REINTENTOS_LLM + 1):
                try:
                    self.llamadas += 1
                    respuesta = self._cliente.models.generate_content(
                        model=modelo, contents=contenidos, config=ajustes
                    )
                    self.modelos_usados.append(modelo)
                    return respuesta
                except errors.APIError as e:
                    ultimo_error = f"{modelo} respondió {e.code}: {(e.message or '')[:200]}"
                    if e.code == 429:
                        _AGOTADO_HASTA[modelo] = time.time() + SEGUNDOS_PAUSA_MODELO_AGOTADO
                        break  # cuota agotada: siguiente modelo
                    if e.code == 504:
                        break  # Google cortó por tiempo: reintentar tardaría lo mismo, siguiente modelo
                    if e.code in (500, 502, 503) and intento < config.REINTENTOS_LLM:
                        time.sleep(2 * (intento + 1))
                        continue
                    if e.code in (500, 502, 503):
                        break  # sigue saturado: siguiente modelo
                    raise ErrorLLM(ultimo_error) from e
                except Exception as e:  # tiempo agotado o corte de red: siguiente modelo
                    ultimo_error = f"{modelo} no respondió: {type(e).__name__}: {str(e)[:150]}"
                    break
        raise ErrorLLM(f"Todos los modelos de Gemini fallaron o agotaron su cuota ({ultimo_error})")

    def _modelos_disponibles(self) -> List[str]:
        """El principal y los de respaldo, saltando los que agotaron su cuota hace poco."""
        ahora = time.time()
        todos = list(dict.fromkeys([self.modelo, *config.GEMINI_MODELOS_RESPALDO]))
        libres = [m for m in todos if _AGOTADO_HASTA.get(m, 0) <= ahora]
        return libres or todos  # si todos están en pausa, se intenta igual
