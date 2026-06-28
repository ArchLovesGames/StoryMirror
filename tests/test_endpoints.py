from fastapi.testclient import TestClient
from backend.main import app
from backend.database import init_db
from backend.schemas import StoryFeedback
from types import SimpleNamespace

init_db()
client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["app"] == "StoryMirror"
    assert data["offline_ready"] is True
    assert data["cpu_first"] is True


def test_analyze_endpoint(monkeypatch):
    monkeypatch.setattr(
        "backend.main.analyze_story",
        lambda story_text: StoryFeedback(
            overall_impression="Test impression",
            reader_profile="general_reader",
            confusing_sections=[],
            slow_sections=[],
            emotional_peaks=[],
            repetitive_lines=[],
            strong_lines=[],
            suggested_fixes=[],
            summary="Test summary",
            confidence_overall=0.9,
            source="ollama",
        ),
    )

    test_story = "The rain sounded like old memories returning. She waited and waited for something that would never come."
    response = client.post("/analyze", json={"story_text": test_story})
    assert response.status_code == 200
    data = response.json()
    assert "overall_impression" in data
    assert "reader_profile" in data
    assert "confusing_sections" in data
    assert "slow_sections" in data
    assert "emotional_peaks" in data
    assert "repetitive_lines" in data
    assert "strong_lines" in data
    assert "suggested_fixes" in data
    assert "summary" in data
    assert "confidence_overall" in data
    assert isinstance(data["confusing_sections"], list)
    assert isinstance(data["slow_sections"], list)
    assert isinstance(data["emotional_peaks"], list)
    assert isinstance(data["repetitive_lines"], list)
    assert isinstance(data["strong_lines"], list)
    assert isinstance(data["suggested_fixes"], list)
    assert isinstance(data["confidence_overall"], (int, float))
    assert 0.0 <= data["confidence_overall"] <= 1.0
    assert data["source"] == "ollama"


def test_analyze_empty_story():
    response = client.post("/analyze", json={"story_text": ""})
    assert response.status_code == 400


def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "last_inference_time_seconds" in data
    assert "last_tts_time_seconds" in data
    assert "cpu_usage_percent" in data
    assert "memory_usage_mb" in data
    assert "offline_mode" in data
    assert "cpu_only" in data
    assert "model" in data
    assert "runtime" in data
    assert data["offline_mode"] is True
    assert data["cpu_only"] is True
    assert data["model"] == "qwen2.5:1.5b"


def test_tts_endpoint(monkeypatch):
    monkeypatch.setattr(
        "backend.main.generate_tts",
        lambda story_text, language="en": SimpleNamespace(
            audio_file="/tmp/storymirror-test.aiff",
            duration_seconds=1.5,
            tts_engine="mock",
            status="completed",
        ),
    )

    test_story = "Hello from StoryMirror. This is a test of the text to speech system."
    response = client.post("/tts", json={"story_text": test_story})
    assert response.status_code == 200
    data = response.json()
    assert "audio_file" in data
    assert "duration_seconds" in data
    assert "tts_engine" in data
    assert "status" in data
