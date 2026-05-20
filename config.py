# auto-mailer/config.py
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
ENV_PATH = PROJECT_ROOT / ".env"
load_dotenv(dotenv_path=ENV_PATH)

class Config:
    # Adding string fallbacks guarantees the type is always 'str'
    AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    
    GMAIL_USER = os.getenv("GMAIL_USER", "")
    GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD", "")
    
    # Files Configuration
    RESUME_PATH = PROJECT_ROOT / os.getenv("RESUME_FILENAME", "resume.pdf")
    TRACKER_PATH = PROJECT_ROOT / os.getenv("TRACKER_FILENAME", "applications_tracker.md")
    PROFILE_PATH = PROJECT_ROOT / os.getenv("PROFILE_FILENAME", "profile.txt")
    PREP_DIR = PROJECT_ROOT / "prep"
    LEADS_DIR = PROJECT_ROOT / "leads"

    @classmethod
    def validate(cls):
        # This check still works perfectly because an empty string "" is falsy!
        missing = [var for var in ["GMAIL_USER", "GMAIL_PASSWORD"] if not getattr(cls, var)]
        
        if cls.AI_PROVIDER == "gemini" and not cls.GEMINI_API_KEY:
            missing.append("GEMINI_API_KEY")
        elif cls.AI_PROVIDER == "groq" and not cls.GROQ_API_KEY:
            missing.append("GROQ_API_KEY")
            
        if missing:
            raise ValueError(f"❌ Missing required variables in .env: {', '.join(missing)}")

Config.validate()