import os
import pandas as pd
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document


# Read CSV file
df = pd.read_csv("realistic_restaurant_reviews.csv")

# Embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text:latest")

vector_db_location = "./chroma_db"
add_documents = not os.path.exists(vector_db_location)

if add_documents:
    documents = []
    ids = []
    
    for i, row in df.iterrows():
        document = Document(
            page_content=row["Title"] + " " + row["Review"],
            metadata={"rating": row["Rating"], "date": row["Date"]},
            id=str(i)
        )
        ids.append(str(i))
        documents.append(document)

vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=vector_db_location,
    embedding_function=embeddings
)

if add_documents:
    vector_store.add_documents(documents=documents, ids=ids) # type: ignore
    
retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)