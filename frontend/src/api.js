export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

async function requestJson(path, options = {}) {
  const { headers, ...requestOptions } = options

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...requestOptions,
    headers: {
      'Content-Type': 'application/json',
      ...headers,
    },
  })

  if (!response.ok) {
    throw new Error(`Backend request failed with status ${response.status}`)
  }

  return response.json()
}

export async function analyzeStory(storyText) {
  console.log('Calling backend /analyze')

  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ story_text: storyText }),
  })

  console.log('backend response status', response.status)

  if (!response.ok) {
    throw new Error(`Backend /analyze failed with status ${response.status}`)
  }

  const data = await response.json()
  console.log('backend response JSON', data)

  return data
}

export async function generateNarration(storyText) {
  return requestJson('/tts', {
    method: 'POST',
    body: JSON.stringify({ story_text: storyText }),
  })
}

export async function getMetrics() {
  return requestJson('/metrics')
}

export async function getHealth() {
  return requestJson('/health')
}
