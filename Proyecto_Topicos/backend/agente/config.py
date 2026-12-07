"""Configuración del agente "Asistente de compra" de AURA_BOUTIQUE.

Todos los límites del agente están aquí, en un solo lugar, para que se vean
y se puedan justificar en el informe (requisito "Límites y registro").
Los valores secretos (la clave de Gemini) se leen de backend/.env.
"""

import os
from pathlib import Path
from typing import Dict, List

from dotenv import load_dotenv

RAIZ_BACKEND = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ_BACKEND / ".env")

# --- Modelo de lenguaje (Gemini) -------------------------------------------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODELO = os.getenv("GEMINI_MODELO", "gemini-3.5-flash").strip()
# El nivel gratuito limita peticiones por minuto y por día EN CADA MODELO.
# Si el modelo principal agota su cuota (HTTP 429), se usa el siguiente de esta lista.
GEMINI_MODELOS_RESPALDO = [
    m.strip() for m in os.getenv("GEMINI_MODELOS_RESPALDO", "gemini-3.5-flash-lite,gemini-3.1-flash-lite").split(",")
    if m.strip()
]
TIMEOUT_LLM_S = 25          # segundos máximos por llamada a Gemini (luego se usa el respaldo)
REINTENTOS_LLM = 1          # reintentos del mismo modelo si Gemini está saturado (500/502/503)

# --- Servicio de predicción del primer parcial (POST /predict) -------------
# 127.0.0.1 y no "localhost": en Windows "localhost" prueba IPv6 primero y añade ~2 s por llamada
URL_SERVICIO_PREDICCION = os.getenv("URL_SERVICIO_PREDICCION", "http://127.0.0.1:8000").rstrip("/")
# La primera llamada carga el modelo y spaCy en memoria (más de 5 s); las siguientes tardan ~0,2 s
TIMEOUT_PREDICCION_S = 15

# --- Límites del agente -----------------------------------------------------
MAX_LARGO_MENSAJE = 500     # caracteres máximos del mensaje del usuario
MAX_VUELTAS_LLM = 5         # vueltas máximas del bucle de Tool use por mensaje
MAX_LLAMADAS_HERRAMIENTAS = 6  # herramientas máximas ejecutadas por mensaje
MAX_PRODUCTOS_RESULTADO = 8    # productos máximos que devuelve una búsqueda
MAX_TURNOS_HISTORIAL = 6       # mensajes previos de la conversación que recibe el agente

# --- Router (patrón 7) -------------------------------------------------------
# Puntaje = suma de las probabilidades del top 3 del clasificador que apuntan
# al mismo especialista. Desde este valor el código deriva directamente; por
# debajo, Gemini decide la ruta viendo el resultado del clasificador.
UMBRAL_RUTA_DIRECTA = 0.55

# --- Registro de ejecuciones -----------------------------------------------
RUTA_LOG = RAIZ_BACKEND / "logs" / "agente.jsonl"

# --- Datos del dominio ------------------------------------------------------
CATEGORIAS: List[str] = [
    "abrigos", "accesorios", "buzos", "calcetines", "calzado", "camisas",
    "chompas", "faldas", "jeans", "joyeria", "pantalones", "poleras",
    "ropa interior", "shorts", "trajes de bano", "vestidos",
    "disfraces y pijamas", "otros",  # separados de "vestidos" por cargar_datos_demo
]

PUBLICOS: List[str] = ["mujer", "hombre", "infantil", "unisex"]

TALLAS_POR_CATEGORIA: Dict[str, List[str]] = {
    "poleras": ["S", "M", "L", "XL"],
    "camisas": ["S", "M", "L", "XL"],  # en la tienda se ofrecen como blusas
    "vestidos": ["M", "L", "XL", "XXL"],
    "pantalones": ["28", "30", "32", "34", "38", "40", "42"],
    "jeans": ["28", "30", "32", "34", "38", "40", "42"],
}
