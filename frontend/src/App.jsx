import { useState } from 'react'
import './App.css'
import { mockFeedback } from './mockFeedback'

const metrics = [
  { label: 'Offline Mode', value: 'Ready' },
  { label: 'CPU-only inference', value: 'Ready' },
  { label: 'Last inference time', value: 'Not run yet' },
  { label: 'Memory usage', value: 'Not run yet' },
]

function getConfidenceScale(value) {
  if (value >= 0.85) {
    return {
      label: 'Very high confidence',
      accuracy: 'The AI thinks this feedback is highly likely to be accurate.',
    }
  }

  if (value >= 0.7) {
    return {
      label: 'High confidence',
      accuracy: 'The AI thinks this feedback is likely to be accurate.',
    }
  }

  if (value >= 0.5) {
    return {
      label: 'Moderate confidence',
      accuracy: 'The AI thinks this feedback is plausible but should be reviewed.',
    }
  }

  return {
    label: 'Low confidence',
    accuracy: 'The AI is unsure and this feedback needs careful review.',
  }
}

function ConfidenceScale({ value }) {
  const confidence = getConfidenceScale(value)

  return (
    <small className="confidence-scale">
      <strong>{confidence.label}</strong>
      <span>{confidence.accuracy}</span>
    </small>
  )
}

function FeedbackList({ title, items, renderItem }) {
  if (!items.length) {
    return null
  }

  return (
    <section className="feedback-section">
      <h3>{title}</h3>
      <ul>
        {items.map((item, index) => (
          <li key={`${title}-${index}`}>{renderItem(item)}</li>
        ))}
      </ul>
    </section>
  )
}

function ReaderFeedback({ feedback }) {
  if (typeof feedback === 'string') {
    return <p className="feedback-box">{feedback}</p>
  }

  return (
    <div className="feedback-results">
      <section className="feedback-section">
        <h3>Overall Impression</h3>
        <p>{feedback.overall_impression}</p>
      </section>

      <dl className="feedback-meta">
        <div>
          <dt>Reader Profile</dt>
          <dd>{feedback.reader_profile}</dd>
        </div>
        <div>
          <dt>Overall Confidence</dt>
          <dd>
            <ConfidenceScale value={feedback.confidence_overall} />
          </dd>
        </div>
      </dl>

      <FeedbackList
        title="Confusing Sections"
        items={feedback.confusing_sections}
        renderItem={(item) => (
          <>
            <strong>{item.text}</strong>
            <span>{item.reason}</span>
            <ConfidenceScale value={item.confidence} />
          </>
        )}
      />

      <FeedbackList
        title="Slow Sections"
        items={feedback.slow_sections}
        renderItem={(item) => (
          <>
            <strong>Paragraph {item.paragraph}</strong>
            <span>{item.reason}</span>
            <ConfidenceScale value={item.confidence} />
          </>
        )}
      />

      <FeedbackList
        title="Emotional Peaks"
        items={feedback.emotional_peaks}
        renderItem={(item) => (
          <>
            <strong>
              Paragraph {item.paragraph}: {item.emotion}
            </strong>
            <span>{item.reason}</span>
            <ConfidenceScale value={item.confidence} />
          </>
        )}
      />

      <FeedbackList
        title="Repetitive Lines"
        items={feedback.repetitive_lines}
        renderItem={(item) => (
          <>
            <strong>{item.text}</strong>
            <span>{item.reason}</span>
            <ConfidenceScale value={item.confidence} />
          </>
        )}
      />

      <FeedbackList
        title="Strong Lines"
        items={feedback.strong_lines}
        renderItem={(item) => (
          <>
            <strong>{item.text}</strong>
            <span>{item.reason}</span>
            <ConfidenceScale value={item.confidence} />
          </>
        )}
      />

      <FeedbackList
        title="Suggested Fixes"
        items={feedback.suggested_fixes}
        renderItem={(item) => (
          <>
            <strong>{item.original}</strong>
            <span>{item.suggestion}</span>
            <small>{item.reason}</small>
          </>
        )}
      />

      <section className="feedback-section">
        <h3>Summary</h3>
        <p>{feedback.summary}</p>
      </section>
    </div>
  )
}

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
      setReaderFeedback('Please paste or upload a story first.')
      return
    }

    setReaderFeedback('Analyzing story locally...')
    window.setTimeout(() => {
      setReaderFeedback(mockFeedback)
    }, 500)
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
          <ReaderFeedback feedback={readerFeedback} />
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
