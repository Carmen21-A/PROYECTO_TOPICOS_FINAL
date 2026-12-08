# PROYECTO_TOPICOS_FINAL — Agente de IA "Asistente de compra"

Agente de inteligencia artificial para **AURA_BOUTIQUE**, la tienda de ropa del primer parcial.
El agente ayuda a un cliente a encontrar prendas reales del inventario (precio, talla y stock),
le recomienda qué comprar y responde sobre la tienda. Usa como herramienta el **servicio de
predicción del primer parcial** (`POST /predict`, clasificador de intenciones) y un modelo de
lenguaje (**Google Gemini**) que decide en cada paso si pide información, ejecuta una herramienta o responde.

## Proyecto base

| | |
|---|---|
| Repositorio original (equipo) | `jleonelf/Proyecto_Topicos`, commit `d6bd349` (tag `entrega-final`) |
| Versión base en este repositorio | tag **`v1.0-primer-parcial`** (commit `c503172`) |
| Código del agente (segundo parcial) | commits posteriores a ese tag (ver [Historial de autoría](#historial-de-autoría)) |

## Historial de autoría

Autora: **Carmen21-A**. Todo el código del agente se agregó después del tag `v1.0-primer-parcial`:

| Commit | Fecha | Contenido |
|---|---|---|
| `dd000e0` | 05/12/2026 | Creación del repositorio |
| `c503172` | 05/12/2026 | Proyecto base del primer parcial (tag `v1.0-primer-parcial`) |
| `8cfc2d2` | 07/12/2026 | Patrón 1 · Tool use: configuración, cliente de Gemini, traza y herramientas |
| `f9e522c` | 07/12/2026 | Patrón 7 · Router y especialistas y flujo `asistente_compra.py` |
| `08b56b4` | 07/12/2026 | Preparación de datos de la tienda y prueba de conexión con Gemini |
| `7de47d5` | 07/12/2026 | API `/agente/*` y 14 pruebas automáticas del agente |
| `57ddb33` | 07/12/2026 | Docker: carga de datos al iniciar y exclusión de `.env` |
| `eddd053` | 07/12/2026 | Frontend: pestaña del agente y panel «¿Cómo decidió el agente?» |
| `f24e21f` | 07/12/2026 | README: versión base, historial de autoría, instalación, configuración y ejecución |
| `41a3c07` | 08/12/2026 | Informe técnico, presentación, diagramas y evidencias de las pruebas |

Para verlo en el repositorio:

```bash
git log --oneline v1.0-primer-parcial..main
```

## Caso de uso

| | |
|---|---|
| **Tarea** | Ayudar a un cliente a encontrar y elegir prendas de AURA_BOUTIQUE. |
| **Entrada** | Un mensaje en lenguaje natural, p. ej. *"¿tienen jeans azules talla 32 por menos de 120 Bs?"* |
| **Resultado verificable** | Productos **reales** de la base de datos con SKU, talla, color, precio y stock (se pueden comprobar en la tabla `productos`), o la información oficial de la tienda. |

## Patrones agénticos

| Patrón | Dónde | Qué hace |
|---|---|---|
| **7. Router y especialistas** | [`backend/agente/patron_07_router_especialistas/`](Proyecto_Topicos/backend/agente/patron_07_router_especialistas/) | Clasifica el mensaje con el modelo del primer parcial, suma las probabilidades del top 3 por especialista y deriva a **productos**, **recomendación**, **información**, conversación o fuera de alcance. Si el puntaje es menor que 0,55, **Gemini decide** la ruta viendo el resultado del clasificador. |
| **1. Tool use** | [`backend/agente/patron_01_tool_use/`](Proyecto_Topicos/backend/agente/patron_01_tool_use/) | Cada especialista usa Gemini con **solo sus herramientas** (`buscar_productos`, `consultar_producto`, `productos_populares`, `info_tienda`, `clasificar_intencion`). Gemini pide la herramienta con sus argumentos; el código la valida, la ejecuta y le devuelve el resultado. |

El flujo completo (validación → router → especialista → registro) está en
[`backend/agente/asistente_compra.py`](Proyecto_Topicos/backend/agente/asistente_compra.py).

```
Mensaje del cliente
  └─ Validación (vacío, > 500 caracteres)
      └─ Router (patrón 7) ── clasificar_intencion → POST /predict (modelo del primer parcial)
          ├─ puntaje ≥ 0,55 → decide el código
          ├─ puntaje < 0,55 → decide Gemini
          └─ /predict caído → mensaje claro al usuario
              ├─ productos       → Gemini + buscar_productos, consultar_producto      (patrón 1)
              ├─ recomendación   → Gemini + productos_populares, buscar_productos      (patrón 1)
              ├─ información     → Gemini + info_tienda                                (patrón 1)
              └─ conversación / fuera de alcance → respuesta fija (sin Gemini)
  └─ Registro de la ejecución → backend/logs/agente.jsonl
```

## Estructura del agente

```
Proyecto_Topicos/backend/agente/
├── config.py                         Límites y ajustes (todos en un lugar)
├── asistente_compra.py               Flujo completo del agente
├── comun/
│   ├── cliente_llm.py                Llamadas a Gemini (reintentos y modelos de respaldo)
│   └── traza.py                      Registro de cada ejecución
├── patron_01_tool_use/               PATRÓN 1
├── patron_07_router_especialistas/   PATRÓN 7
└── preparacion/
    ├── probar_gemini.py              Prueba de conexión con Gemini
    └── cargar_datos_demo.py          Inventario, datos de la tienda y tallas demo
```

Integración web: `POST /agente/chat` en [`backend/api/routes/agente.py`](Proyecto_Topicos/backend/api/routes/agente.py)
y la pestaña **[Asistente de compra · Agente IA]** en
[`frontend/src/components/AgenteCompra.jsx`](Proyecto_Topicos/frontend/src/components/AgenteCompra.jsx),
que muestra la respuesta y la traza (ruta del router y herramientas ejecutadas).

## Instalación (local, sin Docker)

Requisitos: Python 3.11 o superior, Node 18 o superior y una cuenta de Google.

```bash
cd Proyecto_Topicos/backend
python -m venv ../.venv
..\.venv\Scripts\Activate.ps1        # Windows PowerShell · Linux/Mac: source ../.venv/bin/activate
pip install -r requirements.txt
python -m spacy download es_core_news_sm   # si no está instalado

cd ../frontend
npm install
```

## Configuración

1. Crea una clave gratuita en [Google AI Studio](https://aistudio.google.com) → *Claves de API* → *Crear clave de API*.
2. Copia `Proyecto_Topicos/backend/.env.example` como `Proyecto_Topicos/backend/.env` y pega la clave:

```
GEMINI_API_KEY=tu_clave
GEMINI_MODELO=gemini-3.5-flash
```

`.env` está en `.gitignore` y `.dockerignore`: la clave nunca se sube al repositorio ni a la imagen de Docker.

3. Prepara el modelo y los datos (una sola vez), desde `Proyecto_Topicos/backend`:

```bash
python -m src.models.train                    # entrena el clasificador → artifacts/modelo.joblib
python -m agente.preparacion.cargar_datos_demo  # inventario, datos de AURA_BOUTIQUE y tallas
python -m agente.preparacion.probar_gemini      # comprueba que la clave de Gemini funciona
```

## Ejecución

Terminal 1, backend (desde `Proyecto_Topicos/backend`):

```bash
python -m uvicorn api.main:app --port 8000
```

Terminal 2, frontend (desde `Proyecto_Topicos/frontend`):

```bash
npm run dev
```

Abre http://localhost:5173 y entra en la pestaña **[Asistente de compra · Agente IA]**.

También se puede usar por consola (con el backend encendido):

```bash
python -m agente.patron_07_router_especialistas.probar_router
```

Pruebas automáticas del agente (simulan Gemini y `/predict`, no gastan cuota), desde `Proyecto_Topicos/backend`:

```bash
python -m pytest tests/test_agente.py
```

Con Docker: `docker compose up --build` desde `Proyecto_Topicos/` (el contenedor lee la clave de `backend/.env`).

## Datos de demostración

`python -m agente.preparacion.cargar_datos_demo` prepara la base (es repetible):

- Importa el inventario real de Amazon Fashion (8.000 productos y 15.000 ventas) si la base está vacía.
- Guarda los datos de AURA_BOUTIQUE: Radial 27, a 2 cuadras del cuarto anillo; de 9:00 a 21:00;
  sin envíos (se recoge en tienda); devoluciones dentro de 24 horas; solo efectivo.
- Asigna tallas simuladas y deterministas (el dataset casi no trae tallas): poleras y camisas S–XL,
  vestidos M–XXL, pantalones y jeans 28–42.
- Limpia la categoría "vestidos": el dataset incluía disfraces, pijamas, batas, relojes y cinturones
  (en inglés llevan la palabra *dress*). Pasan a "disfraces y pijamas" u "otros"; quedan 409 vestidos reales.
- Guarda en `productos_detalle` el público de cada producto (mujer, hombre, infantil, unisex) y su
  descripción original en inglés. Con ella, `buscar_productos` filtra por **estilo**: Gemini traduce
  "largo con brillos" a `long, sequin, glitter` y salen primero los productos que cumplen más palabras.

## Límites y registro

| Límite | Valor |
|---|---|
| Largo máximo del mensaje | 500 caracteres |
| Vueltas máximas de Gemini por mensaje | 5 |
| Herramientas máximas por mensaje | 6 |
| Productos máximos por búsqueda | 8 |
| Tiempo máximo de `/predict` | 15 s |
| Umbral del router para derivar sin Gemini | 0,55 |

Cada mensaje se registra como una línea JSON en `Proyecto_Topicos/backend/logs/agente.jsonl`:
entrada, ruta elegida y quién la decidió, herramientas con argumentos y resultados, errores,
modelos de Gemini usados, estado y respuesta final.

**Nivel gratuito de Gemini:** cada modelo tiene un límite de peticiones por minuto y por día.
Si el modelo principal agota su cuota, el agente pasa solo a los modelos de respaldo
(`gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`). Los límites se ven en AI Studio → *Límite de frecuencia*.

## Informe y evidencias

- [`informe/TOPICOSPROYECTOFINAL_8.docx`](informe/TOPICOSPROYECTOFINAL_8.docx): informe técnico con el caso de uso,
  la arquitectura, el diagrama del flujo, la justificación de los patrones, la matriz de pruebas, el historial de
  autoría y la declaración de uso de asistentes de IA.
- [`informe/diagramas/`](informe/diagramas/): diagrama del flujo y de la arquitectura.
- [`informe/evidencias/`](informe/evidencias/): capturas y registros de ejecución de los casos de prueba C1 a C7.
