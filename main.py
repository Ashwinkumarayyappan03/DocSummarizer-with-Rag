from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil, os

from parser import parse_document
from chunker import chunk_text
from vectorstore import build_index, search_index
from summarizer import summarize_chunks
from qa_engine import answer_question

app = FastAPI()

# Allow React frontend to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global state (in-memory for session)
state = {
    "chunks": [],
    "index": None,
}

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Step 1: Receive file from React
    Step 2: Parse it to extract text
    Step 3: Chunk the text
    Step 4: Build FAISS vector index
    """
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save file locally
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Parse document to raw text
    raw_text = parse_document(file_path)

    # Split into chunks
    chunks = chunk_text(raw_text)
    state["chunks"] = chunks

    # Build FAISS vector index from chunks
    index = build_index(chunks)
    state["index"] = index

    return {"message": "Document processed successfully", "chunks": len(chunks)}


@app.get("/summarize")
def summarize():
    """
    Take the top chunks and generate a summary using BART/T5 model
    """
    if not state["chunks"]:
        return {"summary": "No document uploaded yet."}

    # Use first 10 chunks for summary (covers start of doc well)
    top_chunks = state["chunks"][:10]
    summary = summarize_chunks(top_chunks)
    return {"summary": summary}


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(req: QuestionRequest):
    """
    Step 1: Convert question to embedding
    Step 2: Search FAISS for top matching chunks
    Step 3: Feed chunks + question into T5/BART decoder
    Step 4: Return answer
    """
    if not state["chunks"] or state["index"] is None:
        return {"answer": "Please upload a document first."}

    # Search for relevant chunks
    relevant_chunks = search_index(state["index"], state["chunks"], req.question, top_k=10)
    # Generate answer from those chunks
    answer = answer_question(req.question, relevant_chunks)
    return {"answer": answer}
