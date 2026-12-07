"""Pruebas del agente "Asistente de compra" (segundo parcial).

No llaman a Gemini ni al servicio de predicción: ambos se simulan, así las
pruebas son rápidas, gratuitas y repetibles. Cubren la validación de entradas,
el router (patrón 7), el registro de herramientas (patrón 1) y el flujo completo,
incluidos los casos de error.
"""

from types import SimpleNamespace

import pytest

from agente import config
from agente import asistente_compra as modulo_asistente
from agente.asistente_compra import AsistenteCompra, validar_mensaje
from agente.comun.cliente_llm import ErrorLLM
from agente.comun.traza import Traza
from agente.patron_01_tool_use.herramientas import Herramienta, RegistroHerramientas
from agente.patron_07_router_especialistas import router as modulo_router
from agente.patron_07_router_especialistas.router import Router, puntajes_por_especialista


# ---------------------------------------------------------------------------
# Dobles de prueba
# ---------------------------------------------------------------------------
def clasificacion(top3):
    return {"ok": True, "intencion": top3[0][0], "probabilidad": top3[0][1],
            "top3": [{"intencion": i, "probabilidad": p} for i, p in top3]}


class GeminiFalso:
    """Imita a ClienteLLM: responde un texto fijo y decide rutas con un valor fijo."""

    def __init__(self, texto="Respuesta de prueba", ruta="productos", error=None):
        self.texto, self.ruta, self.error = texto, ruta, error
        self.llamadas, self.modelos_usados = 0, []

    def completar(self, contenidos, sistema, herramientas=None):
        self.llamadas += 1
        if self.error:
            raise ErrorLLM(self.error)
        return SimpleNamespace(function_calls=None, candidates=[], text=self.texto)

    def completar_json(self, texto, sistema, esquema):
        self.llamadas += 1
        if self.error:
            raise ErrorLLM(self.error)
        return {"especialista": self.ruta, "motivo": "decisión simulada"}


@pytest.fixture(autouse=True)
def log_temporal(tmp_path, monkeypatch):
    """Las pruebas escriben su registro en una carpeta temporal."""
    monkeypatch.setattr(config, "RUTA_LOG", tmp_path / "agente.jsonl")


def usar_clasificador(monkeypatch, resultado):
    monkeypatch.setattr(modulo_router, "clasificar_intencion", lambda texto: resultado)


def usar_gemini(monkeypatch, gemini):
    monkeypatch.setattr(modulo_asistente, "ClienteLLM", lambda: gemini)


# ---------------------------------------------------------------------------
# Validación de entradas
# ---------------------------------------------------------------------------
def test_validar_mensaje_vacio_y_largo():
    assert validar_mensaje("   ")[1] is not None
    assert validar_mensaje(None)[1] is not None
    assert validar_mensaje("x" * (config.MAX_LARGO_MENSAJE + 1))[1] is not None
    assert validar_mensaje("  hola   tienda ") == ("hola tienda", None)


# ---------------------------------------------------------------------------
# Patrón 7: router
# ---------------------------------------------------------------------------
def test_puntajes_suman_por_especialista():
    top3 = clasificacion([("consultar_tallas", 0.32), ("consultar_stock", 0.30), ("stock_bajo", 0.06)])["top3"]
    puntajes = puntajes_por_especialista(top3)
    assert puntajes["productos"] == pytest.approx(0.62)
    assert next(iter(puntajes)) == "productos"


def test_router_deriva_directo_con_confianza_alta(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("envios", 0.86), ("horarios_ubicacion", 0.02), ("pago", 0.01)]))
    gemini = GeminiFalso()
    ruta = Router(gemini).decidir("hacen envios?", Traza("t"))
    assert (ruta.especialista, ruta.metodo) == ("informacion", "clasificador")
    assert gemini.llamadas == 0  # no se gastó Gemini


def test_router_pide_a_gemini_si_duda(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("horarios_ubicacion", 0.10), ("metodos_pago", 0.09), ("envios", 0.09)]))
    gemini = GeminiFalso(ruta="fuera_de_alcance")
    ruta = Router(gemini).decidir("quien gano el mundial?", Traza("t"))
    assert (ruta.especialista, ruta.metodo) == ("fuera_de_alcance", "gemini_desambigua")
    assert gemini.llamadas == 1


def test_saludo_largo_con_pedido_lo_decide_gemini(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("saludo", 0.90), ("consultar_stock", 0.05), ("envios", 0.01)]))
    ruta = Router(GeminiFalso(ruta="productos")).decidir("buenas tardes, tienen jeans talla 32?", Traza("t"))
    assert (ruta.especialista, ruta.metodo) == ("productos", "gemini_desambigua")


def test_router_servicio_de_prediccion_caido(monkeypatch):
    usar_clasificador(monkeypatch, {"ok": False, "servicio_disponible": False, "error": "no disponible"})
    gemini = GeminiFalso()
    ruta = Router(gemini).decidir("tienen jeans?", Traza("t"))
    assert (ruta.especialista, ruta.metodo) == ("servicio_no_disponible", "servicio_caido")
    assert gemini.llamadas == 0


# ---------------------------------------------------------------------------
# Patrón 1: registro de herramientas
# ---------------------------------------------------------------------------
def _registro(max_llamadas=2):
    eco = Herramienta(
        nombre="eco", descripcion="Devuelve el texto.",
        parametros={"type": "object", "properties": {"texto": {"type": "string", "maxLength": 5},
                                                     "talla": {"type": "string", "enum": ["S", "M"]}},
                    "required": ["texto"]},
        funcion=lambda texto, talla=None: {"ok": True, "texto": texto},
    )
    return RegistroHerramientas([eco], max_llamadas=max_llamadas)


def test_registro_valida_argumentos_y_herramientas():
    registro = _registro(max_llamadas=10)
    assert registro.ejecutar("eco", {"texto": "hola"}) == {"ok": True, "texto": "hola"}
    assert registro.ejecutar("borrar_todo", {})["ok"] is False          # no permitida
    assert registro.ejecutar("eco", {})["ok"] is False                   # falta obligatorio
    assert registro.ejecutar("eco", {"texto": "demasiado largo"})["ok"] is False
    assert registro.ejecutar("eco", {"texto": "hi", "talla": "XXL"})["ok"] is False


def test_registro_respeta_el_tope_de_llamadas():
    registro = _registro(max_llamadas=2)
    assert registro.ejecutar("eco", {"texto": "a"})["ok"]
    assert registro.ejecutar("eco", {"texto": "b"})["ok"]
    resultado = registro.ejecutar("eco", {"texto": "c"})
    assert resultado["ok"] is False and "Límite" in resultado["error"]


# ---------------------------------------------------------------------------
# Flujo completo (los cinco escenarios del enunciado, con dobles)
# ---------------------------------------------------------------------------
def test_flujo_valido_usa_el_clasificador_y_un_especialista(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("consultar_stock", 0.80), ("consultar_precio", 0.10), ("envios", 0.01)]))
    usar_gemini(monkeypatch, GeminiFalso(texto="Tenemos 3 jeans azules en talla 32."))
    r = AsistenteCompra().atender("tienen jeans azules talla 32?")
    assert r["estado"] == "respondido"
    assert r["ruta"]["especialista"] == "productos"
    assert r["herramientas"][0] == "clasificar_intencion"
    assert config.RUTA_LOG.read_text(encoding="utf-8").count("\n") == 1  # quedó registrado


def test_flujo_fuera_de_alcance_responde_sin_especialista(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("reporte_ventas", 0.95), ("ventas_por_categoria", 0.02), ("saludo", 0.01)]))
    gemini = GeminiFalso()
    usar_gemini(monkeypatch, gemini)
    r = AsistenteCompra().atender("dame el reporte de ventas")
    assert r["ruta"]["especialista"] == "fuera_de_alcance"
    assert "administración" in r["respuesta"]
    assert gemini.llamadas == 0


def test_flujo_servicio_de_prediccion_caido(monkeypatch):
    usar_clasificador(monkeypatch, {"ok": False, "servicio_disponible": False, "error": "ConnectError"})
    usar_gemini(monkeypatch, GeminiFalso())
    r = AsistenteCompra().atender("tienen vestidos?")
    assert r["estado"] == "servicio_no_disponible"
    assert "no está disponible" in r["respuesta"]


def test_flujo_gemini_caido_responde_con_claridad(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("consultar_stock", 0.80), ("consultar_precio", 0.10), ("envios", 0.01)]))
    usar_gemini(monkeypatch, GeminiFalso(error="429 cuota agotada"))
    r = AsistenteCompra().atender("tienen vestidos rojos?")
    assert r["estado"] == "error_llm"
    assert "Gemini" in r["respuesta"]
    assert any(e["tipo"] == "error" and e["origen"] == "gemini" for e in r["eventos"])


def test_flujo_entrada_invalida_no_llama_a_nada(monkeypatch):
    def no_llamar(texto):
        raise AssertionError("no debía clasificar")
    monkeypatch.setattr(modulo_router, "clasificar_intencion", no_llamar)
    r = AsistenteCompra().atender("")
    assert r["estado"] == "entrada_invalida" and r["ruta"] is None


def test_la_conversacion_se_recuerda_entre_mensajes(monkeypatch):
    usar_clasificador(monkeypatch, clasificacion([("consultar_stock", 0.80), ("consultar_precio", 0.10), ("envios", 0.01)]))
    usar_gemini(monkeypatch, GeminiFalso(texto="¿Qué talla buscas?"))
    asistente = AsistenteCompra()
    primero = asistente.atender("quiero una polera")
    asistente.atender("talla M", sesion_id=primero["sesion_id"])
    sesion = asistente.sesiones[primero["sesion_id"]]
    assert [t[0] for t in sesion.turnos] == ["quiero una polera", "talla M"]
