from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

import faiss
import numpy as np

from .chunking import Chunk


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def save_index(index_dir: Path, index: faiss.Index, chunks: list[Chunk]) -> None:
    ensure_dir(index_dir)

    faiss.write_index(index, str(index_dir / "index.faiss"))

    with (index_dir / "chunks.jsonl").open("w", encoding="utf-8") as f:
        for ch in chunks:
            f.write(json.dumps(asdict(ch), ensure_ascii=False) + "\n")


def load_index(index_dir: Path) -> tuple[faiss.Index, list[Chunk]]:
    index_path = index_dir / "index.faiss"
    chunks_path = index_dir / "chunks.jsonl"
    if not index_path.exists() or not chunks_path.exists():
        raise FileNotFoundError(
            f"Missing index files in {index_dir}. Run ingestion first (python -m rag.ingest)."
        )

    index = faiss.read_index(str(index_path))
    chunks: list[Chunk] = []
    with chunks_path.open("r", encoding="utf-8") as f:
        for line in f:
            obj = json.loads(line)
            chunks.append(Chunk(**obj))

    return index, chunks


def to_faiss_matrix(vectors: list[list[float]]) -> np.ndarray:
    mat = np.array(vectors, dtype=np.float32)
    if mat.ndim != 2:
        raise ValueError("Embeddings must be a 2D matrix")
    return mat
