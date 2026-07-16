from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="AI Service API",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "status": "AI Service is running"
    }


@app.post("/ask")
def ask_ai(request: QuestionRequest):

    answer = f"You asked: {request.question}"

    return {
        "question": request.question,
        "answer": answer
    }