const API = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
async function request(path, options = {}) {
  let response
  try { response = await fetch(`${API}${path}`, options) }
  catch { throw new Error('Backend tidak dapat dihubungi. Jalankan FastAPI di port 8000.') }
  if (!response.ok) {
    const error = await response.json().catch(() => ({}))
    throw new Error(typeof error.detail === 'string' ? error.detail : `HTTP ${response.status}`)
  }
  return response.json()
}
export const getHealth = () => request('/api/health')
export const getModel = () => request('/api/model')
export const analyzeImage = file => { const form = new FormData();form.append('file', file);return request('/api/predict', {method:'POST',body:form}) }
