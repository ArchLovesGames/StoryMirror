from fastapi.testclient import TestClient

from backend.main import app
from backend.schemas import StoryFeedback

client = TestClient(app)


def test_analyze_endpoint_matches_storyfeedback_schema(monkeypatch):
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
            confidence_overall=0.88,
            source="ollama",
        ),
    )

    response = client.post(
        "/analyze",
        json={
            "story_text": "The rain sounded like old memories returning.",
        },
    )

    assert response.status_code == 200

    payload = response.json()
    validated = StoryFeedback.model_validate(payload)
    assert validated.reader_profile == "general_reader"
    assert validated.source == "ollama"
    assert validated.confidence_overall == 0.88
