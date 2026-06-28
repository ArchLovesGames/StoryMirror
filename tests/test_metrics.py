from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_metrics_endpoint_returns_required_fields():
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
    assert isinstance(data["cpu_usage_percent"], (int, float))
    assert isinstance(data["memory_usage_mb"], (int, float))
    assert data["offline_mode"] is True
    assert data["cpu_only"] is True
