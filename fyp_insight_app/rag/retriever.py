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
    scores, ids = index.search(query_vec, top_k)
    results: list[RetrievedChunk] = []
    for score, idx in zip(scores[0].tolist(), ids[0].tolist()):
        if idx < 0 or idx >= len(chunks):
            continue
        results.append(RetrievedChunk(chunk=chunks[idx], score=float(score)))
    return results
