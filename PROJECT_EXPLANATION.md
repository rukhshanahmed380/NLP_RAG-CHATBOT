# FYP Insight System - Complete Project Explanation


---

## 📖 Table of Contents
1. [What Does This Project Do?](#what-does-this-project-do)
2. [The Big Picture - How It Works](#the-big-picture)
3. [Project Structure Explained](#project-structure-explained)
4. [Step-by-Step: What Happens When You Ask a Question](#step-by-step-flow)
5. [Detailed File Explanations](#detailed-file-explanations)
6. [Technical Concepts Simplified](#technical-concepts-simplified)

---

## What Does This Project Do?

Imagine you have a **smart librarian** who has read all 27 internal university PDF documents about Final Year Projects (FYPs). When you ask this librarian a question like *"What are common mistakes in machine learning projects?"*, the librarian:

1. **Searches** through all 27 documents to find relevant information
2. **Reads** the most relevant parts
3. **Answers** your question using ONLY information from those documents
4. **Cites** which documents the answer came from

This project is that smart librarian! It's a chatbot that helps students and supervisors with FYP-related questions by searching through a private collection of university PDF documents.

**Key Feature**: It NEVER makes up answers. If the information isn't in the documents, it says "I don't have enough information."

---

## The Big Picture - How It Works

### The Three Main Parts:

```
┌─────────────────────────────────────────────────────────────┐
│                    YOUR QUESTION                             │
│          "What should I include in my proposal?"             │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              STEP 1: SEARCH ENGINE                           │
│  Looks through 27 PDF documents to find relevant information │
│  Like Google search, but only for our university documents  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              STEP 2: SMART AI READER                         │
│  Reads the found information and composes an answer          │
│  Uses OpenAI's GPT to understand and explain                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                  YOUR ANSWER                                 │
│  "Your proposal should include: problem statement,           │
│   objectives, methodology... (FYP_Proposal_Template 2024)"  │
└─────────────────────────────────────────────────────────────┘
```

### Why This Approach?

**Traditional Chatbot Problem**: ChatGPT or other AI chatbots use general internet knowledge. They might give wrong information about YOUR university's specific rules.

**Our Solution**: We give the AI ONLY your university's documents. It can only answer from those documents, ensuring accurate, institution-specific guidance.

---

## Project Structure Explained

### The Two Main Folders:

```
CHATBOT_NLP/                         (Your Project Home)
│
├── fyp_insight_kb/                 (📚 The Library)
│   └── documents/                  (27 university PDF documents)
│       ├── A Collaborative Intelligence Framework...pdf
│       ├── AgriSage Android based Application...pdf
│       ├── FYP_Proposal_Template 2024.pdf
│       ├── FYP_Game based_Template.pdf
│       └── ...                     (More PDF documents)
│
└── fyp_insight_app/                (🤖 The Smart Librarian)
    ├── rag/                        (The Brain - Search & Answer Logic)
    ├── index/                      (Pre-built search index)
    ├── app.py                      (The Face - Website Interface)
    ├── .env                        (Secret Password for AI)
    └── requirements.txt            (List of Tools Needed)
```

### What Each Folder Contains:

#### 📚 `fyp_insight_kb/` (Knowledge Base = The Library)
- **Purpose**: Stores all the university PDF documents
- **Contents**: 27 PDF files including:
  - **FYP Project Reports** (10-30+ pages each):
    - AgriSage: Android-based farming application
    - Smart Campus Fire Detection System
    - AI-Based Money Laundering Detection
    - Gesture Controlled Wheelchair
    - IoT Soil Analysis and Crop Recommendation
    - E-Healthcare System
    - Thunder Nights (Game Development)
    - And more...
  - **Templates & Guidelines**:
    - FYP Proposal Template 2024
    - Game-Based FYP Template
    - Product-Based FYP Template
    - Research-Based FYP Template
    - Proposal Presentation Template
  - **Administrative Forms**:
    - Advisor-Student Meeting Records
    - Advisor Consent Form
    - FYP-1 Orientation
- **Analogy**: Think of this as a filing cabinet with 27 comprehensive PDF folders

#### 🤖 `fyp_insight_app/` (Application = The Smart Librarian)
- **Purpose**: The actual chatbot program
- **What it does**:
  - Reads and extracts text from PDF documents
  - Searches them when you ask questions
  - Uses AI to compose answers
  - Shows you a nice website to chat

---

## Step-by-Step: What Happens When You Ask a Question

Let's say you type: **"What are common weaknesses in ML projects?"**

### Phase 1: First-Time Setup (Done Once)
Before the chatbot can answer questions, it needs to prepare:

**Step 1: Reading PDF Documents** (`ingest.py`)
```
The program opens all 27 PDF files using pypdf library
↓
Extracts text from each page with page markers [Page 1], [Page 2]...
↓
Breaks each document into smaller "chunks" (2000 characters each)
↓
Creates 860 small pieces of text that can be searched
```

**Step 2: Creating the Search Index** (`ingest.py` + OpenAI)
```
Each chunk gets converted into a "fingerprint" (called an embedding)
↓
Think of it like: "Machine Learning Project Summary" becomes 
a series of numbers [0.234, -0.567, 0.891, ...]
↓
These fingerprints are stored in a search engine (FAISS)
↓
Now we can quickly find relevant chunks!
```

### Phase 2: Answering Your Question (Every Time)

**Step 1: Understanding Your Question** (`retriever.py`)
```
Your question: "What are common weaknesses in ML projects?"
↓
Gets converted to a fingerprint too: [0.123, -0.456, 0.789, ...]
↓
This fingerprint is compared to all 860 chunk fingerprints
```

**Step 2: Finding Relevant Information** (`retriever.py`)
```
The search engine finds the top 8 most similar chunks
(with score ≥ 0.3 and max 3 chunks per document for diversity)

For example:
- Chunk from "Prediction Analysis for E-commerce...pdf"
- Chunk from "AgriSage...pdf": methodology section
- Chunk from "AI-Based Money Laundering Detection.pdf"
etc.
```

**Step 3: Composing the Answer** (`rag_chat.py`)
```
All 8 relevant chunks are given to OpenAI's GPT
↓
Along with the instruction: "Answer ONLY using this information"
↓
GPT reads the chunks and writes a structured answer
↓
Adds citations: "(AgriSage Android based Application...)"
```

**Step 4: Showing the Answer** (`app.py`)
```
The answer appears in your browser
↓
You see a nicely formatted response with bullet points
↓
Citations show which documents were used
```

---

## Detailed File Explanations

### Root Level Files (CHATBOT_NLP/)

#### `.gitignore`
- **What**: A list of files NOT to upload to GitHub
- **Why**: Prevents uploading sensitive data (API keys), large files (AI models), temporary files (cache)
- **Analogy**: Like a "Do Not Pack" list when moving houses

#### `README.md`
- **What**: Project documentation for developers
- **Contains**: Setup instructions, technical details, how to contribute
- **Analogy**: User manual for the project

#### `SETUP.md`
- **What**: Quick start guide
- **Contains**: Step-by-step instructions to get the chatbot running
- **Analogy**: Quick setup card that comes with electronics

#### `testprompts.md`
- **What**: Test questions to verify the chatbot works correctly
- **Contains**: Sample questions organized by category with expected answers

---

### Knowledge Base Files (fyp_insight_kb/documents/)

#### 27 PDF Documents
The documents fall into these categories:

**FYP Project Reports (Full Reports, 10-30+ pages):**
| Document | Description |
|----------|-------------|
| A Collaborative Intelligence Framework... | Fire detection system using Bayesian networks, UMT Sialkot |
| AgriSage Android based Application... | Farming app with AI disease detection and e-commerce |
| AI-Based Money Laundering Detection | ML-based financial fraud detection |
| Audience Based AI Enabled Smart Advertisement | Demographics-based ad targeting |
| Cloud-based Recommendation System... | Personality-based recommendations |
| Cogitative behavioral therapy and Psychological VR | VR therapy application |
| Design and Development of Net-Metering... | Energy meter project |
| E-HEALTHCARE SYSTEM | Electronic healthcare management |
| Gesture Controlled Wheelchair (GCW) | Accessibility wheelchair |
| IoT based Soil Analysis and Crops Recommendation | Smart farming with IoT |
| Lawyer Assistant Diary App | Legal profession management |
| NextGen Time Table Management System | Scheduling system |
| Prediction Analysis for E-commerce... | ML for e-commerce |
| Real time FaceNMask detector | Face mask detection system |
| Robotics and AI Solution of Dust Management | Cleaning robotics |
| Second hand car price prediction... | ML for car pricing |
| Smart Car parking system | Automated parking |
| Thunder Nights (Game) | Game development project |
| ALUMNI SOCIAL CORNER | Alumni networking platform |

**Templates & Guidelines:**
| Document | Description |
|----------|-------------|
| FYP_Proposal_Template 2024 | Official proposal format |
| FYP_Game based_Template | Template for game-based FYPs |
| FYP_Product-Based_Template | Template for product-based FYPs |
| FYP_Research-Based_Template | Template for research-based FYPs |
| Proposal Presentation Template | Presentation guidelines |
| FYP-1 Orientation | Orientation materials |

**Administrative Forms:**
| Document | Description |
|----------|-------------|
| Advisor-student FYP Meetings Record | Meeting log template |
| Advisor_Consent Form_FYP 2025 | Advisor approval form |

---

### Application Files (fyp_insight_app/)

#### `app.py` - The Website Interface
- **What it does**: Creates the chat website you see in your browser
- **Key parts**:
  ```python
  respond(message, history)
  # Takes your message, gets an answer, shows it back to you
  ```
- **Contains**:
  - The dark-themed design (CSS styling)
  - Chat input box
  - Send and Clear buttons
  - Message history display
- **Technology**: Uses Gradio library to create web interface
- **Analogy**: The reception desk where you ask questions

#### `.env` - Secret Configuration
- **What**: Stores your OpenAI API key (password to use AI)
- **Format**:
  ```
  OPENAI_API_KEY=sk-your-secret-key
  OPENAI_CHAT_MODEL=gpt-4o-mini
  OPENAI_EMBED_MODEL=text-embedding-3-small
  FYP_CHUNK_SIZE_CHARS=2000
  FYP_CHUNK_OVERLAP_CHARS=400
  FYP_TOP_K=8
  ```
- **Why separate file**: So you don't accidentally share your password
- **Analogy**: Your private keychain

#### `requirements.txt` - Software Dependencies
- **What**: List of tools (Python packages) the project needs
- **Contents**:
  - `openai>=1.40.0` - To talk to OpenAI's AI
  - `gradio>=4.44.0` - To create the website
  - `faiss-cpu>=1.8.0` - Fast search engine
  - `numpy>=1.26.0` - Math calculations
  - `python-dotenv>=1.0.1` - Read `.env` file
  - `pypdf>=4.0.0` - Extract text from PDF files
- **Analogy**: Shopping list of ingredients for a recipe

#### `index/` - Pre-built Search Index
- **What**: Contains the prepared search data
- **Files**:
  - `index.faiss` - Binary file with vector search data
  - `chunks.jsonl` - 860 text chunks with metadata (human-readable)
- **Why needed**: So you don't have to rebuild the index every time

---

### The Brain - `rag/` Folder

This folder contains the "intelligence" of the chatbot. RAG stands for "Retrieval-Augmented Generation" - fancy way of saying "search then answer."

#### `__init__.py`
- **What**: Tells Python this folder is a package
- **Content**: Just a comment, almost empty
- **Why needed**: Python requirement for importing code
- **Analogy**: A label on a folder saying "This is a module"

#### `settings.py` - Configuration Manager
- **What it does**: Loads settings and finds where files are
- **Key function**:
  ```python
  load_settings()
  # Reads your .env file
  # Finds where documents are stored
  # Sets up AI model choices
  # Returns all settings in one place
  ```
- **Configuration values**:
  - `chunk_size_chars`: 2000 (characters per chunk)
  - `chunk_overlap_chars`: 400 (overlap between chunks)
  - `top_k`: 8 (number of chunks to retrieve)
- **Analogy**: The project's settings menu

#### `chunking.py` - Document Processor
- **What it does**: Breaks large documents into searchable pieces
- **Why needed**: AI can only read limited text at once, but PDFs are long
- **Key function**:
  ```python
  chunk_document(document_file, raw_text, document_id, document_title)
  # Input: One big document's text
  # Output: Many small chunks (2000 characters each)
  # Each chunk overlaps with next (400 characters)
  # to maintain context
  ```
- **Smart Features**:
  - Breaks at paragraph/sentence boundaries (not mid-word)
  - Preserves page markers like `[Page 1]`
  - Skips chunks smaller than 50 characters
- **Example**:
  ```
  Original PDF text (45000 characters):
  "[Page 1] Abstract... [Page 2] Introduction... [Page 30] Conclusion..."
  
  Becomes:
  Chunk 1: Characters 0-2000 (ending at sentence boundary)
  Chunk 2: Characters 1600-3600 (400 char overlap)
  Chunk 3: Characters 3200-5200
  etc.
  ```
- **Result**: 27 PDFs → 860 chunks
- **Analogy**: Cutting a long book into chapters, with each chapter's last page also appearing as the first page of the next chapter

#### `index_store.py` - Storage Manager
- **What it does**: Saves and loads the search index
- **Key functions**:
  ```python
  save_index(index_dir, index, chunks)
  # Saves the search engine to disk
  # Stores chunks in a JSONL file
  
  load_index(index_dir)
  # Loads the search engine from disk
  # Loads chunks from file
  ```
- **Files it creates**:
  - `index.faiss` - Binary file with search data (can't read directly)
  - `chunks.jsonl` - Text file with all 860 chunks (human-readable JSON Lines)
- **Analogy**: Saves your prepared search engine so you don't have to recreate it every time (like saving a video game)

#### `ingest.py` - Index Builder (The Preparation Phase)
- **What it does**: One-time setup to prepare PDF documents for searching
- **When to run**: First time, or when documents change
- **What happens step-by-step**:
  
  1. **Load Settings**
     ```python
     settings = load_settings()
     # Gets API key, finds documents folder
     ```
  
  2. **Read All PDFs**
     ```python
     for file in documents/*.pdf:
         reader = PdfReader(file)
         text = extract_text_from_all_pages()
         # Adds page markers [Page 1], [Page 2], etc.
     # Reads all 27 PDF documents
     ```
  
  3. **Chunk Documents**
     ```python
     chunks = chunk_document(file, raw_text, doc_id, doc_title)
     # Breaks into small pieces
     # Result: 860 chunks total
     ```
  
  4. **Convert to Fingerprints (Embeddings)**
     ```python
     for each batch of 64 chunks:
         embeddings = openai.embeddings.create()
     # Sends chunks to OpenAI
     # Gets back number arrays (embeddings)
     # Each chunk becomes ~1536 numbers
     ```
  
  5. **Build Search Index**
     ```python
     index = faiss.IndexFlatIP()
     index.add(embeddings)
     # Creates searchable index
     # Like creating an index in a book
     ```
  
  6. **Save Everything**
     ```python
     save_index(index, chunks)
     # Saves to disk for later use
     ```

- **Why this takes time**: Calling OpenAI API for 860 chunks (in batches of 64)
- **Processing time**: ~30-60 seconds for 27 PDFs
- **Cost**: ~$0.05-0.10 for embeddings
- **Analogy**: Like indexing a library's books before opening - time-consuming once, but makes future searches instant

#### `retriever.py` - Search Engine
- **What it does**: Finds relevant chunks for your question
- **Key functions**:
  
  1. **Convert Question to Fingerprint**
     ```python
     embed_query(client, model, query)
     # Input: "What are common ML mistakes?"
     # Output: [0.123, -0.456, 0.789, ...]
     ```
  
  2. **Search for Similar Chunks**
     ```python
     retrieve(index, chunks, query_vec, top_k=8)
     # Compares your query fingerprint to all 860 chunk fingerprints
     # Finds top 8 most similar (score ≥ 0.3)
     # Limits to max 3 chunks per document (diversity)
     # Returns the actual text of those chunks
     ```

- **How similarity works**:
  ```
  Your question: [0.2, 0.5, -0.3, ...]
  Chunk 1:       [0.3, 0.4, -0.2, ...]  ← Very similar! (score: 0.85)
  Chunk 2:       [0.1, 0.6, -0.1, ...]  ← Similar (score: 0.72)
  Chunk 3:       [-0.5, 0.1, 0.8, ...] ← Not similar (score: 0.21) ← Filtered out
  
  Returns: Top 8 chunks above 0.3 threshold, max 3 per document
  ```

- **Technology**: FAISS (Facebook AI Similarity Search) - ultra-fast
- **Analogy**: Like typing in Google and getting search results, but for your 27 PDF documents

#### `rag_chat.py` - Answer Generator (The Brain)
- **What it does**: Takes search results and creates the final answer
- **Most important file** for understanding the "intelligence"
- **Key parts**:

  1. **System Prompt** (The Instructions to AI)
     ```python
     SYSTEM_PROMPT = """
     You are the FYP Insight System...
     Use ONLY the provided documents...
     Always cite sources...
     If info isn't available, say so...
     """
     # This tells the AI its role and rules
     ```
  
  2. **Format Context** (Prepare Search Results)
     ```python
     _format_context(chunks)
     # Takes the 8 chunks found by search
     # Formats them nicely:
     # [Source 1] AgriSage-Android-based-Application — AgriSage...
     # Text of chunk 1
     # 
     # [Source 2] FYP_Proposal_Template-2024 — FYP Proposal Template
     # Text of chunk 2
     # etc.
     ```
  
  3. **Answer Question** (Main Logic)
     ```python
     answer_question(question, chat_history):
         # 1. Search for relevant chunks
         retrieved = retrieve(query, top_k=8)
         
         # 2. Format the context
         context = format_context(retrieved)
         
         # 3. Build conversation (keeps last 6 turns)
         messages = [
             system_prompt,
             previous_chat_history,
             current_question + context
         ]
         
         # 4. Ask OpenAI to answer
         response = openai.chat.completions.create(
             model="gpt-4o-mini",
             messages=messages,
             temperature=0.2
         )
         
         # 5. Return answer
         return response.content
     ```

- **What OpenAI receives**:
  ```
  System: You are FYP Insight System. Use only retrieved context...
  
  User: What are common ML mistakes?
  
  Retrieved Context:
  [Source 1] AgriSage-Android-based-Application — AgriSage...
  CNN based deep learning algorithm is used for disease detection...
  
  [Source 2] Prediction-Analysis-for-E-commerce — Prediction Analysis...
  Machine learning models require proper training data...
  
  [continues with other sources]
  ```

- **What OpenAI returns**:
  ```
  Common approaches and considerations in ML FYP projects include:
  
  1. **Deep Learning for Classification**
     CNN-based algorithms are commonly used...
     (AgriSage Android based Application)
  
  2. **Data Requirements**
     Projects need sufficient training data...
     (Prediction Analysis for E-commerce)
  
  [structured answer with citations]
  ```

- **Analogy**: Like giving a research assistant 8 relevant pages from different PDF reports and asking them to write a summary answer

---

## Technical Concepts Simplified

### What is RAG (Retrieval-Augmented Generation)?

**Simple explanation**: Search first, then answer

**Traditional ChatGPT**:
```
You: What are FYP requirements?
ChatGPT: [Makes up answer from general knowledge]
Problem: Might be wrong for YOUR university
```

**RAG Approach**:
```
You: What are FYP requirements?
System: [Searches your 27 PDF documents]
System: [Finds relevant sections from templates]
System: [Gives those sections to ChatGPT]
ChatGPT: [Answers using ONLY those sections]
Result: Accurate, institution-specific answer!
```

### What are Embeddings?

**Simple explanation**: Converting text into numbers so computers can understand similarity

**Example**:
```
"Dog" might become: [0.8, 0.2, 0.1, ...]
"Cat" might become: [0.7, 0.3, 0.1, ...]  ← Similar to dog!
"Car" might become: [0.1, 0.1, 0.9, ...]  ← Very different!
```

**Why useful**: Computer can quickly calculate that "dog" and "cat" are more similar than "dog" and "car"

**In our project**: 
- Each chunk of text becomes 1536 numbers
- Your question also becomes 1536 numbers
- We find chunks whose numbers are closest to your question's numbers

### What is FAISS?

**Simple explanation**: Super-fast search engine for embeddings

**Without FAISS**: Compare your question to all 860 chunks one by one (slow)
**With FAISS**: Special data structure finds matches instantly (fast)

**Analogy**: 
- Without FAISS: Looking through every book in a library
- With FAISS: Using the library's card catalog system

### What is Vector Search?

**Simple explanation**: Searching by meaning, not by keywords

**Keyword search** (like Ctrl+F):
```
Search: "deadline"
Finds: Exact word "deadline"
Misses: "due date", "submission date", "timeline"
```

**Vector search** (our system):
```
Search: "deadline"
Finds: "deadline", "due date", "submission date", "timeline"
Because all have similar meanings (similar embeddings)
```

---

## The Complete Journey: From Question to Answer

### Visualization of Data Flow

```
┌─────────────────────────────────────────────────────────┐
│  USER TYPES QUESTION                                     │
│  "What weaknesses are common in ML projects?"           │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (question string)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  app.py - respond()                                      │
│  Receives the question from web interface               │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (question + history)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  rag_chat.py - answer_question()                        │
│  Main orchestrator                                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (loads settings)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  settings.py - load_settings()                          │
│  Gets API key, paths, model choices                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (settings object)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  index_store.py - load_index()                          │
│  Loads the prepared search engine and 860 chunks        │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (index + chunks)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  retriever.py - embed_query()                           │
│  Converts question to embedding using OpenAI            │
│  "What weaknesses..." → [0.123, -0.456, ...]           │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (query embedding)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  retriever.py - retrieve()                              │
│  Searches FAISS index for similar chunks                │
│  Returns top 8 most relevant (score ≥ 0.3, max 3/doc)  │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (8 relevant chunks)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  rag_chat.py - _format_context()                        │
│  Formats chunks into readable context                   │
│  [Source 1] Document X — Title...                       │
│  [Source 2] Document Y — Title...                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (formatted context string)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  OpenAI API Call                                         │
│  Sends: System prompt + Context + Question              │
│  Receives: Structured answer with citations             │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (generated answer)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  app.py - Updates chat interface                        │
│  Displays answer to user in browser                     │
└─────────────────────────────────────────────────────────┘
```

---

## Common Questions Answered

### Q: Why do we chunk documents?
**A**: AI models have a limit on how much text they can read at once (~4,000 words). Our 27 PDFs together have far more content, so we break them into 860 smaller pieces. When you ask a question, we only send the 8 most relevant pieces.

### Q: Why use OpenAI? Can't we do it ourselves?
**A**: Creating an AI that understands language requires billions of dollars and years of research. OpenAI has done this, so we use their API (like renting their AI). We only pay for what we use (few cents per conversation).

### Q: Is my data private?
**A**: The 27 PDF documents stay on your computer. When you ask a question:
1. Only the 8 most relevant chunks are sent to OpenAI (not all documents)
2. OpenAI processes them and returns an answer
3. OpenAI doesn't save or train on your data (per their API policy)

### Q: Why is first-time setup slow?
**A**: Creating embeddings for 860 chunks requires calling OpenAI's API multiple times (in batches of 64). Each API call takes a few seconds. This is done once. After that, everything is instant.

### Q: What if I add new documents?
**A**: Set `FYP_REBUILD_INDEX=1` in `.env` and run `python -m rag.ingest` again. It will re-process all PDFs.

### Q: How much does it cost to run?
**A**:
- **Setup (one-time)**: ~$0.05-0.10 (embedding 860 chunks)
- **Each question**: ~$0.001-0.002 (embedding question + GPT completion)
- **100 questions**: ~$0.10-0.20

### Q: Can I use this for other topics?
**A**: Yes! Just replace the PDF documents in `fyp_insight_kb/documents/` with any topic (company policies, medical guidelines, legal documents, etc.). Rebuild the index and the system works the same way.

### Q: Why PDF files instead of text files?
**A**: PDF is the standard format for academic documents. Real FYP reports, proposals, and templates are submitted as PDFs. Using pypdf library, we extract text directly from PDFs while preserving page structure.

---

## Summary: The Big Picture

**What**: An AI chatbot that answers questions using ONLY your private PDF documents

**Why**: Ensure accurate, institution-specific information (not generic internet knowledge)

**How**: 
1. PDF documents are pre-processed (text extracted, chunked, and embedded)
2. When you ask a question, it's converted to a searchable format
3. Relevant chunks are found using fast vector search (860 chunks, top 8 returned)
4. Those chunks are given to OpenAI's GPT
5. GPT composes an answer using only those chunks
6. Citations are included showing which documents were used

**Technology Stack**:
- **Document Storage**: PDF files (27 university documents)
- **Text Extraction**: pypdf library
- **Search**: FAISS (Facebook's open-source vector search)
- **AI**: OpenAI's GPT-4o-mini (language understanding) + text-embedding-3-small (search)
- **Interface**: Gradio (Python web framework)
- **Language**: Python 3.12+

**Key Numbers**:
- **Documents**: 27 PDF files
- **Chunks**: 860 text pieces
- **Chunk size**: 2000 characters with 400 overlap
- **Retrieved per query**: Top 8 chunks (score ≥ 0.3, max 3 per document)
- **Index build time**: ~30-60 seconds
- **Response time**: 2-5 seconds per question

**Benefits**:
- ✅ Answers are grounded in your PDF documents
- ✅ Citations provided for verification
- ✅ Won't make up information
- ✅ Fast responses (2-5 seconds)
- ✅ Easy to update (just add/edit PDFs and rebuild)
- ✅ Costs very little to run
- ✅ Works with real academic PDF formats

---

## Final Note

This project combines modern AI with traditional document search to create a reliable, citation-backed chatbot. Unlike general chatbots that might hallucinate (make up) information, this system is constrained to only use your provided PDF documents, making it perfect for institutional knowledge, policies, guidelines, and domain-specific question answering.

The entire codebase is ~500 lines of Python, but achieves sophisticated AI capabilities by cleverly combining:
1. PDF text extraction for real document formats
2. Vector search for finding relevant information
3. Large language models for natural language understanding
4. Strict prompting to prevent hallucination

This is a modern example of RAG (Retrieval-Augmented Generation), one of the most practical and reliable ways to use AI for real-world applications.

---

*Updated: January 2026 - Reflects current PDF-based knowledge base with 27 documents and 860 chunks*

---

**Questions or need clarification on any part? The project is designed to be transparent and understandable!**
