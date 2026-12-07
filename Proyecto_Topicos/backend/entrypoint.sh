#!/bin/sh
# Arranque del backend: entrena el modelo si todavía no existe y luego levanta la API.
set -e

if [ ! -f artifacts/modelo.joblib ]; then
  echo "[entrypoint] No existe artifacts/modelo.joblib: entrenando con python -m src.models.train ..."
  if ! python -m src.models.train; then
    echo "[entrypoint] ERROR: el entrenamiento falló. La API arranca sin modelo (revisar GET /health)."
  fi
fi

# Agente de IA (segundo parcial): inventario, datos de AURA_BOUTIQUE y tallas demo.
# Es repetible: si el inventario ya está importado, solo actualiza tienda y tallas.
if ! python -m agente.preparacion.cargar_datos_demo; then
  echo "[entrypoint] AVISO: no se pudieron cargar los datos demo del agente."
fi

exec uvicorn api.main:app --host 0.0.0.0 --port 8000
