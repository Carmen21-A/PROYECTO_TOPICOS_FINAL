"""Registro de cada ejecución del agente (requisito "Límites y registro").

Cada mensaje del usuario produce una traza con: la ruta elegida, las llamadas
al modelo, las herramientas ejecutadas con sus argumentos y resultados, los
errores y la respuesta final. Al terminar se añade como una línea JSON a
backend/logs/agente.jsonl, para poder reproducir la demostración.
"""

import json
import time
import uuid
from datetime import datetime
from typing import Any, Dict, List

from agente import config


def _recortar(valor: Any, limite: int = 1500) -> Any:
    """Evita que un resultado enorme llene el registro."""
    texto = json.dumps(valor, ensure_ascii=False, default=str)
    if len(texto) <= limite:
        return valor
    return texto[:limite] + "… (recortado)"


class Traza:
    def __init__(self, entrada: str, mostrar: bool = False):
        self.id = uuid.uuid4().hex[:12]
        self.fecha = datetime.now().isoformat(timespec="seconds")
        self.entrada = entrada
        self.eventos: List[Dict[str, Any]] = []
        self.mostrar = mostrar  # True: imprime cada paso en consola
        self.resultado: Dict[str, Any] = {}  # resumen final: ruta, estado, respuesta
        self._inicio = time.perf_counter()

    def evento(self, tipo: str, **datos: Any) -> None:
        """Agrega un paso. tipos: ruta, llamada_llm, herramienta, error, respuesta."""
        registro = {"seg": round(time.perf_counter() - self._inicio, 2), "tipo": tipo}
        registro.update({k: _recortar(v) for k, v in datos.items()})
        self.eventos.append(registro)
        if self.mostrar:
            detalle = ", ".join(f"{k}={json.dumps(v, ensure_ascii=False, default=str)[:200]}" for k, v in datos.items())
            print(f"  [{registro['seg']:>5}s] {tipo:<12} {detalle}")

    def herramientas_usadas(self) -> List[str]:
        return [e["nombre"] for e in self.eventos if e["tipo"] == "herramienta"]

    def a_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "fecha": self.fecha,
            "entrada": self.entrada,
            "duracion_seg": round(time.perf_counter() - self._inicio, 2),
            "resultado": self.resultado,
            "eventos": self.eventos,
        }

    def guardar(self) -> Dict[str, Any]:
        """Añade la traza al archivo de registro y la devuelve como diccionario."""
        datos = self.a_dict()
        config.RUTA_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(config.RUTA_LOG, "a", encoding="utf-8") as archivo:
            archivo.write(json.dumps(datos, ensure_ascii=False, default=str) + "\n")
        return datos
