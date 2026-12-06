import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

TEMPERATURE = 0.3
MAX_HISTORY = 20

if not API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")