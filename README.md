cd # 🤖 DocBot — Offline Document Summarizer & QA Bot

> Transformer-based document AI. No API keys. No internet. 100% private.

---

## 📁 Project Structure

```
DocBot/
├── backend/
│   ├── main.py          → FastAPI server (all endpoints)
│   ├── parser.py        → Reads PDF, DOCX, TXT files
│   ├── chunker.py       → Splits text into overlapping chunks
│   ├── vectorstore.py   → FAISS embeddings index
│   ├── summarizer.py    → BART summarization model
│   ├── qa_engine.py     → RoBERTa QA model
│   └── requirements.txt → All Python libraries
│
└── frontend/
    ├── src/
    │   └── App.jsx      → Full React UI
    └── package.json     → React dependencies
```

---

## 🚀 HOW TO RUN

### Step 1 — Set up and run the Backend

```bash
# Go into backend folder
cd backend

# Install all Python libraries
pip install -r requirements.txt

# Run the FastAPI server
uvicorn main:app --reload --port 8000
```

Backend will be running at: http://localhost:8000

> NOTE: First time running will download the AI models (~1.5 GB total).
> After that everything works 100% offline.

---

### Step 2 — Set up and run the Frontend

Open a NEW terminal window.

```bash
# Go into frontend folder
cd frontend

# Install React dependencies
npm install

# Start the React app
npm start
```

Frontend will open at: http://localhost:3000

---

## ✅ HOW TO USE

1. Open http://localhost:3000 in your browser
2. Upload a PDF, DOCX, or TXT document
3. Click "Upload & Process" — wait for indexing to complete
4. Click "Generate Summary" to get a summary of the document
5. Type any question in the Q&A box and press Enter or click Ask

---

## 🧠 MODELS USED

| Model | Purpose | Size |
|-------|---------|------|
| sentence-transformers/all-MiniLM-L6-v2 | Text embeddings | ~90 MB |
| facebook/bart-large-cnn | Summarization | ~1.6 GB |
| deepset/roberta-base-squad2 | Question Answering | ~500 MB |

All models are downloaded once from HuggingFace and cached locally.
After that, NO internet connection is needed at all.

---

## 🔒 PRIVACY

- Your documents never leave your machine
- No API keys required
- No data sent to any server
- All processing happens on your own CPU/GPU
