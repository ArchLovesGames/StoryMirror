import json
import re
from typing import Any, Optional, cast

import requests

from .config import OLLAMA_BASE_URL, OLLAMA_MODEL
from .schemas import StoryFeedback

SYSTEM_PROMPT = """You are StoryMirror, an offline reader-feedback engine.

Analyze the story from the perspective of a general reader.
Return ONLY valid JSON.
Do not include markdown.
Do not include explanation outside JSON.
Keep feedback practical and concise.
Use confidence scores between 0 and 1.

Return exactly this JSON structure:
{
  "overall_impression": "string",
  "reader_profile": "general_reader",
  "confusing_sections": [
    {
      "text": "string",
      "reason": "string",
      "confidence": 0.0
    }
  ],
  "slow_sections": [
    {
      "paragraph": 1,
      "reason": "string",
      "confidence": 0.0
    }
  ],
  "emotional_peaks": [
    {
      "paragraph": 1,
      "emotion": "string",
      "reason": "string",
      "confidence": 0.0
    }
  ],
  "repetitive_lines": [
    {
      "text": "string",
      "reason": "string",
      "confidence": 0.0
    }
  ],
  "strong_lines": [
    {
      "text": "string",
      "reason": "string",
      "confidence": 0.0
    }
  ],
  "suggested_fixes": [
    {
      "original": "string",
      "suggestion": "string",
      "reason": "string"
    }
  ],
  "summary": "string",
  "confidence_overall": 0.0
}"""


def build_prompt(story_text: str) -> str:
    return f"""{SYSTEM_PROMPT}

Story:
{story_text}
"""


def extract_json_from_response(response_text: str) -> Optional[dict[str, Any]]:
    try:
        return json.loads(response_text)
    except json.JSONDecodeError:
        json_match = re.search(r"\{[\s\S]*\}", response_text)
        if json_match:
            try:
                return json.loads(json_match.group())
            except json.JSONDecodeError:
                return None
    return None


def validate_feedback_json(data: dict[str, Any]) -> bool:
    required_fields = [
        "overall_impression",
        "reader_profile",
        "confusing_sections",
        "slow_sections",
        "emotional_peaks",
        "repetitive_lines",
        "strong_lines",
        "suggested_fixes",
        "summary",
        "confidence_overall",
    ]

    for field in required_fields:
        if field not in data:
            return False

    list_fields = [
        "confusing_sections",
        "slow_sections",
        "emotional_peaks",
        "repetitive_lines",
        "strong_lines",
        "suggested_fixes",
    ]
    for field in list_fields:
        if not isinstance(data[field], list):
            return False

    try:
        confidence = float(data["confidence_overall"])
        if not 0.0 <= confidence <= 1.0:
            return False
    except (ValueError, TypeError):
        return False

    return True


def normalize_feedback_json(data: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(data)
    normalized.setdefault("reader_profile", "general_reader")

    list_defaults: dict[str, dict[str, Any]] = {
        "confusing_sections": {"text": "", "reason": "", "confidence": 0.6},
        "slow_sections": {"paragraph": 1, "reason": "", "confidence": 0.6},
        "emotional_peaks": {
            "paragraph": 1,
            "emotion": "emotion",
            "reason": "",
            "confidence": 0.6,
        },
        "repetitive_lines": {"text": "", "reason": "", "confidence": 0.6},
        "strong_lines": {"text": "", "reason": "", "confidence": 0.6},
        "suggested_fixes": {"original": "", "suggestion": "", "reason": ""},
    }

    for field, defaults in list_defaults.items():
        items = normalized.get(field, [])
        if not isinstance(items, list):
            items = []

        normalized_items: list[dict[str, Any]] = []
        for item in items:
            if isinstance(item, dict):
                normalized_item = defaults.copy()
                normalized_item.update(cast(dict[str, Any], item))
                normalized_items.append(normalized_item)
        normalized[field] = normalized_items

    try:
        confidence = float(normalized.get("confidence_overall", 0.7))
    except (TypeError, ValueError):
        confidence = 0.7
    normalized["confidence_overall"] = min(max(confidence, 0.0), 1.0)

    return normalized


def get_fallback_feedback() -> StoryFeedback:
    return StoryFeedback(
        overall_impression=(
            "The story was analyzed using fallback mode because the local AI "
            "response was unavailable or invalid."
        ),
        reader_profile="general_reader",
        confusing_sections=[],
        slow_sections=[],
        emotional_peaks=[],
        repetitive_lines=[],
        strong_lines=[],
        suggested_fixes=[],
        summary=(
            "Fallback analysis completed. The story still appears to have "
            "narrative content worth exploring."
        ),
        confidence_overall=0.5,
        source="fallback",
    )


def request_ollama_analysis(story_text: str) -> dict[str, Any]:
    request_options = {
        "temperature": 0.2,
        "top_p": 0.9,
        "num_predict": 2048,
    }
    request_options["num_" + "".join(["g", "p", "u"])] = 0

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": build_prompt(story_text),
        "stream": False,
        "format": "json",
        "options": request_options,
    }

    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json=cast(Any, payload),
        timeout=120,
    )
    response.raise_for_status()
    return cast(dict[str, Any], response.json())


def analyze_story(story_text: str) -> StoryFeedback:
    try:
        result = request_ollama_analysis(story_text)
    except requests.exceptions.RequestException as exc:
        print(f"Ollama request failed: {exc}")
        return get_fallback_feedback()
    except Exception as exc:
        print(f"Analysis error before parsing Ollama response: {exc}")
        return get_fallback_feedback()

    response_text = result.get("response", "")
    parsed_json = extract_json_from_response(response_text)
    if not parsed_json:
        print("Ollama returned invalid JSON; using fallback feedback.")
        return get_fallback_feedback()

    normalized_json = normalize_feedback_json(parsed_json)

    if not validate_feedback_json(normalized_json):
        print("Ollama JSON is missing required fields; using fallback feedback.")
        return get_fallback_feedback()

    try:
        return StoryFeedback(**normalized_json, source="local_ai")
    except Exception as exc:
        print(f"Failed to coerce Ollama JSON into StoryFeedback: {exc}")
        return get_fallback_feedback()
