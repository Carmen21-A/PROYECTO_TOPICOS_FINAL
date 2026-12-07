"""Carga los datos de demostración de AURA_BOUTIQUE para el agente.

Uso (desde Proyecto_Topicos/backend):
    python -m agente.preparacion.cargar_datos_demo

Hace cuatro cosas, todas repetibles sin efectos acumulados:
  0. Si la base está vacía, importa productos y ventas del Excel de Amazon
     Fashion (docs/datasets/dataset_3_inventario_ventas_amazon.xlsx).
  1. Guarda la información de la tienda (tabla tienda): nombre, dirección,
     horario, envíos, devoluciones y métodos de pago.
  2. Asigna una talla de la tienda a los productos de ropa que no la tienen.
     El dataset de Amazon casi no trae tallas; aquí se simulan de forma
     determinista (misma talla para el mismo SKU en cada ejecución).
  3. Limpia la categoría "vestidos" del dataset de Amazon (traía disfraces,
     pijamas, relojes y cinturones porque en inglés llevan la palabra "dress")
     y guarda en la tabla productos_detalle, para cada SKU, su público
     (mujer, hombre, infantil, unisex) y su descripción original en inglés,
     que el agente usa para buscar por estilo (largo, con brillos, de tubo...).
"""

import hashlib
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

import pandas as pd

from agente.config import TALLAS_POR_CATEGORIA
from src.data.conexion import consultar, descripcion_base, transaccion
from src.data.inventario import importar_tablas, leer_archivo

EXCEL_INVENTARIO = (
    Path(__file__).resolve().parents[3] / "docs" / "datasets" / "dataset_3_inventario_ventas_amazon.xlsx"
)

TIENDA_DEMO = {
    "nombre": "AURA_BOUTIQUE",
    "direccion": "Radial 27, a 2 cuadras del cuarto anillo",
    "horarios": "de 9:00 a 21:00",
    "envios": (
        "No realizamos envíos a domicilio: todos los pedidos se recogen en la tienda, "
        "en la Radial 27, a 2 cuadras del cuarto anillo."
    ),
    "devoluciones": "Aceptamos cambios y devoluciones dentro de las 24 horas posteriores a la compra.",
    "metodos_pago": "Solo aceptamos pago en efectivo.",
}

# --- Limpieza de categorías (sobre la descripción original en inglés) -------
RE_DISFRAZ = re.compile(
    r"costume|cosplay|onesie|pajama|pyjama|sleepwear|nightgown|night-gown|nightdress|night gown|"
    r"bathrobe|\brobes?\b|dressing gown|jumpsuit|romper|\bmask\b|halloween|fancy dress|dress up|"
    r"dress-up|bodysuit|leotard"
)
RE_NO_ES_PRENDA = re.compile(
    r"dress(?:es)?\s*(?:belt|watch|shoe|shirt|sock|pant|boot|clip|sandal|slipper|hat|glove|tie)|"
    r"\bwatch|\bbelt\b|wristwatch|\bshoes?\b|\bboots?\b|\bsocks?\b|\bcape\b|hospital|barber|"
    r"apron|salon|hairdress|sporran"
)
RE_VESTIDO = re.compile(r"\bdress(?:es)?\b|\bgowns?\b")
CATEGORIA_DISFRACES = "disfraces y pijamas"
CATEGORIA_OTROS = "otros"


def _categoria_limpia(categoria: str, descripcion: str) -> str:
    """Corrige la categoría de vestidos y faldas mal clasificados en el dataset."""
    if categoria not in ("vestidos", "faldas"):
        return categoria
    if RE_DISFRAZ.search(descripcion):
        return CATEGORIA_DISFRACES
    if categoria == "vestidos" and (RE_NO_ES_PRENDA.search(descripcion) or not RE_VESTIDO.search(descripcion)):
        return CATEGORIA_OTROS
    return categoria


def _publico(nombre: str, descripcion: str) -> Optional[str]:
    """Público de la prenda: primero por el nombre en español, luego por la descripción."""
    nombre = nombre.lower()
    for clave, publico in (("de mujer", "mujer"), ("de hombre", "hombre"), ("infantil", "infantil"), ("unisex", "unisex")):
        if clave in nombre:
            return publico
    if re.search(r"\b(girls?|boys?|kids?|toddlers?|baby|infants?|child|children)\b", descripcion):
        return "infantil"
    if re.search(r"\b(women|womens|woman|ladies|lady)\b", descripcion):
        return "mujer"
    if re.search(r"\b(men|mens|man)\b", descripcion):
        return "hombre"
    return None


def _talla_para(sku: str, tallas: List[str]) -> str:
    """Elige una talla fija para el SKU (hash estable, no aleatorio)."""
    indice = int(hashlib.md5(sku.encode("utf-8")).hexdigest(), 16) % len(tallas)
    return tallas[indice]


def cargar_tienda() -> None:
    campos = ["horarios", "envios", "devoluciones", "metodos_pago"]
    # Los textos libres se guardan como JSON, igual que hace el importador del primer parcial
    fila = (
        TIENDA_DEMO["nombre"],
        TIENDA_DEMO["direccion"],
        *[json.dumps(TIENDA_DEMO[c], ensure_ascii=False) for c in campos],
    )
    with transaccion() as t:
        t.ejecutar(
            "INSERT INTO tienda (id, nombre, direccion, horarios, envios, devoluciones, metodos_pago) "
            "VALUES (1, ?, ?, ?, ?, ?, ?) "
            "ON CONFLICT (id) DO UPDATE SET nombre = excluded.nombre, direccion = excluded.direccion, "
            "horarios = excluded.horarios, envios = excluded.envios, devoluciones = excluded.devoluciones, "
            "metodos_pago = excluded.metodos_pago",
            fila,
        )
    print(f"Tienda guardada: {TIENDA_DEMO['nombre']}")


def asignar_tallas() -> None:
    cambios = []
    for categoria, tallas in TALLAS_POR_CATEGORIA.items():
        productos = consultar("SELECT sku, talla FROM productos WHERE categoria = ?", (categoria,))
        pendientes = [p for p in productos if p["talla"] not in tallas]
        cambios += [(_talla_para(p["sku"], tallas), p["sku"]) for p in pendientes]
        print(f"  {categoria:<11} {len(productos):>5} productos, {len(pendientes):>5} con talla asignada {tallas}")
    with transaccion() as t:
        t.ejecutar_muchos("UPDATE productos SET talla = ? WHERE sku = ?", cambios)


def importar_inventario_si_falta() -> None:
    """Importa productos y ventas del Excel de Amazon Fashion si la base está vacía."""
    try:
        hay_productos = bool(consultar("SELECT sku FROM productos LIMIT 1"))
    except Exception:
        hay_productos = False  # la base o la tabla aún no existen
    if hay_productos:
        print("Inventario: ya estaba importado.")
        return
    print(f"Inventario: importando {EXCEL_INVENTARIO.name} ...")
    hojas = leer_archivo(EXCEL_INVENTARIO.name, EXCEL_INVENTARIO.read_bytes())
    resultado = importar_tablas(hojas, reemplazar=True)
    for hoja in resultado["hojas"]:
        if hoja["tipo"] != "ignorada":
            print(f"  {hoja['hoja']}: {hoja['filas_importadas']} filas importadas")


def limpiar_categorias_y_detalle() -> None:
    """Corrige categorías y guarda público y descripción de cada producto."""
    excel = pd.read_excel(EXCEL_INVENTARIO, sheet_name="productos", dtype=str).fillna("")
    en_base = {p["sku"] for p in consultar("SELECT sku FROM productos")}
    detalle, categorias = [], []
    for fila in excel.to_dict("records"):
        if fila["sku"] not in en_base:
            continue
        descripcion = fila["nombre_original"].strip()
        texto = descripcion.lower()
        detalle.append((fila["sku"], _publico(fila["nombre"], texto), descripcion[:300]))
        nueva = _categoria_limpia(fila["categoria"], texto)
        nombre = fila["nombre"]
        if nueva != fila["categoria"]:
            # Un disfraz ya no se llama "Vestido…": así el extractor de entidades del
            # primer parcial no confunde «vestidos» con la categoría de disfraces
            prefijo = "Disfraz o pijama" if nueva == CATEGORIA_DISFRACES else "Artículo"
            nombre = re.sub(r"^(Vestido|Falda)\b", prefijo, nombre)
        categorias.append((nueva, nombre, fila["sku"]))
    with transaccion() as t:
        t.ejecutar(
            "CREATE TABLE IF NOT EXISTS productos_detalle ("
            "sku VARCHAR(50) PRIMARY KEY, publico VARCHAR(20), descripcion TEXT)"
        )
        t.ejecutar("DELETE FROM productos_detalle")
        t.ejecutar_muchos("INSERT INTO productos_detalle (sku, publico, descripcion) VALUES (?, ?, ?)", detalle)
        t.ejecutar_muchos("UPDATE productos SET categoria = ?, nombre = ? WHERE sku = ?", categorias)
    resumen: Dict[str, int] = {}
    for categoria, _, _ in categorias:
        resumen[categoria] = resumen.get(categoria, 0) + 1
    print("Categorías corregidas: " + ", ".join(
        f"{c} {resumen.get(c, 0)}" for c in ("vestidos", "faldas", CATEGORIA_DISFRACES, CATEGORIA_OTROS)))
    print(f"Detalle (público y descripción) guardado para {len(detalle)} productos.")


def main() -> None:
    print(f"Base de datos: {descripcion_base()}")
    importar_inventario_si_falta()
    cargar_tienda()
    limpiar_categorias_y_detalle()
    print("Tallas de la tienda:")
    asignar_tallas()
    print("Listo.")


if __name__ == "__main__":
    main()
