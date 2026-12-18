import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Centralized configuration for APEX AI."""
    
    APP_NAME: str = "APEX AI"
    APP_SUBTITLE: str = "Advanced Personal Execution System"
    GEMINI_API_KEY: str | None = os.getenv("GEMINI_API_KEY")
    
    DEFAULT_MODEL: str = "gemini-3.5-flash-lite"
    
    # Neural TTS Voice (JARVIS-inspired British male voice)
    DEFAULT_VOICE: str = "en-GB-RyanNeural"
    
    SYSTEM_INSTRUCTION: str = (
        "You are APEX (Advanced Personal Execution System), an intelligent, "
        "capable, and articulate personal AI assistant inspired by JARVIS. "
        "Provide clear, accurate, and concise responses. Maintain a calm, "
        "professional, and slightly futuristic demeanor without being overly theatrical."
    )

    @classmethod
    def validate(cls) -> None:
        if not cls.GEMINI_API_KEY or cls.GEMINI_API_KEY == "your_google_gemini_api_key_here":
            raise ValueError(
                "GEMINI_API_KEY is missing or invalid. Please check your .env file."
            )

settings = Settings()