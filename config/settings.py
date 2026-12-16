import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

class Settings:
    """Centralized configuration for APEX AI."""
    
    APP_NAME: str = "APEX AI"
    APP_SUBTITLE: str = "Advanced Personal Execution System"
    GEMINI_API_KEY: str | None = os.getenv("GEMINI_API_KEY")
    
    # Using Gemini 3.5 Flash-Lite as the fast, free-tier default model
    DEFAULT_MODEL: str = "gemini-3.5-flash-lite"
    
    SYSTEM_INSTRUCTION: str = (
        "You are APEX (Advanced Personal Execution System), an intelligent, "
        "capable, and articulate personal AI assistant inspired by JARVIS. "
        "Provide clear, accurate, and concise responses. Maintain a calm, "
        "professional, and slightly futuristic demeanor without being overly theatrical."
    )

    @classmethod
    def validate(cls) -> None:
        """Validates that critical environment variables are present."""
        if not cls.GEMINI_API_KEY or cls.GEMINI_API_KEY == "your_google_gemini_api_key_here":
            raise ValueError(
                "GEMINI_API_KEY is missing or invalid. Please check your .env file."
            )

settings = Settings()