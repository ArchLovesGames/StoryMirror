const API_BASE_URL = 'http://localhost:8000'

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
  const data = await requestJson('/analyze', {
    method: 'POST',
    body: JSON.stringify({ storyText, story_text: storyText, text: storyText }),
  })

  return data.feedback || data.analysis || data
}

export async function generateNarration(storyText) {
  return requestJson('/tts', {
    method: 'POST',
    body: JSON.stringify({ storyText, story_text: storyText, text: storyText }),
  })
}

export async function getMetrics() {
  return requestJson('/metrics')
}
