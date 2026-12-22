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

    def generate_response(
        self, chat_history: list[dict[str, str]], memory_context: str = ""
    ) -> str:
        """Sends conversation history and approved memories to Gemini."""
        try:
            formatted_contents = []
            for msg in chat_history:
                gemini_role = "model" if msg["role"] == "assistant" else "user"
                formatted_contents.append(
                    types.Content(
                        role=gemini_role,
                        parts=[types.Part.from_text(text=msg["content"])],
                    )
                )

            system_text = settings.SYSTEM_INSTRUCTION + memory_context
            config = types.GenerateContentConfig(
                system_instruction=system_text,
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

    def transcribe_audio(
        self, audio_bytes: bytes, mime_type: str = "audio/wav"
    ) -> str | None:
        """Transcribes spoken user audio into text using Gemini's multimodal engine."""
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=[
                    types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
                    "Transcribe this spoken user command accurately. Return ONLY the transcription text, nothing else.",
                ],
            )
            return response.text.strip() if response.text else None
        except Exception:
            return None

    def detect_action(self, user_prompt: str) -> dict[str, str] | None:
        """
        Determines if the user's message requests an allowed desktop action.
        Returns {'action': ..., 'target': ...} or None for normal chat.
        """
        import json

        prompt = f"""
        You are a strict action router for a Windows desktop assistant.
        Analyze the user's message and decide if it asks to perform one of these EXACT actions:
        - "open_app" (targets: notepad, calculator, paint, explorer, vscode, cmd, task manager)
        - "open_website" (terget: full domain or URL like youtube.com, github.com)
        - "create_folder" (target: folder name only)
        - "list_files" (target: "")
        
        If it matches an action, respond ONLY with valid JSON:
        {{"action": "<action_name>", "target": "<target_value>"}}
        
        If it is a normal question or conversation, respond ONLY with:
        {{"action": "none", "target": ""}}
        
        User message: "{user_prompt}"
        """
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )
            raw = (response.text or "").strip()
            # Strip markdown code fences if Gemini wraps JSON in ```json ... ```
            if raw.startswith("```"):
                raw = raw.strip("`").removeprefix("json").strip()
            data = json.loads(raw)
            if data.get("action") and data["action"] != "none":
                return {
                    "action": str(data["action"]),
                    "target": str(data.get("target", "")),
                }
            return None
        except Exception:
            return None

    def generate_web_grounded_response(
        self, user_prompt: str, web_context: str, sources: list[dict[str, str]]
    ) -> str:
        """Generates an answer grounded in live web search results or page text."""
        prompt = f"""
        You are APEX AI answering a user's question using LIVE web data retrieved just now.
        Use ONLY the provided context to give an accurate, concise, up-to-date answer.
        Do not invent facts not present in the context.
        
        WEB CONTEXT:
        {web_context}
        
        USER QUESTION
        {user_prompt}
        """
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )
            answer = (
                response.text.strip() if response.text else "No response generated."
            )

            if sources:
                links = "\n".join(
                    f"- [{s['title']}]({s['href']})" for s in sources if s.get("href")
                )
                return f"{answer}\n\n**Sources:**\n{links}"
            return answer
        except APIError as e:
            return f"⚠️ **Gemini API Error ({e.code}):**{e.message}"
        except Exception as e:
            return f"⚠️ **System Error:** {str(e)}"

    def analyze_multimodal(
        self,
        user_prompt: str,
        file_bytes: bytes | None = None,
        mime_type: str | None = None,
        document_text: str | None = None,
        mode: str = "General",
        memory_context: str = "",
    ) -> str:
        """Analyzes an uploaded image or document alongside the user's prompt."""
        try:
            parts = []

            if document_text:
                parts.append(
                    types.Part.from_text(
                        text=f"ATTACHED DOCUMENT CONTENT:\n{document_text}\n\nUSER REQUEST: {user_prompt}"
                    )
                )
            else:
                parts.append(types.Part.from_text(text=user_prompt))

            if file_bytes and mime_type:
                parts.append(
                    types.Part.from_bytes(data=file_bytes, mime_type=mime_type)
                )

            mode_instructions = {
                "General": "",
                "Coding Assistant": "\n\nMODE: You are an expert software engineer. Provide clean, well-commented, production-ready code with concise explanations.",
                "Research & Analysis": "\n\nMODE: Provide structured, analytical, bulleted insights grounded strictly in the provided document or image.",
            }

            system_text = (
                settings.SYSTEM_INSTRUCTION
                + mode_instructions.get(mode, "")
                + memory_context
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=[types.Content(role="user", parts=parts)],
                config=types.GenerateContentConfig(system_instruction=system_text),
            )
            return response.text.strip() if response.text else "No analysis generated."
        except APIError as e:
            return f"⚠️ **Gemini API Error ({e.code}):** {e.message}"
        except Exception as e:
            return f"⚠️ **System Error:** {str(e)}"
