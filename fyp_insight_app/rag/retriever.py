from __future__ import annotations

from dataclasses import dataclass

import faiss
import numpy as np
from openai import OpenAI

from .chunking import Chunk


@dataclass(frozen=True)
class RetrievedChunk:
    chunk: Chunk
    score: float


def _normalize(v: np.ndarray) -> np.ndarray:
    faiss.normalize_L2(v)
    return v


def embed_query(client: OpenAI, *, model: str, query: str) -> np.ndarray:
    """Embed a query text using OpenAI embeddings API.
    
    Args:
        client: OpenAI client
        model: Embedding model name
        query: Query text to embed
        
    Returns:
        Normalized embedding vector
        
    Raises:
        ValueError: If query is empty or too long
    """
    if not query or not query.strip():
        raise ValueError("Query cannot be empty")
    
    query = query.strip()
    if len(query) > 8000:  # OpenAI embedding limit
        query = query[:8000]
    
    resp = client.embeddings.create(model=model, input=[query])
    vec = np.array([resp.data[0].embedding], dtype=np.float32)
    return _normalize(vec)


def retrieve(
    *,
    index: faiss.Index,
    chunks: list[Chunk],
    query_vec: np.ndarray,
    top_k: int,
) -> list[RetrievedChunk]:
    """Retrieve top-k chunks with diversity and relevance scoring.
    
    Retrieves more candidates than needed, then applies:
    - Relevance filtering (score threshold)
    - Document diversity (avoid too many chunks from same document)
    """
    # Retrieve more candidates for better selection
    search_k = min(top_k * 3, len(chunks))
    scores, ids = index.search(query_vec, search_k)
    
    candidates: list[RetrievedChunk] = []
    for score, idx in zip(scores[0].tolist(), ids[0].tolist()):
        if idx < 0 or idx >= len(chunks):
            continue
        candidates.append(RetrievedChunk(chunk=chunks[idx], score=float(score)))
    
    # Filter by minimum relevance score (cosine similarity > 0.3 for real PDF documents)
    MIN_SCORE = 0.3
    candidates = [rc for rc in candidates if rc.score >= MIN_SCORE]
    
    # Apply diversity: limit chunks per document to ensure variety
    doc_count: dict[str, int] = {}
    MAX_PER_DOC = 3
    diverse_results: list[RetrievedChunk] = []
    
    for rc in candidates:
        doc_id = rc.chunk.document_id
        if doc_count.get(doc_id, 0) < MAX_PER_DOC:
            diverse_results.append(rc)
            doc_count[doc_id] = doc_count.get(doc_id, 0) + 1
        
        if len(diverse_results) >= top_k:
            break
    
    return diverse_results
