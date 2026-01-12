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
   .\.venv\Scripts\Activate.ps1
   ```

4. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Add your OpenAI API key**
   - Open `fyp_insight_app/.env`
   - Replace the empty line with: `OPENAI_API_KEY=sk-your-key-here`
   - Save the file

6. **Build the knowledge base index**
   ```powershell
   .\.venv\Scripts\python.exe -m rag.ingest
   ```
   This will take a few minutes to process 30 documents.

7. **Run the chatbot**
   ```powershell
   .\.venv\Scripts\python.exe app.py
   ```

8. **Open in browser**
   - Navigate to `http://127.0.0.1:7860`

## For Developers (Contributing)

### Before Pushing to GitHub

1. **Ensure `.env` is clean**
   - Check that `OPENAI_API_KEY=` is empty
   - The `.gitignore` will prevent pushing it anyway

2. **Remove generated files** (already done)
   - `__pycache__` directories
   - `index/` folder (will be regenerated)

3. **Check no sensitive data**
   ```powershell
   # Search for any API keys in code
   git grep -i "sk-"
   git grep -i "AIza"
   ```

### Git Workflow

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Check what will be committed
git status

# Commit
git commit -m "Initial commit: FYP Insight RAG System"

# Add remote
git remote add origin git@github.com:fahad-yaseen-dev/NLP_RAG-CHATBOT.git

# Push
git push -u origin main
```

### After Cloning

New contributors should:
1. Create their own `.env` file from `.env.example`
2. Add their OpenAI API key
3. Run ingestion to build index
4. Test the app locally

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | (required) | Your OpenAI API key |
| `OPENAI_CHAT_MODEL` | `gpt-4o-mini` | Chat completion model |
| `OPENAI_EMBED_MODEL` | `text-embedding-3-small` | Embedding model |
| `FYP_REBUILD_INDEX` | `0` | Set to `1` to force index rebuild |

## Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'openai'`
- **Fix**: Use the venv Python: `.\.venv\Scripts\python.exe app.py`

**Issue**: `OPENAI_API_KEY is not set`
- **Fix**: Add your key to `.env` file

**Issue**: `Missing index files`
- **Fix**: Run ingestion: `python -m rag.ingest`

**Issue**: Index already exists
- **Fix**: Set `FYP_REBUILD_INDEX=1` in `.env`

## What's Included

✅ Clean Python code with no sensitive data
✅ `.gitignore` configured for Python/Gradio projects
✅ `.env.example` as template
✅ Comprehensive README
✅ All dependencies in `requirements.txt`
✅ 30 knowledge base documents
✅ Full RAG implementation

## What's Not Included (Must Add Locally)

❌ `.env` with your API key (you create this)
❌ `.venv/` virtual environment (gitignored)
❌ `index/` folder with FAISS data (regenerated)
❌ `__pycache__/` Python bytecode (gitignored)

---

**Ready to push to GitHub!** 🚀
