# FYP Insight System

A Retrieval-Augmented Generation (RAG) chatbot for Final Year Project (FYP) guidance, built with Gradio and OpenAI.

## 🎯 Overview

The FYP Insight System is an AI-powered assistant that answers questions about Final Year Projects using a private knowledge base of PDF documents. The system uses RAG (Retrieval-Augmented Generation) to provide accurate, citation-backed responses strictly from the university document archive.

## ✨ Features

- **RAG Architecture**: Vector search using FAISS with OpenAI embeddings
- **Private Knowledge Base**: University PDF documents (10-30+ pages each) covering:
  - FYP project proposals and final reports
  - Supervisor evaluations and advisor feedback  
  - Templates (game-based, product-based, research-based)
  - Meeting records and consent forms
  - Academic papers and case studies
- **Citation-Backed Responses**: All answers include source citations
- **Modern UI**: Clean, dark-themed interface built with Gradio
- **Strict Grounding**: Refuses to answer questions outside the knowledge base
- **Optimized for Large PDFs**: Smart chunking with semantic boundaries

## 📁 Project Structure

```
.
├── fyp_insight_kb/          # Knowledge base
│   └── documents/           # PDF documents (proposals, reports, templates)
├── fyp_insight_app/         # Main application
│   ├── rag/                 # RAG implementation
│   │   ├── chunking.py      # Document chunking with semantic boundaries
│   │   ├── index_store.py   # FAISS index persistence
│   │   ├── ingest.py        # PDF processing and index building
│   │   ├── retriever.py     # Vector search with diversity
│   │   ├── rag_chat.py      # Chat logic with error handling
│   │   └── settings.py      # Configuration
│   ├── app.py               # Gradio UI
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment template
├── README.md
├── SETUP.md                 # Detailed setup instructions
└── testprompts.md          # Test cases for validation
```

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- OpenAI API key

### Installation

```powershell
# 1. Clone and navigate
cd fyp_insight_app

# 2. Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
Copy-Item .env.example .env
# Edit .env and add: OPENAI_API_KEY=your_key_here

# 5. Build the index (processes all PDFs)
python -m rag.ingest

# 6. Run the chatbot
python app.py

# 7. Open browser to http://127.0.0.1:7860
```

See [SETUP.md](SETUP.md) for detailed instructions and troubleshooting.

## 🔧 Configuration

Edit `.env` to customize:

```env
# Required
OPENAI_API_KEY=sk-...

# Optional (optimized defaults for 20-30 page PDFs)
OPENAI_CHAT_MODEL=gpt-4o-mini
OPENAI_EMBED_MODEL=text-embedding-3-small
FYP_CHUNK_SIZE_CHARS=2000
FYP_CHUNK_OVERLAP_CHARS=400
FYP_TOP_K=8
FYP_REBUILD_INDEX=0  # Set to 1 to force rebuild
```

## 💡 Usage Examples

**Good Questions (Will Answer):**
- "What FYP proposal templates are available?"
- "Describe the AgriSage project"
- "What should be included in advisor meeting records?"
- "Compare game-based and product-based FYP templates"

**Out-of-Scope (Will Refuse):**
- General knowledge questions
- Topics not in the PDF documents
- Current events or weather

See [testprompts.md](testprompts.md) for comprehensive test cases.

## 🔄 Updating the Knowledge Base

After adding/updating PDFs in `fyp_insight_kb/documents/`:

```powershell
cd fyp_insight_app
.\.venv\Scripts\Activate.ps1
$env:FYP_REBUILD_INDEX="1"
python -m rag.ingest
```

## 🏗️ Technical Details

### RAG Pipeline
1. **Ingestion**: PDFs → Text extraction → Chunking (2000 chars, 400 overlap)
2. **Indexing**: Chunks → OpenAI embeddings → FAISS vector index
3. **Retrieval**: Query → Embedding → Top-8 diverse chunks (score ≥ 0.3)
4. **Generation**: Context + Query → GPT-4o-mini → Cited response

### Key Optimizations
- **Smart Chunking**: Breaks at paragraph/sentence boundaries
- **Document Diversity**: Max 3 chunks per document
- **Page Markers**: Tracks content by page for better context
- **Error Handling**: Graceful failures with helpful messages
- **Batch Processing**: Efficient embedding in batches of 64

## 📊 Performance

- **Index Build**: ~30-60 seconds for 27 PDFs
- **Response Time**: 2-5 seconds per question
- **Index Size**: ~5-10 MB
- **Cost**: ~$0.05-0.10 per full rebuild

## 📝 License

This project is for educational purposes as part of the Final Year Project system.

## 🤝 Contributing

This is a university project. For issues or suggestions, contact the development team.
