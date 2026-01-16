from __future__ import annotations

import os
from pathlib import Path

import faiss
from openai import OpenAI
from pypdf import PdfReader

from .chunking import chunk_document
from .index_store import save_index, to_faiss_matrix
from .settings import load_settings


def _clean_text(text: str) -> str:
    """Clean extracted text by removing extra whitespace and common artifacts."""
    import re
    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove common PDF artifacts
    text = re.sub(r'\x00', '', text)  # Null bytes
    text = re.sub(r'[\u200b-\u200f\ufeff]', '', text)  # Zero-width spaces
    return text.strip()


def _extract_pdf_metadata(reader: PdfReader, filename: str) -> tuple[str, str]:
    """Extract document ID and title from PDF metadata or filename."""
    # Try to get metadata from PDF
    metadata = reader.metadata
    title = ""
    if metadata and metadata.title:
        title = str(metadata.title).strip()
    
    # Fallback: Use filename for both ID and title
    if not title:
        title = filename.replace(".pdf", "").replace("_", " ").strip()
    
    # Generate document ID from filename
    doc_id = filename.replace(".pdf", "").replace(" ", "-").replace("_", "-")
    
    return doc_id, title


def _read_pdf_file(path: Path) -> tuple[str, str, str]:
    """Extract text and metadata from all pages of a PDF file.
    
    Returns:
        tuple: (full_text, document_id, document_title)
    """
    try:
        reader = PdfReader(path)
        if not reader.pages:
            print(f"Warning: {path.name} has no pages")
            return "", "", ""
        
        # Extract metadata
        doc_id, doc_title = _extract_pdf_metadata(reader, path.name)
        
        # Extract text from all pages
        pages_text = []
        for page_num, page in enumerate(reader.pages, start=1):
            try:
                text = page.extract_text()
                if text and len(text.strip()) > 50:  # Skip nearly empty pages
                    cleaned = _clean_text(text)
                    if cleaned:
                        # Add page marker for better context
                        pages_text.append(f"[Page {page_num}]\n{cleaned}")
            except Exception as e:
                print(f"  Warning: Failed to extract page {page_num}: {e}")
                continue
        
        if not pages_text:
            print(f"Warning: No text extracted from {path.name}")
            return "", "", ""
        
        full_text = "\n\n".join(pages_text)
        return full_text, doc_id, doc_title
        
    except Exception as e:
        print(f"Error: Failed to read {path.name}: {e}")
        return "", "", ""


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
    for file_path in sorted(settings.documents_dir.glob("*.pdf")):
        print(f"Processing: {file_path.name}")
        raw_text, doc_id, doc_title = _read_pdf_file(file_path)
        if not raw_text:
            print(f"  Skipped (empty or failed to read)")
            continue
        
        print(f"  Document: {doc_title} (ID: {doc_id})")
        print(f"  Text length: {len(raw_text)} characters")
        
        chunks_before = len(all_chunks)
        all_chunks.extend(
            chunk_document(
                document_file=file_path.name,
                raw_text=raw_text,
                document_id=doc_id,
                document_title=doc_title,
                chunk_size_chars=settings.chunk_size_chars,
                chunk_overlap_chars=settings.chunk_overlap_chars,
            )
        )
        print(f"  Extracted {len(all_chunks) - chunks_before} chunks from this PDF")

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
