import subprocess
import time
import asyncio
import concurrent.futures
from pathlib import Path
from .config import AUDIO_DIR
from .schemas import TTSResponse

NEURAL_VOICES = {
    "en": "en-US-JennyNeural",
    "english": "en-US-JennyNeural",
    "hi": "hi-IN-SwaraNeural",
    "hindi": "hi-IN-SwaraNeural",
    "te": "te-IN-ShrutiNeural",
    "telugu": "te-IN-ShrutiNeural",
}

FALLBACK_VOICES = {
    "en": "Samantha",
    "english": "Samantha",
    "hi": "Lekha",
    "hindi": "Lekha",
    "te": "Geeta",
    "telugu": "Geeta",
}


def _generate_edge_tts_thread(text: str, voice: str, output_path: str):
    import edge_tts

    async def _generate():
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_path)

    with concurrent.futures.ThreadPoolExecutor() as pool:
        def _run():
            new_loop = asyncio.new_event_loop()
            try:
                new_loop.run_until_complete(_generate())
            finally:
                new_loop.close()

        future = pool.submit(_run)
        future.result(timeout=60)


def generate_tts(story_text: str, language: str = "en") -> TTSResponse:
    start_time = time.time()

    timestamp = int(time.time())
    lang_suffix = language.lower()[:2]
    audio_filename = f"narration_{lang_suffix}_{timestamp}.mp3"
    audio_path = AUDIO_DIR / audio_filename
    audio_path_str = str(audio_path)

    neural_voice = NEURAL_VOICES.get(language.lower(), NEURAL_VOICES["en"])

    try:
        _generate_edge_tts_thread(story_text, neural_voice, audio_path_str)

        duration = time.time() - start_time

        if audio_path.exists() and audio_path.stat().st_size > 0:
            return TTSResponse(
                audio_file=audio_path_str,
                duration_seconds=round(duration, 2),
                tts_engine=f"edge-tts_{neural_voice}",
                status="generated",
            )
        else:
            raise Exception("Audio file not created")

    except Exception as e:
        print(f"  edge-tts failed: {e}, falling back to macOS say...")

        fallback_voice = FALLBACK_VOICES.get(language.lower(), "Samantha")
        aiff_filename = f"narration_{lang_suffix}_{timestamp}.aiff"
        aiff_path = AUDIO_DIR / aiff_filename

        try:
            subprocess.run(
                ["say", "-v", fallback_voice, "-o", str(aiff_path), story_text],
                check=True,
                capture_output=True,
                text=True,
            )

            duration = time.time() - start_time

            return TTSResponse(
                audio_file=str(aiff_path),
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
