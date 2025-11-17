from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="Fagersta Kommun – Chatbot API (POC)",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # مؤقتًا نسمح للجميع
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    question: str
    user_id: Optional[str] = None

class Source(BaseModel):
    url: str
    title: Optional[str] = None

class AskResponse(BaseModel):
    answer: str
    sources: List[Source]
    timestamp: datetime


# ------------------------
# Logging function
# ------------------------
def log_question(data: dict):
    with open("logs.jsonl", "a", encoding="utf-8") as f:
        f.write(f"{data}\n")


@app.get("/health")
def health():
    return {"status": "ok", "timestamp": datetime.utcnow()}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    dummy_sources = [
        Source(
            url="https://fagersta.se/",
            title="Exempelsida – Fagersta kommun",
        )
    ]

    dummy_answer = (
        "هلق الـ API شغّال واستلمنا سؤالك:\n\n"
        f"“{req.question}”\n\n"
        "بالنسخة الجاية رح يجي جواب حقيقي باستخدام RAG."
    )

    # ------------------------
    # Log the question
    # ------------------------
    log_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "question": req.question,
        "user_id": req.user_id,
        "sources": [s.url for s in dummy_sources],
    }
    log_question(log_data)

    return AskResponse(
        answer=dummy_answer,
        sources=dummy_sources,
        timestamp=datetime.utcnow(),
    )
