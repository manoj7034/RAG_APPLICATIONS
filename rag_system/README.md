## Architecture ##

                ┌────────────────────┐
                │      FastAPI       │
                │ Async REST APIs    │
                └─────────┬──────────┘
                          │
             ┌────────────┴────────────┐
             │                         │
             ▼                         ▼
     Without RAG                With RAG
     Direct LLM                 Retrieval Pipeline
             │                         │
             ▼                         ▼
      Model Router              Vector Search
   (Ollama/Gemini)                 (FAISS)
             │                         │
             └────────────┬────────────┘
                          ▼
                   Final Response

## Project Structure ##

rag_system/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   │
│   ├── routers/
│   │   ├── chat.py
│   │   └── ingest.py
│   │
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── rag_service.py
│   │   ├── embedding_service.py
│   │   ├── vector_service.py
│   │   └── pdf_service.py
│   │
│   ├── models/
│   │   └── chat_models.py
│   │
│   └── utils/
│       └── logger.py
│
├── faiss_index/
├── uploads/
├── requirements.txt
└── .env

## Tech Stack ##

| Component  | Technology               |
| ---------- | ------------------------ |
| API        | FastAPI                  |
| Async      | asyncio + async/await    |
| LLM        | Ollama / Gemini          |
| Framework  | LangChain                |
| Vector DB  | FAISS                    |
| SQL DB     | PostgreSQL               |
| Embeddings | Ollama/Gemini embeddings |
| Config     | python-dotenv            |

