from langchain_community.embeddings import OllamaEmbeddings
from app.config import settings


try:
    if settings.EMBEDDING_MODEL == "nomic-embed-text":
            embeddings = OllamaEmbeddings(
                model="nomic-embed-text",
            )
except:
    raise ValueError("Unsopported embedding model selected")