from app.config import settings

from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

class LLMFactory:

    @staticmethod
    def get_llm():

        if settings.LLM_PROVIDER == "ollama":

            if not settings.OLLAMA_MODEL:
                raise ValueError("OLLAMA_MODEL missing")
            
            return ChatOllama(
                model=settings.OLLAMA_MODEL,
                base_url=settings.OLLAMA_BASE_URL
            )
        
        elif settings.LLM_PROVIDER == "gemini":

            if not settings.GEMINI_MODEL:
                raise ValueError("GEMINI_MODEL missing")

            if not settings.GEMINI_API_KEY:
                raise ValueError("GEMINI_API_KEY missing")
            
            return ChatGoogleGenerativeAI(
                model=settings.GEMINI_MODEL,
                google_api_key=settings.GEMINI_API_KEY
            )
        
        raise ValueError("Unsupported LLM Provider")
            

# llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# async def generate_response():
#     # Asynchronously invoke the model
#     response = await llm.ainvoke("Explain quantum computing in one sentence.")