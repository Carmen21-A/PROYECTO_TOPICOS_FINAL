"""PATRÓN 1 · TOOL USE — Las herramientas del agente.

Cada herramienta tiene un contrato que ve Gemini (nombre, descripción y
argumentos en JSON Schema) y una función de Python que solo ejecuta nuestro
código. Gemini nunca ejecuta nada: devuelve una petición con nombre y
argumentos, y RegistroHerramientas la valida, la ejecuta y devuelve el resultado.

Herramientas:
  clasificar_intencion  -> servicio de predicción del PRIMER PARCIAL (POST /predict)
  buscar_productos      -> productos con stock en la base de la tienda
  consultar_producto    -> detalle y stock de un SKU
  productos_populares   -> los más vendidos con stock (para recomendar)
  info_tienda          -> horarios, dirección, envíos, devoluciones y pagos
"""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

import httpx
from google.genai import types

from agente import config
from src.data.conexion import consultar
from src.data.inventario import datos_tienda


# ---------------------------------------------------------------------------
# Contrato y registro
# ---------------------------------------------------------------------------
@dataclass
class Herramienta:
    nombre: str
    descripcion: str
    parametros: Dict[str, Any]  # JSON Schema de los argumentos
    funcion: Callable[..., Dict[str, Any]]

    def a_declaracion(self) -> types.FunctionDeclaration:
        """Lo que ve Gemini: identidad, cuándo usarla y qué argumentos lleva."""
        return types.FunctionDeclaration(
            name=self.nombre,
            description=self.descripcion,
            parameters_json_schema=self.parametros,
        )


def _validar(argumentos: Dict[str, Any], esquema: Dict[str, Any]) -> Optional[str]:
    """Validación mínima de argumentos contra el esquema. Devuelve el error o None."""
    propiedades = esquema.get("properties", {})
    for requerido in esquema.get("required", []):
        if argumentos.get(requerido) in (None, ""):
            return f"falta el argumento obligatorio '{requerido}'"
    for nombre, valor in argumentos.items():
        regla = propiedades.get(nombre)
        if regla is None:
            return f"argumento desconocido '{nombre}'"
        if valor is None:
            continue
        tipo = regla.get("type")
        if tipo == "string" and not isinstance(valor, str):
            return f"'{nombre}' debe ser texto"
        if tipo in ("number", "integer") and (isinstance(valor, bool) or not isinstance(valor, (int, float))):
            return f"'{nombre}' debe ser un número"
        if "enum" in regla and valor not in regla["enum"]:
            return f"'{nombre}' debe ser uno de {regla['enum']}"
        if "minimum" in regla and valor < regla["minimum"]:
            return f"'{nombre}' debe ser como mínimo {regla['minimum']}"
        if "maximum" in regla and valor > regla["maximum"]:
            return f"'{nombre}' debe ser como máximo {regla['maximum']}"
        if "maxLength" in regla and len(valor) > regla["maxLength"]:
            return f"'{nombre}' supera {regla['maxLength']} caracteres"
    return None


@dataclass
class RegistroHerramientas:
    """Conjunto de herramientas permitidas para un flujo, con tope de llamadas."""

    herramientas: List[Herramienta]
    max_llamadas: int = config.MAX_LLAMADAS_HERRAMIENTAS
    llamadas: int = field(default=0, init=False)

    def a_gemini(self) -> List[types.Tool]:
        return [types.Tool(function_declarations=[h.a_declaracion() for h in self.herramientas])]

    def nombres(self) -> List[str]:
        return [h.nombre for h in self.herramientas]

    def ejecutar(self, nombre: str, argumentos: Dict[str, Any]) -> Dict[str, Any]:
        """Valida y ejecuta una petición de Gemini. Nunca lanza excepciones:
        los errores vuelven a Gemini como resultado para que decida qué hacer."""
        herramienta = next((h for h in self.herramientas if h.nombre == nombre), None)
        if herramienta is None:
            return {"ok": False, "error": f"Herramienta '{nombre}' no permitida en este flujo."}
        if self.llamadas >= self.max_llamadas:
            return {"ok": False, "error": f"Límite de {self.max_llamadas} herramientas alcanzado: responde con lo que ya sabes."}
        self.llamadas += 1
        error = _validar(argumentos, herramienta.parametros)
        if error:
            return {"ok": False, "error": f"Argumentos inválidos: {error}."}
        try:
            return herramienta.funcion(**argumentos)
        except Exception as e:
            return {"ok": False, "error": f"Fallo interno de la herramienta: {e}"}


# ---------------------------------------------------------------------------
# 1. clasificar_intencion: el servicio de predicción del primer parcial
# ---------------------------------------------------------------------------
def clasificar_intencion(texto: str) -> Dict[str, Any]:
    """Llama por HTTP a POST /predict (modelo de Regresión Logística del primer parcial)."""
    url = f"{config.URL_SERVICIO_PREDICCION}/predict"
    try:
        respuesta = httpx.post(url, json={"texto": texto}, timeout=config.TIMEOUT_PREDICCION_S)
    except httpx.TimeoutException:
        return {"ok": False, "servicio_disponible": False,
                "error": f"El servicio de predicción no respondió en {config.TIMEOUT_PREDICCION_S} s."}
    except httpx.HTTPError as e:
        return {"ok": False, "servicio_disponible": False,
                "error": f"El servicio de predicción no está disponible ({type(e).__name__})."}
    if respuesta.status_code != 200:
        return {"ok": False, "servicio_disponible": False,
                "error": f"El servicio de predicción respondió HTTP {respuesta.status_code}."}
    datos = respuesta.json()
    return {
        "ok": True,
        "intencion": datos["intencion"],
        "probabilidad": datos["probabilidad"],
        "top3": datos["top3"],
    }


# ---------------------------------------------------------------------------
# 2. buscar_productos
# ---------------------------------------------------------------------------
def _con_precio_bs(fila: Dict[str, Any]) -> Dict[str, Any]:
    """Copia la fila cambiando "precio" por "precio_bs" redondeado a 2 decimales."""
    producto = {k: v for k, v in fila.items() if k != "precio"}
    producto["precio_bs"] = round(float(fila["precio"]), 2)
    return producto


def _normalizar_talla(talla: str) -> str:
    return talla.strip().upper()


def _condiciones(
    categoria: Optional[str] = None,
    talla: Optional[str] = None,
    color: Optional[str] = None,
    precio_max: Optional[float] = None,
    palabra_clave: Optional[str] = None,
    publico: Optional[str] = None,
    estilo: Optional[str] = None,
) -> Tuple[str, List[Any], str, List[Any]]:
    """Arma el WHERE común a las búsquedas (p = productos, d = productos_detalle).

    Devuelve también una expresión de orden: cuántas palabras del estilo cumple
    cada producto, para que primero salgan los que cumplen más (largo Y con brillos)."""
    condiciones, parametros = ["p.stock > 0"], []
    if categoria:
        condiciones.append("p.categoria = ?")
        parametros.append(categoria)
    else:
        # Disfraces, pijamas y artículos mal clasificados solo aparecen si se piden
        condiciones.append("p.categoria NOT IN (?, ?)")
        parametros += ["disfraces y pijamas", "otros"]
    if talla:
        condiciones.append("UPPER(p.talla) = ?")
        parametros.append(_normalizar_talla(talla))
    if color:
        condiciones.append("LOWER(p.color) = ?")
        parametros.append(color.strip().lower())
    if precio_max is not None:
        condiciones.append("p.precio <= ?")
        parametros.append(float(precio_max))
    if palabra_clave:
        condiciones.append("LOWER(p.nombre) LIKE ?")
        parametros.append(f"%{palabra_clave.strip().lower()}%")
    if publico:
        condiciones.append("d.publico = ?")
        parametros.append(publico)
    orden, parametros_orden = "", []
    if estilo:
        # Palabras clave en inglés: basta con una; las que cumplen más van primero
        palabras = [p.strip().lower() for p in estilo.split(",") if p.strip()][:6]
        if palabras:
            condiciones.append("(" + " OR ".join("LOWER(d.descripcion) LIKE ?" for _ in palabras) + ")")
            parametros += [f"%{p}%" for p in palabras]
            coincidencias = " + ".join("CASE WHEN LOWER(d.descripcion) LIKE ? THEN 1 ELSE 0 END" for _ in palabras)
            orden = f"({coincidencias}) DESC, "
            parametros_orden = [f"%{p}%" for p in palabras]
    return " AND ".join(condiciones), parametros, orden, parametros_orden


def _con_descripcion(fila: Dict[str, Any]) -> Dict[str, Any]:
    producto = _con_precio_bs(fila)
    producto["descripcion_en"] = (fila.get("descripcion") or "")[:140]
    producto.pop("descripcion", None)
    return producto


def buscar_productos(
    categoria: Optional[str] = None,
    talla: Optional[str] = None,
    color: Optional[str] = None,
    precio_max: Optional[float] = None,
    palabra_clave: Optional[str] = None,
    publico: Optional[str] = None,
    estilo: Optional[str] = None,
    limite: int = 5,
) -> Dict[str, Any]:
    """Busca productos CON STOCK que cumplan todos los filtros (más vendidos primero)."""
    filtros = dict(categoria=categoria, talla=talla, color=color, precio_max=precio_max,
                   palabra_clave=palabra_clave, publico=publico, estilo=estilo)
    if not any(filtros.values()):
        return {"ok": False, "error": "Indica al menos un filtro (categoria, talla, color, precio_max, publico, estilo...)."}

    donde, parametros, orden, parametros_orden = _condiciones(**filtros)
    total = consultar(
        f"SELECT COUNT(*) AS n FROM productos p LEFT JOIN productos_detalle d ON d.sku = p.sku WHERE {donde}",
        parametros,
    )[0]["n"]
    limite = max(1, min(int(limite), config.MAX_PRODUCTOS_RESULTADO))
    # Más vendidos primero (ventas reales); a igual venta, el más barato
    filas = consultar(
        "SELECT p.sku, p.nombre, p.categoria, p.talla, p.color, p.precio, p.stock, d.publico, d.descripcion "
        "FROM productos p LEFT JOIN productos_detalle d ON d.sku = p.sku "
        "LEFT JOIN (SELECT sku, SUM(cantidad) AS unidades FROM ventas GROUP BY sku) v ON v.sku = p.sku "
        f"WHERE {donde} "
        f"ORDER BY {orden}COALESCE(v.unidades, 0) DESC, p.precio ASC LIMIT {limite}",
        parametros + parametros_orden,
    )
    resultado: Dict[str, Any] = {
        "ok": True,
        "filtros": {k: v for k, v in filtros.items() if v},
        "total_encontrados": int(total),
        "productos": [_con_descripcion(f) for f in filas],
    }
    if total == 0 and categoria:
        # Ayuda a Gemini a proponer alternativas reales en lugar de inventarlas
        resultado["tallas_de_la_categoria"] = config.TALLAS_POR_CATEGORIA.get(categoria, [])
        colores = consultar(
            "SELECT DISTINCT LOWER(color) AS color FROM productos WHERE categoria = ? AND color IS NOT NULL AND stock > 0",
            (categoria,),
        )
        resultado["colores_con_stock"] = sorted(c["color"] for c in colores)[:15]
    return resultado


# ---------------------------------------------------------------------------
# 3. consultar_producto
# ---------------------------------------------------------------------------
def consultar_producto(sku: str) -> Dict[str, Any]:
    filas = consultar(
        "SELECT sku, nombre, categoria, talla, color, precio, stock FROM productos WHERE sku = ?",
        (sku.strip().upper(),),
    )
    if not filas:
        return {"ok": False, "error": f"No existe el producto con SKU {sku}."}
    producto = filas[0]
    producto["precio_bs"] = round(float(producto.pop("precio")), 2)
    producto["disponible"] = producto["stock"] > 0
    return {"ok": True, "producto": producto}


# ---------------------------------------------------------------------------
# 4. productos_populares (para recomendar)
# ---------------------------------------------------------------------------
def productos_populares(
    categoria: Optional[str] = None,
    talla: Optional[str] = None,
    precio_max: Optional[float] = None,
    publico: Optional[str] = None,
    estilo: Optional[str] = None,
    limite: int = 5,
) -> Dict[str, Any]:
    """Los productos con stock más vendidos según la tabla de ventas real."""
    donde, parametros, orden, parametros_orden = _condiciones(
        categoria=categoria, talla=talla, precio_max=precio_max, publico=publico, estilo=estilo)
    limite = max(1, min(int(limite), config.MAX_PRODUCTOS_RESULTADO))
    filas = consultar(
        "SELECT p.sku, p.nombre, p.categoria, p.talla, p.color, p.precio, p.stock, d.publico, d.descripcion, "
        "SUM(v.cantidad) AS unidades_vendidas "
        "FROM ventas v JOIN productos p ON p.sku = v.sku LEFT JOIN productos_detalle d ON d.sku = p.sku "
        f"WHERE {donde} "
        "GROUP BY p.sku, p.nombre, p.categoria, p.talla, p.color, p.precio, p.stock, d.publico, d.descripcion "
        f"ORDER BY {orden}unidades_vendidas DESC, p.precio ASC LIMIT {limite}",
        parametros + parametros_orden,
    )
    return {
        "ok": True,
        "criterio": "más vendidos (tabla ventas)",
        "productos": [{**_con_descripcion(f), "unidades_vendidas": int(f["unidades_vendidas"])} for f in filas],
    }


# ---------------------------------------------------------------------------
# 5. info_tienda
# ---------------------------------------------------------------------------
TEMAS_TIENDA = ["horarios_ubicacion", "envios", "devoluciones", "metodos_pago", "todo"]


def info_tienda(tema: str) -> Dict[str, Any]:
    tienda = datos_tienda()
    if not tienda:
        return {"ok": False, "error": "La información de la tienda no está cargada."}
    if tema == "todo":
        return {"ok": True, **tienda}
    if tema == "horarios_ubicacion":
        return {"ok": True, "nombre": tienda["nombre"], "horarios": tienda["horarios"], "direccion": tienda["direccion"]}
    return {"ok": True, "nombre": tienda["nombre"], tema: tienda[tema]}


# ---------------------------------------------------------------------------
# Contratos que ve Gemini
# ---------------------------------------------------------------------------
HERRAMIENTA_CLASIFICAR = Herramienta(
    nombre="clasificar_intencion",
    descripcion=(
        "Clasifica la intención de un mensaje de cliente con el modelo de machine learning "
        "de la tienda (servicio de predicción). Devuelve la intención, su probabilidad y el top 3."
    ),
    parametros={
        "type": "object",
        "properties": {"texto": {"type": "string", "description": "Mensaje del cliente.",
                                 "maxLength": config.MAX_LARGO_MENSAJE}},
        "required": ["texto"],
    },
    funcion=clasificar_intencion,
)

PARAM_PUBLICO = {
    "type": "string", "enum": config.PUBLICOS,
    "description": "Para quién es la prenda. En vestidos y faldas usa 'mujer' salvo que el cliente diga otra cosa.",
}
PARAM_ESTILO = {
    "type": "string", "maxLength": 80,
    "description": (
        "Estilo o tipo que pide el cliente, como palabras clave EN INGLÉS separadas por comas "
        "(se buscan en la descripción original del producto). Ejemplos: largo -> 'maxi,long'; "
        "corto -> 'mini,short'; a media pierna -> 'midi'; ajustado, apretado o de tubo -> 'bodycon,pencil,fitted'; "
        "de campana o acampanado -> 'a-line,flare,skater'; con brillos -> 'sequin,glitter,sparkle'; "
        "de encaje -> 'lace'; floreado -> 'floral'; de fiesta o de noche -> 'party,cocktail,evening'; "
        "sin mangas -> 'sleeveless'; de verano -> 'summer,sundress'."
    ),
}

HERRAMIENTA_BUSCAR = Herramienta(
    nombre="buscar_productos",
    descripcion=(
        "Busca prendas CON STOCK en el inventario real de AURA_BOUTIQUE, las más vendidas primero. "
        "Todos los filtros son opcionales pero se necesita al menos uno. Usa solo datos que dio el cliente. "
        "Cada producto trae 'descripcion_en' (descripción original en inglés) para describir su estilo. "
        "Si no hay resultados, devuelve las tallas y colores que sí existen en esa categoría."
    ),
    parametros={
        "type": "object",
        "properties": {
            "categoria": {"type": "string", "enum": config.CATEGORIAS,
                          "description": "Categoría de la prenda. Blusas = 'camisas'."},
            "talla": {"type": "string", "description": "Talla, por ejemplo S, M, L, XL, XXL o 28 a 42 en pantalones y jeans."},
            "color": {"type": "string", "description": "Color en español y en minúsculas, por ejemplo 'azul'."},
            "precio_max": {"type": "number", "minimum": 0, "description": "Precio máximo en bolivianos (Bs)."},
            "publico": PARAM_PUBLICO,
            "estilo": PARAM_ESTILO,
            "palabra_clave": {"type": "string", "maxLength": 40,
                              "description": "Palabra que debe aparecer en el nombre en español (por ejemplo, una marca)."},
            "limite": {"type": "integer", "minimum": 1, "maximum": config.MAX_PRODUCTOS_RESULTADO,
                       "description": "Cuántos productos devolver (por defecto 5)."},
        },
    },
    funcion=buscar_productos,
)

HERRAMIENTA_PRODUCTO = Herramienta(
    nombre="consultar_producto",
    descripcion="Devuelve el detalle, el precio y el stock actual de un producto a partir de su SKU.",
    parametros={
        "type": "object",
        "properties": {"sku": {"type": "string", "maxLength": 20, "description": "SKU exacto, por ejemplo B0BDR3PQQF."}},
        "required": ["sku"],
    },
    funcion=consultar_producto,
)

HERRAMIENTA_POPULARES = Herramienta(
    nombre="productos_populares",
    descripcion=(
        "Devuelve las prendas CON STOCK más vendidas de AURA_BOUTIQUE según las ventas reales. "
        "Úsala para recomendar. Todos los filtros son opcionales."
    ),
    parametros={
        "type": "object",
        "properties": {
            "categoria": {"type": "string", "enum": config.CATEGORIAS,
                          "description": "Categoría de la prenda. Blusas = 'camisas'."},
            "talla": {"type": "string", "description": "Talla del cliente, si la dio."},
            "precio_max": {"type": "number", "minimum": 0, "description": "Presupuesto máximo en Bs."},
            "publico": PARAM_PUBLICO,
            "estilo": PARAM_ESTILO,
            "limite": {"type": "integer", "minimum": 1, "maximum": config.MAX_PRODUCTOS_RESULTADO},
        },
    },
    funcion=productos_populares,
)

HERRAMIENTA_TIENDA = Herramienta(
    nombre="info_tienda",
    descripcion="Información oficial de AURA_BOUTIQUE: horarios y dirección, envíos, devoluciones o métodos de pago.",
    parametros={
        "type": "object",
        "properties": {"tema": {"type": "string", "enum": TEMAS_TIENDA, "description": "Tema a consultar."}},
        "required": ["tema"],
    },
    funcion=info_tienda,
)

TODAS = [HERRAMIENTA_CLASIFICAR, HERRAMIENTA_BUSCAR, HERRAMIENTA_PRODUCTO,
         HERRAMIENTA_POPULARES, HERRAMIENTA_TIENDA]
