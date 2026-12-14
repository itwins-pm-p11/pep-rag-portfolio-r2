from __future__ import annotations

from fastapi import FastAPI, HTTPException

from app.answering import extractive_answer, llm_answer
from app.config import CORPUS_DIR
from app.env import load_dotenv
from app.index import Retriever
from app.schemas import AskRequest, AskResponse

load_dotenv()
app = FastAPI(title="PEP RAG")
retriever = Retriever.from_disk(CORPUS_DIR)


@app.get("/health")
def health():
    return {"ok": True, "sections": len(retriever.sections)}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    chunks = retriever.retrieve(req.question, top_k=req.top_k)
    if req.mode == "extractive":
        out = extractive_answer(chunks)
    elif req.mode == "llm":
        out = llm_answer(req.question, chunks)
    else:
        raise HTTPException(status_code=400, detail="mode must be 'llm' or 'extractive'")
    return AskResponse(
        question=req.question,
        mode=out["mode"],
        answer=out["answer"],
        retrieved=[chunk.__dict__ for chunk in chunks],
        citations=out["citations"],
    )
