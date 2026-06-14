from fastapi import FastAPI

from app.routers.chat import router as chat_router
from app.routers.ingest import router as ingest_router

app = FastAPI(
    title="RAG PDF Application"
)

app.include_router(chat_router)
app.include_router(ingest_router)