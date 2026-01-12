from __future__ import annotations

import os
from pathlib import Path

import faiss
from openai import OpenAI

from .chunking import chunk_document
from .index_store import save_index, to_faiss_matrix
from .settings import load_settings


def _read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def build_index() -> None:
    settings = load_settings()

    if not settings.documents_dir.exists():
        raise FileNotFoundError(
            f"Documents folder not found: {settings.documents_dir}. Expected your KB at ../fyp_insight_kb/documents"
        )

    rebuild = os.getenv("FYP_REBUILD_INDEX", "0") == "1"
    index_file = settings.index_dir / "index.faiss"
    chunks_file = settings.index_dir / "chunks.jsonl"
    if not rebuild and index_file.exists() and chunks_file.exists():
        print(f"Index already exists at: {settings.index_dir}")
        print("Set FYP_REBUILD_INDEX=1 to rebuild.")
        return

    client = OpenAI(api_key=settings.openai_api_key)

    all_chunks = []
    for file_path in sorted(settings.documents_dir.glob("*.txt")):
        raw = _read_text_file(file_path)
        all_chunks.extend(
            chunk_document(
                document_file=file_path.name,
                raw_text=raw,
                chunk_size_chars=settings.chunk_size_chars,
                chunk_overlap_chars=settings.chunk_overlap_chars,
            )
        )

    if not all_chunks:
        raise RuntimeError("No chunks produced. Check that documents are non-empty.")

    print(f"Total chunks: {len(all_chunks)}")

    # Embed in batches to reduce request size.
    vectors: list[list[float]] = []
    batch_size = 64
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i : i + batch_size]
        resp = client.embeddings.create(
            model=settings.openai_embed_model,
            input=[c.text for c in batch],
        )
        vectors.extend([d.embedding for d in resp.data])
        print(f"Embedded {min(i + batch_size, len(all_chunks))}/{len(all_chunks)}")

    mat = to_faiss_matrix(vectors)
    dim = mat.shape[1]

    index = faiss.IndexFlatIP(dim)
    faiss.normalize_L2(mat)
    index.add(mat)

    save_index(settings.index_dir, index, all_chunks)
    print(f"Saved index to: {settings.index_dir}")


if __name__ == "__main__":
    build_index()
