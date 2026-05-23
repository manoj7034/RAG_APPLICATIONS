from fastapi import APIRouter, UploadFile
import aiofiles

from app.services.pdf_service import load_pdf
from app.services.rag_service import split_documents
from app.services.vector_service import create_vector_store


router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile):
    try:
        file_path = f"uploads/{file.filename}"

        async with aiofiles.open(file_path, "wb") as f:
            content = await file.read()
            await f.write(content)

        docs = await load_pdf(file_path)

        chunks = split_documents(docs)

        await create_vector_store(chunks)

        return {"message": "PDF processed successfully"}
    
    except Exception as ae:
        return ae
