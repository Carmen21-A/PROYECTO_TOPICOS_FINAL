"""Demostración por consola del asistente completo (PATRÓN 7 + PATRÓN 1).

Uso (desde Proyecto_Topicos/backend, con la API levantada en otra terminal):
    Una conversación de varios mensajes (cada argumento es un mensaje):
        python -m agente.patron_07_router_especialistas.probar_router "quiero comprar algo" "un vestido talla M"
    Modo interactivo (escribe "salir" para terminar):
        python -m agente.patron_07_router_especialistas.probar_router
"""

import sys

from agente.asistente_compra import AsistenteCompra


def mostrar(asistente: AsistenteCompra, sesion_id, mensaje: str) -> str:
    print(f"\nCliente: {mensaje}")
    r = asistente.atender(mensaje, sesion_id=sesion_id, mostrar=True)
    ruta = r["ruta"] or {}
    print(f"Ruta: {ruta.get('especialista')} (por {ruta.get('metodo')}) · estado: {r['estado']} · "
          f"herramientas: {r['herramientas']} · {r['llamadas_llm']} llamadas a Gemini {r['modelos_gemini']} · "
          f"{r['duracion_seg']} s")
    print(f"Asistente: {r['respuesta']}")
    return r["sesion_id"]


def main() -> None:
    asistente = AsistenteCompra()
    sesion_id = None
    if len(sys.argv) > 1:
        for mensaje in sys.argv[1:]:
            sesion_id = mostrar(asistente, sesion_id, mensaje)
        return
    while True:
        mensaje = input("\nCliente> ").strip()
        if mensaje.lower() in ("salir", "exit"):
            break
        sesion_id = mostrar(asistente, sesion_id, mensaje)


if __name__ == "__main__":
    main()
