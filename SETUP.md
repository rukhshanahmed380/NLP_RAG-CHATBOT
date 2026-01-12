# Quick Start Guide

## For New Users (First Time Setup)

1. **Clone the repository**
   ```powershell
   git clone git@github.com:fahad-yaseen-dev/NLP_RAG-CHATBOT.git
   cd NLP_RAG-CHATBOT
   ```

2. **Create virtual environment**
   ```powershell
   cd fyp_insight_app
   python -m venv .venv
   ```

3. **Activate virtual environment**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. **Install dependencies**
   Make sure you're in the `fyp_insight_app` directory, then:
   ```powershell
   pip install -r requirements.txt
   ```

5. **Build the knowledge base index**
   From the `fyp_insight_app` directory, run the ingest script located at `fyp_insight_app/rag/ingest.py`:
   ```powershell
   python rag\ingest.py
   ```
   This will take a few minutes to process 30 documents.

6. **Run the chatbot**
   Go back to the `fyp_insight_app` directory:
   ```powershell
   cd ..
   ```
   Then run:
   ```powershell
   python app.py
   ```

7. **Open in browser**
   - Navigate to `http://127.0.0.1:7860`

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | (required) | Your OpenAI API key |
| `OPENAI_CHAT_MODEL` | `gpt-4o-mini` | Chat completion model |
| `OPENAI_EMBED_MODEL` | `text-embedding-3-small` | Embedding model |
| `FYP_REBUILD_INDEX` | `0` | Set to `1` to force index rebuild |

## Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'openai'`
- **Fix**: Make sure you activated the virtual environment in step 3

**Issue**: `Missing index files`
- **Fix**: Run ingestion: `python rag\ingest.py`

**Issue**: Index already exists
- **Fix**: Set `FYP_REBUILD_INDEX=1` in environment variables


