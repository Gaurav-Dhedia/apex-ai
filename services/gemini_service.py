from google import genai
from google.genai import types
from google.genai.errors import APIError
from config.settings import settings

class GeminiService:
    """Handles communication with the Google Gemini API."""

    def __init__(self) -> None:
        settings.validate()
        # Initialize the official Google GenAI client
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model = settings.DEFAULT_MODEL

    def generate_response(self, chat_history: list[dict[str, str]]) -> str:
        """
        Sends the conversation history to Gemini and returns the assistant's reply.
        
        Args:
            chat_history: List of dicts with 'role' ('user' or 'assistant') and 'content'.
        """
        try:
            # Convert our app's message format into Gemini's Content objects
            formatted_contents = []
            for msg in chat_history:
                # Gemini expects roles to be 'user' or 'model'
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