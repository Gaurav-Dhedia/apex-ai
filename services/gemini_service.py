from google import genai
from google.genai import types
from google.genai.errors import APIError
from config.settings import settings

class GeminiService:
    """Handles communication with the Google Gemini API."""

    def __init__(self) -> None:
        settings.validate()
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model = settings.DEFAULT_MODEL

    def generate_response(self, chat_history: list[dict[str, str]]) -> str:
        """Sends conversation history to Gemini and returns the assistant's reply."""
        try:
            formatted_contents = []
            for msg in chat_history:
                gemini_role = "model" if msg["role"] == "assistant" else "user"
                formatted_contents.append(
                    types.Content(
                        role=gemini_role,
                        parts=[types.Part.from_text(text=msg["content"])]
                    )
                )

            config = types.GenerateContentConfig(
                system_instruction=settings.SYSTEM_INSTRUCTION,
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=formatted_contents,
                config=config,
            )

            if response.text:
                return response.text
            return "System notice: Received an empty response from the neural core."

        except APIError as e:
            return f"⚠️ **Gemini API Error ({e.code}):** {e.message}"
        except Exception as e:
            return f"⚠️ **System Error:** An unexpected issue occurred: {str(e)}"

    def transcribe_audio(self, audio_bytes: bytes, mime_type: str = "audio/wav") -> str | None:
        """Transcribes spoken user audio into text using Gemini's multimodal engine."""
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=[
                    types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
                    "Transcribe this spoken user command accurately. Return ONLY the transcription text, nothing else."
                ],
            )
            return response.text.strip() if response.text else None
        except Exception:
            return None