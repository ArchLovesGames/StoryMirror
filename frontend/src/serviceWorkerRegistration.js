export function registerServiceWorker() {
  if (!('serviceWorker' in navigator)) {
    return
  }

  window.addEventListener('load', () => {
    const serviceWorkerUrl = `${import.meta.env.BASE_URL}service-worker.js`

    navigator.serviceWorker.register(serviceWorkerUrl).catch((error) => {
      console.warn('StoryMirror service worker registration failed', error)
    })
  })
}
