from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="qwen2.5-coder:3b")

template = """
You are an expert in answering questions about a Pizza restaurant.

Here are ssome relevant {reviews}

Here is the question to answer: {question}
"""

promt = ChatPromptTemplate.from_template(template)
chain = promt | model

while True:
    print(f"\n------------------------------------------")
    question: str = input("Ask you question (q to quit): ")
    print(f"------------------------------------------")
    if question == "q":
        break
    
    reviews = retriever.invoke(question)
    result = chain.invoke({"reviews": reviews, "question": question})
    print(result)
    print(f"------------------------------------------")