# FYP Insight System

A Retrieval-Augmented Generation (RAG) chatbot for Final Year Project (FYP) guidance, built with Gradio and OpenAI.

## 🎯 Overview

The FYP Insight System is an AI-powered assistant that answers questions about Final Year Projects using a private knowledge base of internal university documents. The system uses RAG (Retrieval-Augmented Generation) to provide accurate, citation-backed responses strictly from the institutional archive.

## ✨ Features

- **RAG Architecture**: Vector search using FAISS with OpenAI embeddings
- **Private Knowledge Base**: 30 curated university documents covering:
  - FYP project summaries and case studies
  - Supervisor evaluations and feedback reports
  - Assessment rubrics and guidelines
  - Proposal templates and submission standards
  - Trend analysis and research gap reports
- **Citation-Backed Responses**: All answers include source citations
- **Modern UI**: Clean, dark-themed interface built with Gradio
- **Strict Grounding**: Refuses to answer questions outside the knowledge base

## 📁 Project Structure

```
.
├── fyp_insight_kb/          # Knowledge base
│   └── documents/           # 30 internal university documents (.txt)
├── fyp_insight_app/         # Main application
│   ├── rag/                 # RAG implementation
│   │   ├── chunking.py      # Document chunking
│   │   ├── index_store.py   # FAISS index persistence
│   │   ├── ingest.py        # Index building
│   │   ├── retriever.py     # Vector search
│   │   ├── rag_chat.py      # Chat logic
│   │   └── settings.py      # Configuration
│   ├── app.py               # Gradio UI
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment template
└── .gitignore
```

## 🚀 Setup

### Prerequisites

- Python 3.12+
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "New folder"
   ```

2. **Create virtual environment**
   ```bash
   cd fyp_insight_app
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   copy .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

5. **Build the index**
   ```bash
   .\.venv\Scripts\python.exe -m rag.ingest
   ```

6. **Run the application**
   ```bash
   .\.venv\Scripts\python.exe app.py
   ```

7. **Access the chatbot**
   - Open your browser to `http://127.0.0.1:7860`

## 🔧 Configuration

Edit `.env` to customize:

```env
OPENAI_API_KEY=sk-...           # Your OpenAI API key
OPENAI_CHAT_MODEL=gpt-4o-mini   # Chat model
OPENAI_EMBED_MODEL=text-embedding-3-small  # Embedding model
FYP_REBUILD_INDEX=0             # Set to 1 to force rebuild index
```

## 💡 Usage

### Example Questions

- "What are the common weaknesses in ML-based FYP projects?"
- "What evaluation criteria are used for FYP assessments?"
- "What should be included in an FYP proposal?"
- "What are the recommended novel research directions?"

### System Behavior

- **Grounded responses**: Only answers from retrieved context
- **Citations**: Format `(Document ID — Document Title)`
- **Out-of-scope handling**: Returns "not enough information" for questions outside the knowledge base
- **Academic tone**: Structured responses with headings and bullet points

## 🛠️ Technical Details

### RAG Pipeline

1. **Ingestion**: Documents → Chunks (1400 chars, 200 overlap) → OpenAI embeddings → FAISS index
2. **Retrieval**: Query → Embedding → Top-5 similarity search → Context assembly
3. **Generation**: Context + Query + History → OpenAI chat → Cited response

### Tech Stack

- **Backend**: Python 3.12
- **Vector DB**: FAISS (IndexFlatIP with L2 normalization)
- **LLM**: OpenAI GPT-4o-mini
- **Embeddings**: OpenAI text-embedding-3-small
- **UI**: Gradio 6.3.0
- **Environment**: python-dotenv

## 📝 Adding Documents

To add new documents to the knowledge base:

1. Create `.txt` files in `fyp_insight_kb/documents/`
2. Follow the header format:
   ```
   Document ID:
   <ID>
   Document Title:
   <Title>
   
   <Content...>
   ```
3. Rebuild the index: Set `FYP_REBUILD_INDEX=1` in `.env`
4. Run ingestion: `python -m rag.ingest`

## 🔐 Security Notes

- **Never commit `.env`** - it's in `.gitignore`
- **Rotate API keys** regularly
- **Keep `.env.example` blank** - no real secrets
- **Review documents** before pushing to ensure no sensitive data

## 📦 Dependencies

Core packages (see `requirements.txt`):
- `openai>=1.40.0` - OpenAI API client
- `faiss-cpu>=1.9.0` - Vector similarity search
- `gradio>=6.3.0` - Web UI framework
- `numpy>=2.0.0` - Numerical operations
- `python-dotenv>=1.0.0` - Environment management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

[Add your license here]

## 🙏 Acknowledgments

Built for Final Year Project support at [Your University].

## 📞 Support

For issues or questions, please open a GitHub issue.

---

**Note**: This is a private institutional tool. The knowledge base documents are internal university materials.
