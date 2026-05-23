from langchain_community.vectorstores import FAISS
from app.services.embedding_service import embeddings

VECTOR_PATH = "faiss_index"

async def create_vector_store(chunks):

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    vector_store.save_local(VECTOR_PATH)

async def load_vector_store():

    return FAISS.load_local(
        VECTOR_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )