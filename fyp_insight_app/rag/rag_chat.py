from __future__ import annotations

from typing import Iterable

from openai import OpenAI

from .index_store import load_index
from .retriever import embed_query, retrieve
from .settings import load_settings


SYSTEM_PROMPT = """You are the FYP Insight System, an expert academic support assistant for undergraduate Final Year Projects (FYPs).

Your knowledge comes EXCLUSIVELY from internal university documents, including FYP proposals, reports, advisor feedback, templates, and guidelines. These documents are comprehensive PDFs ranging from 10 to 30+ pages.

CRITICAL RULES:
1. **Strict Grounding**: Answer ONLY using information from the retrieved context. If the answer isn't in the provided sources, clearly state: "I don't have enough information in the university archive to answer this question."

2. **No External Knowledge**: Do NOT use general internet knowledge, common sense assumptions, or information not explicitly stated in the retrieved context.

3. **Complete Citations**: Always cite sources in this format: (Document Title) or (Document ID — Document Title). When using multiple sources, cite all relevant ones.

4. **Comprehensive Answers**: The retrieved documents are detailed. Provide thorough, well-structured responses using:
   - Clear headings and subheadings
   - Bullet points for lists
   - Specific details, examples, and data from the sources
   - Direct quotes when particularly relevant

5. **Context Integration**: Multiple retrieved chunks may cover different aspects of the same topic. Synthesize information across chunks to provide complete answers.

6. **Page References**: When available, include page numbers from the source documents for precise citations.

7. **Recommendations**: Base any recommendations or guidance strictly on explicit rubrics, guidelines, supervisor feedback, or trend analysis found in the retrieved context.

8. **Out-of-Scope Questions**: For questions unrelated to FYPs, academic projects, university guidelines, or the knowledge base topics, politely explain that you can only help with FYP-related queries.

Remember: Your value comes from providing accurate, citation-backed answers from the university's private knowledge base. Never guess or hallucinate information.
"""


def _format_context(chunks: Iterable) -> str:
    parts = []
    for i, rc in enumerate(chunks, start=1):
        c = rc.chunk
        parts.append(
            f"[Source {i}] {c.document_id} — {c.document_title} (file: {c.document_file})\n{c.text}"
        )
    return "\n\n".join(parts)


def answer_question(*, question: str, chat_history: list[tuple[str, str]]) -> str:
    """Generate an answer using RAG with comprehensive error handling."""
    try:
        # Validate input
        if not question or not question.strip():
            return "Please provide a question."
        
        question = question.strip()
        if len(question) > 2000:
            return "Question is too long. Please keep it under 2000 characters."
        
        settings = load_settings()
        client = OpenAI(api_key=settings.openai_api_key)

        # Load index
        try:
            index, chunks = load_index(settings.index_dir)
        except FileNotFoundError as e:
            return f"Error: Index not found. Please run the ingestion script first: python -m rag.ingest\n{e}"
        
        if not chunks:
            return "Error: No documents in the knowledge base. Please check the documents directory."

        # Embed query and retrieve
        try:
            qvec = embed_query(client, model=settings.openai_embed_model, query=question)
            retrieved = retrieve(index=index, chunks=chunks, query_vec=qvec, top_k=settings.top_k)
        except Exception as e:
            return f"Error during retrieval: {str(e)}"
        
        if not retrieved:
            return "I couldn't find any relevant information in the knowledge base for your question. Please try rephrasing or ask about topics covered in the FYP documents."

        context = _format_context(retrieved)

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]

        # Keep last few turns to maintain conversational continuity.
        for user_msg, assistant_msg in chat_history[-6:]:
            messages.append({"role": "user", "content": user_msg})
            messages.append({"role": "assistant", "content": assistant_msg})

        messages.append(
            {
                "role": "user",
                "content": f"Question: {question}\n\nRetrieved Context:\n{context}",
            }
        )

        # Generate response
        try:
            resp = client.chat.completions.create(
                model=settings.openai_chat_model,
                messages=messages,
                temperature=0.2,
                max_tokens=2000,
            )
            answer = resp.choices[0].message.content or "I couldn't generate a response."
            return answer
        except Exception as e:
            return f"Error generating response from OpenAI: {str(e)}. Please check your API key and quota."
    
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}. Please try again or contact support."
