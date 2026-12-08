// Apartado "Asistente de compra · Agente IA" (segundo parcial).
// Izquierda: la conversación con el agente.
// Derecha: la traza del último mensaje, para ver los patrones en acción:
//   - Patrón 7 (Router y especialistas): clasificación del modelo del primer parcial,
//     puntaje por especialista y quién decidió la ruta (clasificador o Gemini).
//   - Patrón 1 (Tool use): herramientas que pidió Gemini, con argumentos y resultados.

import React, { useEffect, useRef, useState } from 'react'
import { enviarMensajeAgente, reiniciarConversacion } from '../api/agente.js'
import '../assets/agente.css'

const SUGERENCIAS = [
  '¿Tienen jeans azules talla 32?',
  '¿Qué me recomiendas para una fiesta? Tengo 200 Bs',
  '¿Hacen delivery? ¿Aceptan tarjeta?',
  'Quiero comprar algo',
  '¿Quién ganó el mundial?',
]

const SALUDO = {
  rol: 'agente',
  texto:
    'Hola, soy el asistente de compra de AURA_BOUTIQUE. Puedo buscar prendas con su precio, talla y stock, ' +
    'recomendarte qué comprar o informarte sobre la tienda. ¿Qué estás buscando?',
}

const NOMBRE_RUTA = {
  productos: 'Especialista de productos',
  recomendacion: 'Especialista de recomendación',
  informacion: 'Especialista de información',
  conversacion: 'Conversación (respuesta fija)',
  fuera_de_alcance: 'Fuera de alcance (respuesta fija)',
  servicio_no_disponible: 'Servicio de predicción caído',
}

const NOMBRE_METODO = {
  clasificador: 'el clasificador (confianza suficiente)',
  gemini_desambigua: 'Gemini (el clasificador dudó)',
  servicio_caido: 'nadie: /predict no respondió',
}

const NOMBRE_ESTADO = {
  respondido: 'Respondido',
  entrada_invalida: 'Entrada inválida',
  servicio_no_disponible: 'Servicio de predicción no disponible',
  error_llm: 'Gemini no disponible',
  tope_alcanzado: 'Tope de pasos alcanzado',
}

const pct = (v) => (v == null ? '—' : `${(v * 100).toFixed(1)} %`)

// Muestra **negritas** y saltos de línea sin interpretar HTML
export function TextoFormateado({ texto }) {
  return texto.split('\n').map((linea, i) => (
    <p key={i} className="ag-line">
      {linea.split(/(\*\*[^*]+\*\*)/g).map((trozo, j) =>
        trozo.startsWith('**') && trozo.endsWith('**') ? <strong key={j}>{trozo.slice(2, -2)}</strong> : trozo
      )}
    </p>
  ))
}

function Herramienta({ evento, indice }) {
  const [abierta, setAbierta] = useState(false)
  const ok = evento.resultado?.ok !== false
  return (
    <li className={`ag-tool ${ok ? '' : 'is-error'}`}>
      <button type="button" className="ag-tool-head" onClick={() => setAbierta((v) => !v)}>
        <span className="ag-tool-num">{indice}</span>
        <code className="ag-tool-name">{evento.nombre}</code>
        <span className={`ag-badge ${ok ? 'ok' : 'error'}`}>{ok ? 'ok' : 'error'}</span>
        <span className="ag-tool-toggle">{abierta ? '−' : '+'}</span>
      </button>
      <div className="ag-tool-args">
        <code>{JSON.stringify(evento.argumentos)}</code>
      </div>
      {abierta && <pre className="ag-tool-result">{JSON.stringify(evento.resultado, null, 2)}</pre>}
    </li>
  )
}

export function PanelTraza({ ultimo }) {
  if (!ultimo) {
    return (
      <div className="ag-trace-empty">
        Envía un mensaje para ver aquí cómo decide el agente: la ruta del router y las herramientas que usa.
      </div>
    )
  }
  const { ruta, eventos = [] } = ultimo
  const herramientas = eventos.filter((e) => e.tipo === 'herramienta')
  const errores = eventos.filter((e) => e.tipo === 'error')
  const decisionesLlm = eventos.filter((e) => e.tipo === 'llamada_llm')
  const maxPuntaje = Math.max(...Object.values(ruta?.puntajes || { x: 1 }), 0.0001)

  return (
    <div className="ag-trace">
      <div className="ag-trace-summary">
        <span className={`ag-badge ${ultimo.estado === 'respondido' ? 'ok' : 'warn'}`}>
          {NOMBRE_ESTADO[ultimo.estado] || ultimo.estado}
        </span>
        <span>{ultimo.duracion_seg} s</span>
        <span>{ultimo.llamadas_llm} llamadas a Gemini</span>
        <span className="ag-muted">traza {ultimo.traza_id}</span>
      </div>

      <section className="ag-block">
        <h4 className="ag-block-title"><span className="ag-pattern">Patrón 7</span> Router y especialistas</h4>
        {ruta ? (
          <>
            <p className="ag-route">→ {NOMBRE_RUTA[ruta.especialista] || ruta.especialista}</p>
            <p className="ag-muted">Decidió {NOMBRE_METODO[ruta.metodo] || ruta.metodo}</p>
            {ruta.intencion && (
              <p>
                Clasificador del primer parcial: <code>{ruta.intencion}</code> ({pct(ruta.probabilidad)})
              </p>
            )}
            {Object.keys(ruta.puntajes || {}).length > 0 && (
              <div className="ag-scores">
                {Object.entries(ruta.puntajes).map(([nombre, valor]) => (
                  <div key={nombre} className="ag-score-row" title={`${nombre}: ${pct(valor)}`}>
                    <span className="ag-score-label">{nombre}</span>
                    <span className="ag-score-track">
                      <span className="ag-score-fill" style={{ width: `${(valor / maxPuntaje) * 100}%` }} />
                    </span>
                    <span className="ag-score-value">{pct(valor)}</span>
                  </div>
                ))}
                <p className="ag-muted ag-small">Puntaje = suma del top 3 por especialista · umbral 55 %</p>
              </div>
            )}
            {ruta.motivo && <p className="ag-reason">“{ruta.motivo}”</p>}
          </>
        ) : (
          <p className="ag-muted">La entrada no pasó la validación: no se consultó al router.</p>
        )}
      </section>

      <section className="ag-block">
        <h4 className="ag-block-title"><span className="ag-pattern">Patrón 1</span> Tool use</h4>
        {herramientas.length ? (
          <ol className="ag-tools">
            {herramientas.map((e, i) => <Herramienta key={i} evento={e} indice={i + 1} />)}
          </ol>
        ) : (
          <p className="ag-muted">No se ejecutaron herramientas.</p>
        )}
        {decisionesLlm.length > 0 && (
          <p className="ag-muted ag-small">
            Decisiones de Gemini:{' '}
            {decisionesLlm.map((d) => `${d.agente}${d.decision && typeof d.decision === 'string' ? ` → ${d.decision}` : ''}`).join(' · ')}
          </p>
        )}
        {ultimo.modelos_gemini?.length > 0 && (
          <p className="ag-muted ag-small">Modelo: {ultimo.modelos_gemini.join(', ')}</p>
        )}
      </section>

      {errores.length > 0 && (
        <section className="ag-block ag-block-error">
          <h4 className="ag-block-title">Errores registrados</h4>
          <ul>
            {errores.map((e, i) => <li key={i}><strong>{e.origen}:</strong> {String(e.detalle)}</li>)}
          </ul>
        </section>
      )}
    </div>
  )
}

export default function AgenteCompra({ onVolver }) {
  const [mensajes, setMensajes] = useState([SALUDO])
  const [entrada, setEntrada] = useState('')
  const [cargando, setCargando] = useState(false)
  const [sesionId, setSesionId] = useState(null)
  const [ultimo, setUltimo] = useState(null)
  const finRef = useRef(null)

  useEffect(() => {
    finRef.current?.scrollIntoView({ behavior: 'smooth', block: 'end' })
  }, [mensajes, cargando])

  async function enviar(texto) {
    const mensaje = texto ?? entrada
    if (cargando) return
    setEntrada('')
    setMensajes((prev) => [...prev, { rol: 'cliente', texto: mensaje }])
    setCargando(true)
    const r = await enviarMensajeAgente(mensaje, sesionId)
    setCargando(false)
    if (!r.ok) {
      setMensajes((prev) => [...prev, { rol: 'agente', texto: r.error, error: true }])
      return
    }
    setSesionId(r.sesion_id)
    setUltimo(r)
    setMensajes((prev) => [
      ...prev,
      { rol: 'agente', texto: r.respuesta, ruta: r.ruta?.especialista, error: r.estado !== 'respondido' },
    ])
  }

  async function nuevaConversacion() {
    await reiniciarConversacion(sesionId)
    setSesionId(null)
    setUltimo(null)
    setMensajes([SALUDO])
  }

  return (
    <div className="ag-root">
      <header className="ag-header">
        <div>
          <button type="button" className="ag-back" onClick={onVolver}>← Volver a la colección</button>
          <h2 className="ag-title">Asistente de compra · Agente IA</h2>
          <p className="ag-subtitle">
            Gemini + el clasificador del primer parcial · Patrones: Router y especialistas, Tool use
          </p>
        </div>
        <button type="button" className="ag-secondary" onClick={nuevaConversacion} disabled={cargando}>
          Nueva conversación
        </button>
      </header>

      <div className="ag-layout">
        <section className="ag-chat" aria-label="Conversación con el agente">
          <div className="ag-messages">
            {mensajes.map((m, i) => (
              <div key={i} className={`ag-msg ${m.rol} ${m.error ? 'is-error' : ''}`}>
                {m.rol === 'agente' && m.ruta && (
                  <span className="ag-msg-route">{NOMBRE_RUTA[m.ruta] || m.ruta}</span>
                )}
                <TextoFormateado texto={m.texto || ''} />
              </div>
            ))}
            {cargando && (
              <div className="ag-msg agente ag-typing">
                Pensando<span>.</span><span>.</span><span>.</span>
              </div>
            )}
            <div ref={finRef} />
          </div>

          <div className="ag-suggestions">
            {SUGERENCIAS.map((s) => (
              <button key={s} type="button" className="ag-chip" onClick={() => enviar(s)} disabled={cargando}>
                {s}
              </button>
            ))}
          </div>

          <form
            className="ag-input-row"
            onSubmit={(e) => {
              e.preventDefault()
              enviar()
            }}
          >
            <input
              className="ag-input"
              value={entrada}
              onChange={(e) => setEntrada(e.target.value)}
              placeholder="Escribe tu consulta, por ejemplo: vestidos talla M por menos de 150 Bs"
              maxLength={600}
              disabled={cargando}
            />
            <button type="submit" className="ag-send" disabled={cargando}>Enviar</button>
          </form>
        </section>

        <aside className="ag-trace-panel" aria-label="Traza del agente">
          <h3 className="ag-panel-title">¿Cómo decidió el agente?</h3>
          <PanelTraza ultimo={ultimo} />
        </aside>
      </div>
    </div>
  )
}
