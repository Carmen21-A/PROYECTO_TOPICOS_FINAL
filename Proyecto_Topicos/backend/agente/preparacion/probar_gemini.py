"""Prueba rápida de conexión con Gemini.

Uso (desde Proyecto_Topicos/backend):
    python -m agente.preparacion.probar_gemini

Comprueba que GEMINI_API_KEY (en backend/.env) es válida, lista los modelos
Flash disponibles y envía un mensaje corto de prueba.
"""

import os
import sys

from google import genai

from agente.config import RAIZ_BACKEND

RUTA_ENV = RAIZ_BACKEND / ".env"


def main() -> int:
    clave = os.getenv("GEMINI_API_KEY", "").strip()
    if not clave or clave == "PEGA_AQUI_TU_CLAVE":
        print(f"No encontré GEMINI_API_KEY en {RUTA_ENV}")
        return 1
    print(f"Clave encontrada (termina en ...{clave[-4:]})")

    cliente = genai.Client(api_key=clave)

    flash = [
        m.name.removeprefix("models/")
        for m in cliente.models.list()
        if "flash" in m.name and "generateContent" in (m.supported_actions or [])
    ]
    print("Modelos Flash disponibles:")
    for nombre in flash:
        print("  -", nombre)

    modelo = os.getenv("GEMINI_MODELO", "gemini-3.5-flash")
    print(f"\nProbando el modelo: {modelo}")
    respuesta = cliente.models.generate_content(
        model=modelo,
        contents="Responde en una sola frase en español: ¿qué es un asistente de compra?",
    )
    print("Respuesta de Gemini:", respuesta.text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
