from fastapi import FastAPI
from pydantic import BaseModel
from backend.rag_pipeline import load_rag_chain

app = FastAPI()
rag_chain = load_rag_chain()

class Question(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "College Chatbot API running"}


@app.post("/chat")
def chat(q: Question):
    answer = rag_chain.invoke(q.question)
    return {"answer": answer}
