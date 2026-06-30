from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import json
from typing import Any

from .config import FRONTEND_ORIGINS, AUDIO_DIR
from .schemas import (
    StoryInput,
    TTSInput,
    StoryFeedback,
    HealthResponse,
    TTSResponse,
    MetricsResponse,
)
from .database import (
    init_db,
    save_draft,
    save_feedback,
    save_narration,
    save_metrics,
)
from .analyzer import analyze_story
from .tts import generate_tts
from .metrics import MetricsCollector, get_current_metrics

app = FastAPI(
    title="StoryMirror",
    description="Offline, CPU-optimized reader-feedback engine",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

metrics_collector = MetricsCollector()

latest_metrics: dict[str, Any] = {
    "last_inference_time_seconds": 0,
    "last_tts_time_seconds": 0,
    "cpu_usage_percent": 0,
    "memory_usage_mb": 0,
    "offline_mode": True,
    "cpu_only": True,
    "model": "qwen2.5:1.5b",
    "runtime": "Ollama CPU mode",
}


@app.on_event("startup")
async def startup_event():
    init_db()


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="ok", app="StoryMirror", offline_ready=True, cpu_first=True
    )


@app.post("/analyze", response_model=StoryFeedback)
async def analyze_endpoint(input_data: StoryInput):
    if not input_data.story_text.strip():
        raise HTTPException(status_code=400, detail="Story text cannot be empty")

    metrics_collector.start_tracking()
    feedback = analyze_story(input_data.story_text)
    metrics_result = metrics_collector.stop_tracking()

    current_metrics = get_current_metrics()

    draft_id = save_draft(input_data.story_text)
    save_feedback(draft_id, json.dumps(feedback.model_dump()))
    save_metrics(
        draft_id=draft_id,
        operation="analyze",
        duration_seconds=metrics_result.duration_seconds,
        cpu_usage_percent=current_metrics["cpu_usage_percent"],
        memory_usage_mb=current_metrics["memory_usage_mb"],
    )

    latest_metrics["last_inference_time_seconds"] = metrics_result.duration_seconds
    latest_metrics["cpu_usage_percent"] = current_metrics["cpu_usage_percent"]
    latest_metrics["memory_usage_mb"] = current_metrics["memory_usage_mb"]

    return feedback


@app.post("/tts", response_model=TTSResponse)
async def tts_endpoint(input_data: TTSInput):
    if not input_data.story_text.strip():
        raise HTTPException(status_code=400, detail="Story text cannot be empty")

    metrics_collector.start_tracking()
    tts_result = generate_tts(input_data.story_text, language=input_data.language)
    metrics_result = metrics_collector.stop_tracking()

    current_metrics = get_current_metrics()

    draft_id = save_draft(input_data.story_text)
    if tts_result.audio_file:
        save_narration(
            draft_id=draft_id,
            audio_file=tts_result.audio_file,
            tts_engine=tts_result.tts_engine,
            duration_seconds=tts_result.duration_seconds,
        )
    save_metrics(
        draft_id=draft_id,
        operation="tts",
        duration_seconds=metrics_result.duration_seconds,
        cpu_usage_percent=current_metrics["cpu_usage_percent"],
        memory_usage_mb=current_metrics["memory_usage_mb"],
    )

    latest_metrics["last_tts_time_seconds"] = tts_result.duration_seconds
    latest_metrics["cpu_usage_percent"] = current_metrics["cpu_usage_percent"]
    latest_metrics["memory_usage_mb"] = current_metrics["memory_usage_mb"]

    return tts_result


@app.get("/metrics", response_model=MetricsResponse)
async def metrics_endpoint():
    return MetricsResponse(
        last_inference_time_seconds=float(
            latest_metrics["last_inference_time_seconds"]
        ),
        last_tts_time_seconds=float(latest_metrics["last_tts_time_seconds"]),
        cpu_usage_percent=float(latest_metrics["cpu_usage_percent"]),
        memory_usage_mb=float(latest_metrics["memory_usage_mb"]),
        offline_mode=bool(latest_metrics["offline_mode"]),
        cpu_only=bool(latest_metrics["cpu_only"]),
        model=str(latest_metrics["model"]),
        runtime=str(latest_metrics["runtime"]),
    )


@app.get("/audio/{filename}")
async def get_audio(filename: str):
    file_path = AUDIO_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Audio file not found")
    return FileResponse(path=file_path, media_type="audio/aiff", filename=filename)
