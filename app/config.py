from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    LLM_PROVIDER = os.getenv("LLM_PROVIDER")

    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL")

    VECTOR_DB = os.getenv("VECTOR_DB")

    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

settings = Settings()