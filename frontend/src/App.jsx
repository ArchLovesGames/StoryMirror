import { useState } from 'react'
import './App.css'

const metrics = [
  { label: 'Offline Mode', value: 'Ready' },
  { label: 'CPU-only inference', value: 'Ready' },
  { label: 'Last inference time', value: 'Not run yet' },
  { label: 'Memory usage', value: 'Not run yet' },
]

function App() {
  const [storyText, setStoryText] = useState('')
  const [uploadError, setUploadError] = useState('')
  const [readerFeedback, setReaderFeedback] = useState(
    'Run analysis to see reader feedback.',
  )

  const handleFileUpload = async (event) => {
    const file = event.target.files?.[0]
    const input = event.currentTarget

    if (!file) {
      return
    }

    if (!file.name.toLowerCase().endsWith('.txt')) {
      setUploadError('Please upload a .txt file.')
      input.value = ''
      return
    }

    try {
      const text = await file.text()
      setStoryText(text)
      setUploadError('')
      setReaderFeedback('Run analysis to see reader feedback.')
    } catch {
      setUploadError('Could not read the selected file. Please try another .txt file.')
    } finally {
      input.value = ''
    }
  }

  const handleReadStory = () => {
    setReaderFeedback('Story loaded for offline reading.')
  }

  const handleAnalyzeStory = () => {
    if (!storyText.trim()) {
      setReaderFeedback('Paste or upload a story before running analysis.')
      return
    }

    setReaderFeedback(
      'Analysis placeholder: reader pacing, clarity, and emotional resonance feedback will appear here.',
    )
  }

  const handleSaveDraft = () => {
    localStorage.setItem('storymirror-draft', storyText)
    setReaderFeedback('Draft saved locally in this browser.')
  }

  return (
    <main className="app-shell">
      <header className="app-header">
        <p className="eyebrow">StoryMirror</p>
        <h1>StoryMirror</h1>
        <p className="subtitle">
          Offline CPU-first AI reader companion for writers
        </p>
      </header>

      <section className="panel story-input" aria-labelledby="story-input-title">
        <div className="section-heading">
          <h2 id="story-input-title">Story Input</h2>
          <p>Paste a draft or upload a plain text file.</p>
        </div>

        <textarea
          value={storyText}
          onChange={(event) => {
            setStoryText(event.target.value)
            setUploadError('')
            setReaderFeedback('Run analysis to see reader feedback.')
          }}
          placeholder="Paste your story text here..."
          aria-label="Story text"
        />

        <div className="input-row">
          <label className="file-control">
            <span>.txt file upload</span>
            <input type="file" accept=".txt,text/plain" onChange={handleFileUpload} />
          </label>
          {uploadError ? (
            <p className="upload-error" role="alert">
              {uploadError}
            </p>
          ) : null}

          <div className="button-group" aria-label="Story actions">
            <button type="button" onClick={handleReadStory}>
              Read Story
            </button>
            <button type="button" onClick={handleAnalyzeStory}>
              Analyze Story
            </button>
            <button type="button" onClick={handleSaveDraft}>
              Save Draft
            </button>
          </div>
        </div>
      </section>

      <section className="content-grid">
        <article className="panel" aria-labelledby="story-preview-title">
          <div className="section-heading">
            <h2 id="story-preview-title">Story Preview</h2>
            <p>Line breaks and paragraphs are preserved.</p>
          </div>
          <div className="story-preview">
            {storyText || 'Your story preview will appear here.'}
          </div>
        </article>

        <aside className="panel" aria-labelledby="reader-feedback-title">
          <div className="section-heading">
            <h2 id="reader-feedback-title">Reader Feedback</h2>
          </div>
          <p className="feedback-box">{readerFeedback}</p>
        </aside>
      </section>

      <section className="panel" aria-labelledby="metrics-title">
        <div className="section-heading">
          <h2 id="metrics-title">Metrics</h2>
        </div>
        <div className="metrics-grid">
          {metrics.map((metric) => (
            <div className="metric-card" key={metric.label}>
              <span>{metric.label}</span>
              <strong>{metric.value}</strong>
            </div>
          ))}
        </div>
      </section>
    </main>
  )
}

export default App
