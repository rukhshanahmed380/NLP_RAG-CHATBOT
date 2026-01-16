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

5. **Configure environment**
   ```powershell
   # Copy the example file
   Copy-Item .env.example .env
   
   # Edit and add your OpenAI API key
   notepad .env
   ```
   
   Add to `.env`:
   ```env
   OPENAI_API_KEY=your_actual_api_key_here
   ```

6. **Build the knowledge base index**
   From the `fyp_insight_app` directory:
   ```powershell
   python -m rag.ingest
   ```
   This will process all PDF documents (~30-60 seconds for 27 PDFs).

7. **Run the chatbot**
   ```powershell
   python app.py
   ```

8. **Open in browser**
   - Navigate to `http://127.0.0.1:7860`

---

## 🔄 Rebuild Index (After Updates)

If you update PDF documents or the code requires a rebuild:

```powershell
# Navigate to app directory
cd fyp_insight_app

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Force rebuild the index
$env:FYP_REBUILD_INDEX="1"
python -m rag.ingest
```

**Expected Output:**
```
Processing: A Collaborative Intelligence Framework...
  Document: A Collaborative Intelligence Framework...
  Text length: 45231 characters
  Extracted 24 chunks from this PDF
...
Total chunks: 287
Embedded 64/287
...
Saved index to: C:\Users\...\fyp_insight_app\index
```

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | (required) | Your OpenAI API key |
| `OPENAI_CHAT_MODEL` | `gpt-4o-mini` | Chat completion model |
| `OPENAI_EMBED_MODEL` | `text-embedding-3-small` | Embedding model |
| `FYP_CHUNK_SIZE_CHARS` | `2000` | Chunk size (optimized for 20-30 page PDFs) |
| `FYP_CHUNK_OVERLAP_CHARS` | `400` | Overlap between chunks |
| `FYP_TOP_K` | `8` | Number of chunks to retrieve |
| `FYP_REBUILD_INDEX` | `0` | Set to `1` to force index rebuild |

---

## Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'openai'`
- **Fix**: Make sure you activated the virtual environment in step 3

**Issue**: `Missing index files`
- **Fix**: Run ingestion: `python -m rag.ingest`

**Issue**: `OPENAI_API_KEY is not set`
- **Fix**: Create `.env` file in `fyp_insight_app` and add your API key

**Issue**: Index already exists and you want to rebuild
- **Fix**: Set `$env:FYP_REBUILD_INDEX="1"` before running ingest

**Issue**: `Failed to read <file>.pdf`
- **Fix**: Check if PDF is corrupted. The script will skip it and continue with others.

**Issue**: Chatbot gives generic answers
- **Fix**: Rebuild the index after code updates using the rebuild command above

---

## 📊 Testing the Chatbot

After setup, test with these questions:

### ✅ Should Answer (In Knowledge Base)
- "What FYP proposal templates are available?"
- "Describe the AgriSage project"
- "What should be included in advisor meeting records?"

### ❌ Should Refuse (Out of Scope)
- "What's the weather today?"
- "How do I cook pasta?"
- General programming questions

See [testprompts.md](testprompts.md) for comprehensive test cases.

---

## 📝 Notes

- **Processing time:** 30-60 seconds for 27 PDFs
- **Cost:** ~$0.05-0.10 per full index rebuild
- **Index size:** ~5-10 MB
- **Optimized for:** 10-30 page PDF documents


