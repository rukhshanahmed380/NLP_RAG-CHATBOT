# FYP Insight System — RAG Chatbot (Gradio)

This is a Retrieval-Augmented Generation (RAG) chatbot that answers strictly from your private FYP archive documents.

## Folder layout
- `../fyp_insight_kb/documents/` — knowledge base (your 30 internal documents)
- `fyp_insight_app/index/` — generated FAISS index + chunk metadata (created by ingestion)
- `fyp_insight_app/app.py` — Gradio UI

## Setup (Windows PowerShell)
1) Create a virtual environment and install dependencies:
```powershell
cd "C:\Users\fahad\Desktop\New folder\fyp_insight_app"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2) Configure OpenAI key
- Copy `.env.example` to `.env` and fill `OPENAI_API_KEY`, OR set it in your environment.

Important:
- Run commands from the app folder (`fyp_insight_app`), not inside `rag/`.
- Use the venv interpreter (`.\.venv\Scripts\python.exe`) to avoid `ModuleNotFoundError`.

3) Build the vector index (one-time, or after document updates)
```powershell
.\.venv\Scripts\python.exe -m rag.ingest
```

4) Run the chatbot
```powershell
.\.venv\Scripts\python.exe app.py
```

## Notes
- Chat model is controlled by `OPENAI_CHAT_MODEL` (default: `gpt-4o-mini`).
- Embeddings model is controlled by `OPENAI_EMBED_MODEL` (default: `text-embedding-3-small`).
- The assistant is instructed to cite sources as `(Document ID — Document Title)`.
