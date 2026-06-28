import time
import subprocess
from .config import AUDIO_DIR
from .schemas import TTSResponse

FALLBACK_VOICES = {
    "en": "Samantha",
    "english": "Samantha",
    "hi": "Lekha",
    "hindi": "Lekha",
    "te": "Geeta",
    "telugu": "Geeta",
}


def generate_tts(story_text: str, language: str = "en") -> TTSResponse:
    start_time = time.time()

    timestamp = int(time.time())
    lang_suffix = language.lower()[:2]
    audio_filename = f"narration_{lang_suffix}_{timestamp}.aiff"
    audio_path = AUDIO_DIR / audio_filename

    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.save_to_file(story_text, str(audio_path))
        engine.runAndWait()

        duration = time.time() - start_time

        if audio_path.exists() and audio_path.stat().st_size > 0:
            return TTSResponse(
                audio_file=str(audio_path),
                duration_seconds=round(duration, 2),
                tts_engine="pyttsx3",
                status="generated",
            )
        raise RuntimeError("Audio file not created")

    except Exception as e:
        print(f"pyttsx3 failed: {e}, falling back to local system TTS...")

        fallback_voice = FALLBACK_VOICES.get(language.lower(), "Samantha")

        try:
            subprocess.run(
                ["say", "-v", fallback_voice, "-o", str(audio_path), story_text],
                check=True,
                capture_output=True,
                text=True,
            )

            duration = time.time() - start_time

            return TTSResponse(
                audio_file=str(audio_path),
                duration_seconds=round(duration, 2),
                tts_engine=f"macos_say_{fallback_voice}",
                status="generated",
            )

        except Exception as fallback_error:
            return TTSResponse(
                audio_file=None,
                duration_seconds=0,
                tts_engine="unavailable",
                status=f"error: {str(fallback_error)}",
            )


def get_audio_duration(audio_path: str) -> float:
    try:
        result = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                audio_path,
            ],
            capture_output=True,
            text=True,
        )
        return float(result.stdout.strip())
    except Exception:
        return 0.0
