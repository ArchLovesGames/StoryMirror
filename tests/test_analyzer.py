import requests

from backend.analyzer import analyze_story, extract_json_from_response


class DummyResponse:
    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"status {self.status_code}")

    def json(self):
        return self._payload


def test_extract_json_from_response_handles_wrapped_json():
    payload = 'analysis start {"overall_impression":"ok","confidence_overall":0.8} end'
    result = extract_json_from_response(payload)
    assert result["overall_impression"] == "ok"
    assert result["confidence_overall"] == 0.8


def test_analyze_story_uses_valid_ollama_json(monkeypatch):
    response_payload = {
        "response": """
        {
          "overall_impression": "The story feels focused and steady.",
          "reader_profile": "general_reader",
          "confusing_sections": [],
          "slow_sections": [],
          "emotional_peaks": [],
          "repetitive_lines": [],
          "strong_lines": [],
          "suggested_fixes": [],
          "summary": "The story is clear and concise.",
          "confidence_overall": 0.91
        }
        """
    }

    monkeypatch.setattr(
        "backend.analyzer.requests.post",
        lambda *args, **kwargs: DummyResponse(response_payload),
    )

    feedback = analyze_story("A short story")
    assert feedback.source == "local_ai"
    assert feedback.overall_impression == "The story feels focused and steady."
    assert feedback.confidence_overall == 0.91


def test_analyze_story_falls_back_on_request_error(monkeypatch):
    def raise_connection_error(*args, **kwargs):
        raise requests.exceptions.ConnectionError("ollama is down")

    monkeypatch.setattr("backend.analyzer.requests.post", raise_connection_error)

    feedback = analyze_story("A short story")
    assert feedback.source == "fallback"
    assert "fallback" in feedback.overall_impression.lower()
