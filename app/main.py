from fastapi import FastAPI, File, HTTPException, Query, UploadFile

from app.rag import RAGSystem
from app.utils import chunk_text

app = FastAPI(title="Enterprise Knowledge Assistant")
rag = RAGSystem()


@app.get("/")
def root() -> dict:
    return {"message": "Enterprise Knowledge Assistant API is running."}


@app.post("/upload")
async def upload(file: UploadFile = File(...)) -> dict:
    if not file.filename.lower().endswith(".txt"):
        raise HTTPException(status_code=400, detail="Only .txt files are supported.")

    content = await file.read()
    text = content.decode("utf-8", errors="ignore")
    chunks = chunk_text(text, chunk_size=300, overlap=50)

    if not chunks:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    count = rag.build_index(chunks)
    return {
        "message": "Index built successfully.",
        "filename": file.filename,
        "chunks_indexed": count,
    }


@app.get("/query")
def query(q: str = Query(..., description="Question to ask against indexed data")) -> dict:
    q = q.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    try:
        contexts = rag.search(q, k=3)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if contexts:
        answer = " ".join(contexts)
    else:
        answer = "No relevant context found."

    return {"query": q, "answer": answer, "context_used": contexts}
