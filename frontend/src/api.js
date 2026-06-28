const API_BASE_URLS = ['http://localhost:8000', 'http://127.0.0.1:8000']

async function requestJson(path, options = {}) {
  const { headers, ...requestOptions } = options

  let lastError = null

  for (const baseUrl of API_BASE_URLS) {
    try {
      const response = await fetch(`${baseUrl}${path}`, {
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
    } catch (error) {
      lastError = error
    }
  }

  throw lastError || new Error('Backend request failed')
}

export async function analyzeStory(storyText) {
  const data = await requestJson('/analyze', {
    method: 'POST',
    body: JSON.stringify({ story_text: storyText }),
  })

  return data.feedback || data.analysis || data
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
