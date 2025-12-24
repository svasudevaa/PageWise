from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.document_loaders import WebBaseLoader
from langchain_ollama import ChatOllama
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (including your extension)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

class Query(BaseModel):
    url: str
    question: str

@app.post("/ask")
async def ask_page(query: Query):
    loader = WebBaseLoader(query.url)
    docs = loader.load()
    print(len(docs))
    page_text = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
    You are a factual assistant. 
    Your job is to answer ONLY using the information in the provided document. 
    Do not add your own assumptions, opinions, or outside knowledge. 
    If the answer is not in the document, say "The document does not contain that information."

    Document Source: {query.url}

    Document Content:
    {page_text}

    Question:
    {query.question}

    Answer (strictly based on the document):
    """


    llm = ChatOllama(model="llama3.2")
    answer = llm.invoke(prompt)
    # To Run use this command - python -m uvicorn main:app --reload --port 8000
    print(answer.content)
    return {"answer": answer.content}