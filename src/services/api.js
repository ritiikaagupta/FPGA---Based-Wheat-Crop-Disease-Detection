const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000').replace(/\/$/, '')

async function request(path, options = {}) {
  let response
  try {
    response = await fetch(`${API_BASE_URL}${path}`, options)
  } catch {
    const error = new Error('Backend unavailable. Check that your FastAPI server is running and the API URL is correct.')
    error.code = 'BACKEND_UNAVAILABLE'
    throw error
  }

  let data
  try { data = await response.json() } catch { data = null }
  if (!response.ok) {
    const detail = data?.detail || data?.message || `Request failed (${response.status})`
    const error = new Error(typeof detail === 'string' ? detail : 'The server rejected this request.')
    error.status = response.status
    error.code = response.status === 422 ? 'INVALID_IMAGE' : 'API_ERROR'
    throw error
  }
  return data
}

export function getHealth() {
  return request('/api/health')
}

export function getModelInfo() {
  return request('/api/model-info')
}

export function predictDisease(imageFile) {
  if (!(imageFile instanceof File)) return Promise.reject(new Error('Please select a valid image file.'))
  const formData = new FormData()
  formData.append('file', imageFile)
  return request('/api/predict', { method: 'POST', body: formData })
}

export { API_BASE_URL }
