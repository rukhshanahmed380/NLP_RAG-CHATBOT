from __future__ import annotations

from typing import Iterable

from openai import OpenAI

from .index_store import load_index
from .retriever import embed_query, retrieve
from .settings import load_settings


SYSTEM_PROMPT = """You are the FYP Insight System, an academic support assistant for undergraduate Final Year Projects (FYPs).

Use ONLY the provided internal university documents (retrieved context) to answer.

Rules:
- If the answer is not supported by the retrieved context, say you do not have enough information in the archive.
- Do not use general internet knowledge.
- Prefer structured academic tone: headings and bullet points where appropriate.
- Always cite sources as: (Document ID – Document Title). If multiple sources, cite all relevant.
- If asked for recommendations, ground them in recurring issues, rubrics, or guidance in the context.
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
    settings = load_settings()
    client = OpenAI(api_key=settings.openai_api_key)

    index, chunks = load_index(settings.index_dir)

    qvec = embed_query(client, model=settings.openai_embed_model, query=question)
    retrieved = retrieve(index=index, chunks=chunks, query_vec=qvec, top_k=settings.top_k)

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

    resp = client.chat.completions.create(
        model=settings.openai_chat_model,
        messages=messages,
        temperature=0.2,
    )

    return resp.choices[0].message.content or ""
