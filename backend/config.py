import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env from the project root (one level above backend/)
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///patients.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    AI_API_KEY = os.getenv("AI_API_KEY")