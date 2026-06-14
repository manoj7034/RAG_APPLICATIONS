
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.llm_service import LLMFactory
from app.services.vector_service import load_vector_store

router = APIRouter()


class ChatRequest(BaseModel):
    question: str
    use_rag: bool = False


@router.post("/chat")
async def chat(request: ChatRequest):
    llm = LLMFactory.get_llm()

    # WITHOUT RAG
    if not request.use_rag:
        response = await llm.ainvoke(request.question)
        return {
            "mode": "WITHOUT_RAG",
            "response": response.content
        }
    
    # WITH RAG
    try:
        vector_store = await load_vector_store()

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to load vector store: {str(e)}"
        )

    docs = await vector_store.asimilarity_search(
        request.question,
        k=3
    )

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
    Answer using the below context only.

    Context:
    {context}

    Question:
    {request.question}
    """

    response = await llm.ainvoke(prompt)

    return {
        "mode": "WITH_RAG",
        "response": response.content,
        "retrieved_chunks": len(docs)
    }