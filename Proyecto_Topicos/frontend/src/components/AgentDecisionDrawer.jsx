// Panel lateral "Cómo decidió el agente" (segundo parcial).
// Va junto al panel "Cómo se procesa el texto" (primer parcial) en la pantalla
// principal, con el mismo botón "<" para abrirlo y cerrarlo. Muestra la traza
// del último mensaje: la ruta del router (patrón 7) y las herramientas (patrón 1).

import React from 'react'
import { PanelTraza } from './AgenteCompra.jsx'

export default function AgentDecisionDrawer({ isOpen = false, ultimo, onToggle }) {
  return (
    <aside className={`nlp-drawer glass-drawer agente-drawer ${isOpen ? 'is-open' : ''}`}>
      <button
        type="button"
        className={`recorrer-toggle-btn ${isOpen ? 'panel-open' : ''}`}
        onClick={onToggle}
        title={isOpen ? 'Ocultar el panel del agente' : 'Ver cómo decidió el agente'}
      >
        <span className="recorrer-icon">{isOpen ? '›' : '‹'}</span>
        {!isOpen && <span className="vertical-text">CÓMO DECIDIÓ EL AGENTE</span>}
      </button>

      {isOpen && (
        <div className="drawer-inner">
          <div className="panel-header">
            <div className="header-left">
              <button type="button" className="back-btn" onClick={onToggle} title="Cerrar panel">‹</button>
              <div>
                <span className="panel-tag">PROYECTO FINAL · AGENTE IA</span>
                <h3 className="panel-title">Cómo decidió el agente</h3>
              </div>
            </div>
            <span className="model-pill">Gemini + Router</span>
          </div>

          <div className="pipeline-intro">
            <div className="pipeline-main-title">CÓMO DECIDIÓ EL AGENTE</div>
            <p className="pipeline-subtitle">
              Patrón 7: el clasificador del primer parcial elige al especialista. Patrón 1: Gemini pide herramientas
              y el código las ejecuta.
            </p>
          </div>

          {ultimo?.admin ? (
            <div className="ag-block">
              <h4 className="ag-block-title"><span className="ag-pattern">Admin</span> Consulta de administración</h4>
              <p className="ag-muted" style={{ fontSize: 13, lineHeight: 1.5 }}>
                El clasificador del primer parcial detectó <code>{ultimo.intencion}</code> ({(ultimo.probabilidad * 100).toFixed(1)} %).
                Las consultas de administración las sigue respondiendo el asistente del primer parcial (<code>POST /chat</code>),
                sin pasar por el agente de compra.
              </p>
            </div>
          ) : (
            <PanelTraza ultimo={ultimo} />
          )}
        </div>
      )}
    </aside>
  )
}
