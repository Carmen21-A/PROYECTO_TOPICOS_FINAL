"""PATRÓN 7 · ROUTER Y ESPECIALISTAS

"Dirige la solicitud hacia un flujo especializado según su intención."

- router.py         Usa el clasificador del primer parcial (POST /predict) para
                    elegir la ruta; en los casos dudosos decide Gemini.
- especialistas.py  Productos, recomendación e información: cada uno con sus
                    instrucciones y SOLO sus herramientas (patrón 1).
                    Conversación, fuera de alcance y servicio caído: texto fijo.
- probar_router.py  Demostración por consola del asistente completo.

El flujo completo (validación -> router -> especialista -> registro) está en
agente/asistente_compra.py.
"""
