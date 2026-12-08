// Cliente del agente de IA "Asistente de compra" (segundo parcial).
// Habla con POST /agente/chat del backend FastAPI. A diferencia del chat del
// primer parcial, aquí NO hay simulador de respaldo: si el backend no responde,
// se informa el error tal cual (es uno de los casos de prueba del enunciado).

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// El agente puede encadenar varias llamadas a Gemini: se le da hasta 90 s
const TIMEOUT_MS = 90000

export async function enviarMensajeAgente(mensaje, sesionId) {
  const controller = new AbortController()
  const timeoutId = setTimeout(() => controller.abort(), TIMEOUT_MS)
  try {
    const response = await fetch(`${API_BASE_URL}/agente/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ mensaje, sesion_id: sesionId || null }),
      signal: controller.signal,
    })
    const data = await response.json().catch(() => ({}))
    if (!response.ok) {
      return { ok: false, error: data.detalle || `El backend respondió HTTP ${response.status}.` }
    }
    return { ok: true, ...data }
  } catch (err) {
    const error = err.name === 'AbortError'
      ? 'El agente tardó demasiado en responder. Inténtalo de nuevo.'
      : 'No se pudo conectar con el backend (FastAPI en el puerto 8000). ¿Está encendido?'
    return { ok: false, error }
  } finally {
    clearTimeout(timeoutId)
  }
}

export async function reiniciarConversacion(sesionId) {
  if (!sesionId) return
  try {
    await fetch(`${API_BASE_URL}/agente/reiniciar`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ sesion_id: sesionId }),
    })
  } catch {
    // Si el backend está apagado no hay memoria que borrar
  }
}
