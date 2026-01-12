# FYP Insight System - Complete Project Explanation
## For Non-Technical People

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

Imagine you have a **smart librarian** who has read all 30 internal university documents about Final Year Projects (FYPs). When you ask this librarian a question like *"What are common mistakes in machine learning projects?"*, the librarian:

1. **Searches** through all 30 documents to find relevant information
2. **Reads** the most relevant parts
3. **Answers** your question using ONLY information from those documents
4. **Cites** which documents the answer came from

This project is that smart librarian! It's a chatbot that helps students and supervisors with FYP-related questions by searching through a private collection of university documents.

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
│  Looks through 30 documents to find relevant information     │
│  Like Google search, but only for our 30 documents          │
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
│   objectives, methodology... (Document 22 - Proposal         │
│   Template)"                                                 │
└─────────────────────────────────────────────────────────────┘
```

### Why This Approach?

**Traditional Chatbot Problem**: ChatGPT or other AI chatbots use general internet knowledge. They might give wrong information about YOUR university's specific rules.

**Our Solution**: We give the AI ONLY your university's documents. It can only answer from those documents, ensuring accurate, institution-specific guidance.

---

## Project Structure Explained

### The Two Main Folders:

```
New folder/                         (Your Project Home)
│
├── fyp_insight_kb/                 (📚 The Library)
│   └── documents/                  (30 university documents)
│       ├── Document_01...txt       (Project summaries)
│       ├── Document_11...txt       (Supervisor feedback)
│       ├── Document_17...txt       (Rubrics & guidelines)
│       └── ...                     (More documents)
│
└── fyp_insight_app/                (🤖 The Smart Librarian)
    ├── rag/                        (The Brain - Search & Answer Logic)
    ├── app.py                      (The Face - Website Interface)
    ├── .env                        (Secret Password for AI)
    └── requirements.txt            (List of Tools Needed)
```

### What Each Folder Contains:

#### 📚 `fyp_insight_kb/` (Knowledge Base = The Library)
- **Purpose**: Stores all the university documents
- **Contents**: 30 text files with information about:
  - Past FYP project summaries (what worked, what didn't)
  - Supervisor feedback and evaluations
  - Assessment rubrics and grading criteria
  - Proposal templates and guidelines
  - Research trends and recommendations
- **Analogy**: Think of this as a filing cabinet with 30 folders

#### 🤖 `fyp_insight_app/` (Application = The Smart Librarian)
- **Purpose**: The actual chatbot program
- **What it does**:
  - Reads the documents from the library
  - Searches them when you ask questions
  - Uses AI to compose answers
  - Shows you a nice website to chat

---

## Step-by-Step: What Happens When You Ask a Question

Let's say you type: **"What are common weaknesses in ML projects?"**

### Phase 1: First-Time Setup (Done Once)
Before the chatbot can answer questions, it needs to prepare:

**Step 1: Reading Documents** (`ingest.py`)
```
The program opens all 30 documents and reads them
↓
Breaks each document into smaller "chunks" (like paragraphs)
↓
Creates 118 small pieces of text that can be searched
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
This fingerprint is compared to all 118 chunk fingerprints
```

**Step 2: Finding Relevant Information** (`retriever.py`)
```
The search engine finds the 5 most similar chunks
For example:
- Chunk from Document 11: "ML projects often lack baseline comparisons..."
- Chunk from Document 12: "Common issue: insufficient testing..."
- Chunk from Document 03: "Data leakage was a major problem..."
etc.
```

**Step 3: Composing the Answer** (`rag_chat.py`)
```
All 5 relevant chunks are given to OpenAI's GPT
↓
Along with the instruction: "Answer ONLY using this information"
↓
GPT reads the chunks and writes a structured answer
↓
Adds citations: "(Document 11 - Supervisor Evaluation Report)"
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

### Root Level Files (New folder/)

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

---

### Knowledge Base Files (fyp_insight_kb/documents/)

#### 30 Text Documents
Each document follows this format:
```
Document ID:
FYP_01

Document Title:
AI Student Services Chatbot - 2021

Project Summary:
[Detailed description of a past FYP project]

Common Issues Found:
[Problems encountered]

Recommendations:
[Lessons learned]
```

**Documents are categorized:**
- **Documents 01-10**: Summaries of past FYP projects (case studies)
- **Documents 11-16**: Supervisor feedback reports (what supervisors noticed)
- **Documents 17-21**: Rubrics and assessment guidelines (how projects are graded)
- **Documents 22-26**: Templates and submission guidelines (how to format work)
- **Documents 27-30**: Trend reports and research gaps (what's popular, what's needed)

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
  ```
- **Why separate file**: So you don't accidentally share your password
- **Analogy**: Your private keychain

#### `requirements.txt` - Software Dependencies
- **What**: List of tools (Python packages) the project needs
- **Contents**:
  - `openai` - To talk to OpenAI's AI
  - `gradio` - To create the website
  - `faiss-cpu` - Fast search engine
  - `numpy` - Math calculations
  - `python-dotenv` - Read `.env` file
- **Analogy**: Shopping list of ingredients for a recipe

#### `README.md` (in app folder)
- **What**: Instructions specific to running the chatbot
- **Contains**: How to start the server, how to rebuild the index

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
- **Important logic**:
  - Checks if OpenAI API key exists (stops if missing)
  - Calculates paths to documents folder
  - Loads environment variables
- **Analogy**: The project's settings menu

#### `chunking.py` - Document Processor
- **What it does**: Breaks large documents into searchable pieces
- **Why needed**: AI can only read ~1-2 pages at a time, but our documents are longer
- **Key function**:
  ```python
  chunk_document(document_file, raw_text)
  # Input: One big document
  # Output: Many small chunks (1400 characters each)
  # Each chunk overlaps with next (200 characters)
  # to maintain context
  ```
- **Example**:
  ```
  Original document (5000 characters):
  "Document ID: FYP_01 ... [long text] ... Recommendations: ..."
  
  Becomes:
  Chunk 1: Characters 0-1400
  Chunk 2: Characters 1200-2600 (overlaps with chunk 1)
  Chunk 3: Characters 2400-3800 (overlaps with chunk 2)
  etc.
  ```
- **Why overlap**: So sentences aren't cut off awkwardly
- **Analogy**: Cutting a long book into chapters, with each chapter's last page also appearing as the first page of the next chapter

#### `index_store.py` - Storage Manager
- **What it does**: Saves and loads the search index
- **Key functions**:
  ```python
  save_index(index_dir, index, chunks)
  # Saves the search engine to disk
  # Stores chunks in a file
  
  load_index(index_dir)
  # Loads the search engine from disk
  # Loads chunks from file
  ```
- **Files it creates**:
  - `index.faiss` - Binary file with search data (can't read directly)
  - `chunks.jsonl` - Text file with all chunks (human-readable)
- **Analogy**: Saves your prepared search engine so you don't have to recreate it every time (like saving a video game)

#### `ingest.py` - Index Builder (The Preparation Phase)
- **What it does**: One-time setup to prepare documents for searching
- **When to run**: First time, or when documents change
- **What happens step-by-step**:
  
  1. **Load Settings**
     ```python
     settings = load_settings()
     # Gets API key, finds documents folder
     ```
  
  2. **Read All Documents**
     ```python
     for file in documents/*.txt:
         raw = read_text_file(file)
     # Reads all 30 documents
     ```
  
  3. **Chunk Documents**
     ```python
     chunks = chunk_document(file, raw)
     # Breaks into small pieces
     # Result: 118 chunks total
     ```
  
  4. **Convert to Fingerprints (Embeddings)**
     ```python
     for each batch of chunks:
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

- **Why this takes time**: Calling OpenAI API for 118 chunks
- **Cost**: Small amount of money (few cents) for embeddings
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
     retrieve(index, chunks, query_vec, top_k=5)
     # Compares your query fingerprint to all chunk fingerprints
     # Finds 5 most similar
     # Returns the actual text of those chunks
     ```

- **How similarity works**:
  ```
  Your question: [0.2, 0.5, -0.3, ...]
  Chunk 1:       [0.3, 0.4, -0.2, ...]  ← Very similar! (similarity: 0.95)
  Chunk 2:       [0.1, 0.6, -0.1, ...]  ← Similar (similarity: 0.87)
  Chunk 3:       [-0.5, 0.1, 0.8, ...] ← Not similar (similarity: 0.23)
  
  Returns: Chunks 1, 2, and 3 other high-scoring chunks
  ```

- **Technology**: FAISS (Facebook AI Similarity Search) - ultra-fast
- **Analogy**: Like typing in Google and getting search results, but for your 30 documents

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
     """
     # This tells the AI its role and rules
     ```
  
  2. **Format Context** (Prepare Search Results)
     ```python
     _format_context(chunks)
     # Takes the 5 chunks found by search
     # Formats them nicely:
     # [Source 1] Document 11 - Title
     # Text of chunk 1
     # 
     # [Source 2] Document 03 - Title
     # Text of chunk 2
     # etc.
     ```
  
  3. **Answer Question** (Main Logic)
     ```python
     answer_question(question, chat_history):
         # 1. Search for relevant chunks
         retrieved = retrieve(query)
         
         # 2. Format the context
         context = format_context(retrieved)
         
         # 3. Build conversation
         messages = [
             system_prompt,
             previous_chat_history,
             current_question + context
         ]
         
         # 4. Ask OpenAI to answer
         response = openai.chat.completions.create(
             model="gpt-4o-mini",
             messages=messages
         )
         
         # 5. Return answer
         return response.content
     ```

- **What OpenAI receives**:
  ```
  System: You are FYP Insight System. Use only retrieved context...
  
  User: What are common ML mistakes?
  
  Retrieved Context:
  [Source 1] Document 11 - Supervisor Evaluation
  Many ML projects fail to establish baseline comparisons...
  
  [Source 2] Document 12 - ML Project Feedback
  Insufficient testing is a recurring issue...
  
  [continues with other sources]
  ```

- **What OpenAI returns**:
  ```
  Common weaknesses in ML FYP projects include:
  
  1. **Lack of Baseline Comparisons**
     Many projects fail to compare their model against 
     simple baselines... (Document 11 - Supervisor Evaluation)
  
  2. **Insufficient Testing**
     Projects often lack systematic testing... 
     (Document 12 - ML Project Feedback)
  
  [structured answer with citations]
  ```

- **Analogy**: Like giving a research assistant 5 relevant pages from different books and asking them to write a summary answer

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
System: [Searches your 30 documents]
System: [Finds relevant sections]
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

**Without FAISS**: Compare your question to all 118 chunks one by one (slow)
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
│  Loads the prepared search engine and chunks            │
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
│  Returns top 5 most relevant chunks                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ (5 relevant chunks)
                     ▼
┌─────────────────────────────────────────────────────────┐
│  rag_chat.py - _format_context()                        │
│  Formats chunks into readable context                   │
│  [Source 1] Document X...                               │
│  [Source 2] Document Y...                               │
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
**A**: AI models have a limit on how much text they can read at once (like ~4,000 words for GPT-4o-mini). Our documents together are much longer, so we break them into smaller pieces. When you ask a question, we only send the most relevant pieces.

### Q: Why use OpenAI? Can't we do it ourselves?
**A**: Creating an AI that understands language requires billions of dollars and years of research. OpenAI has done this, so we use their API (like renting their AI). We only pay for what we use (few cents per conversation).

### Q: Is my data private?
**A**: The 30 documents stay on your computer. When you ask a question:
1. Only relevant chunks are sent to OpenAI (not all documents)
2. OpenAI processes them and returns an answer
3. OpenAI doesn't save or train on your data (per their API policy)

### Q: Why is first-time setup slow?
**A**: Creating embeddings for 118 chunks requires calling OpenAI's API 118÷64 ≈ 2 times (we batch them). Each API call takes a few seconds. This is done once. After that, everything is instant.

### Q: What if I add new documents?
**A**: Set `FYP_REBUILD_INDEX=1` in `.env` and run `python -m rag.ingest` again. It will re-process everything.

### Q: How much does it cost to run?
**A**:
- **Setup (one-time)**: ~$0.01 (embedding 118 chunks)
- **Each question**: ~$0.001-0.002 (embedding question + GPT completion)
- **100 questions**: ~$0.10-0.20

### Q: Can I use this for other topics?
**A**: Yes! Just replace the documents in `fyp_insight_kb/documents/` with any topic (company policies, medical guidelines, legal documents, etc.). The system works the same way.

---

## Summary: The Big Picture

**What**: An AI chatbot that answers questions using ONLY your private documents

**Why**: Ensure accurate, institution-specific information (not generic internet knowledge)

**How**: 
1. Documents are pre-processed (chunked and embedded)
2. When you ask a question, it's converted to a searchable format
3. Relevant chunks are found using fast vector search
4. Those chunks are given to OpenAI's GPT
5. GPT composes an answer using only those chunks
6. Citations are included showing which documents were used

**Technology Stack**:
- **Storage**: Plain text files (human-readable)
- **Search**: FAISS (Facebook's open-source vector search)
- **AI**: OpenAI's GPT-4o-mini (language understanding) + text-embedding-3-small (search)
- **Interface**: Gradio (Python web framework)
- **Language**: Python 3.12

**Benefits**:
- ✅ Answers are grounded in your documents
- ✅ Citations provided for verification
- ✅ Won't make up information
- ✅ Fast responses (< 2 seconds)
- ✅ Easy to update (just add/edit documents)
- ✅ Costs very little to run

---

## Final Note

This project combines modern AI with traditional document search to create a reliable, citation-backed chatbot. Unlike general chatbots that might hallucinate (make up) information, this system is constrained to only use your provided documents, making it perfect for institutional knowledge, policies, guidelines, and domain-specific question answering.

The entire codebase is ~500 lines of Python, but achieves sophisticated AI capabilities by cleverly combining:
1. Vector search for relevant information
2. Large language models for natural language understanding
3. Strict prompting to prevent hallucination

This is a modern example of RAG (Retrieval-Augmented Generation), one of the most practical and reliable ways to use AI for real-world applications.

---

**Questions or need clarification on any part? The project is designed to be transparent and understandable!**
