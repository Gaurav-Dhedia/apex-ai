import asyncio
import edge_tts
from config.settings import settings

class VoiceService:
    """Handles Neural Text-to-Speech synthesis using edge-tts."""

    def __init__(self, voice: str = settings.DEFAULT_VOICE) -> None:
        self.voice = voice

    async def _synthesize_async(self, text: str) -> bytes:
        """Streams synthesized MP3 audio chunks into a bytes buffer."""
        communicate = edge_tts.Communicate(text, self.voice)
        audio_bytes = bytearray()
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_bytes.extend(chunk["data"])
        return bytes(audio_bytes)

    def text_to_speech(self, text: str) -> bytes | None:
        """
        Converts text into MP3 audio bytes suitable for Streamlit playback.
        Returns None if synthesis fails.
        """
        if not text or not text.strip():
            return None

        # Strip common markdown symbols so APEX doesn't read asterisks aloud
        clean_text = text.replace("**", "").replace("*", "").replace("`", "").replace("#", "")

        try:
            return asyncio.run(self._synthesize_async(clean_text))
        except Exception:
            return None