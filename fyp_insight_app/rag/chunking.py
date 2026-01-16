from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    document_file: str
    document_id: str
    document_title: str
    text: str


def _extract_header_value(text: str, header: str) -> str:
    # Very small, deterministic parser for our document format.
    # Expects lines like "Document ID:" followed by the value on the next line.
    lines = [ln.rstrip("\n") for ln in text.splitlines()]
    for i, ln in enumerate(lines):
        if ln.strip().lower() == header.strip().lower():
            # value is expected on the next non-empty line
            for j in range(i + 1, min(i + 10, len(lines))):
                if lines[j].strip():
                    return lines[j].strip()
    return ""


def chunk_document(
    *,
    document_file: str,
    raw_text: str,
    document_id: str,
    document_title: str,
    chunk_size_chars: int,
    chunk_overlap_chars: int,
) -> list[Chunk]:
    """Split document text into overlapping chunks with metadata.
    
    For PDFs with 20-30 pages, uses intelligent chunking with:
    - Larger chunk sizes to maintain context
    - Semantic boundary detection (paragraph breaks)
    - Page marker preservation
    """
    text = raw_text.strip()
    if not text:
        return []

    chunks: list[Chunk] = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = min(start + chunk_size_chars, len(text))
        
        # If not at the end, try to break at a paragraph or sentence boundary
        if end < len(text):
            # Look for paragraph break within last 200 chars
            search_start = max(start, end - 200)
            para_break = text.rfind('\n\n', search_start, end)
            if para_break > start:
                end = para_break + 2  # Include the newlines
            else:
                # Look for sentence break (. ! ?) followed by space
                for punct in ['. ', '! ', '? ', '.\n', '!\n', '?\n']:
                    sent_break = text.rfind(punct, search_start, end)
                    if sent_break > start:
                        end = sent_break + len(punct)
                        break
        
        chunk_text = text[start:end].strip()

        if chunk_text and len(chunk_text) > 50:  # Skip tiny chunks
            chunk_id = f"{document_id}::chunk_{chunk_index:04d}"
            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    document_file=document_file,
                    document_id=document_id,
                    document_title=document_title,
                    text=chunk_text,
                )
            )
            chunk_index += 1

        if end >= len(text):
            break

        # Use overlap, but ensure we move forward
        start = max(start + 1, end - chunk_overlap_chars)

    return chunks
