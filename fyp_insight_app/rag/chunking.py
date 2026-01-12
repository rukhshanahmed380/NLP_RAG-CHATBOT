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
    chunk_size_chars: int,
    chunk_overlap_chars: int,
) -> list[Chunk]:
    document_id = _extract_header_value(raw_text, "Document ID:") or "UNKNOWN"
    document_title = _extract_header_value(raw_text, "Document Title:") or "Untitled"

    text = raw_text.strip()
    if not text:
        return []

    chunks: list[Chunk] = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = min(start + chunk_size_chars, len(text))
        chunk_text = text[start:end].strip()

        if chunk_text:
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

        if end >= len(text):
            break

        start = max(0, end - chunk_overlap_chars)
        chunk_index += 1

    return chunks
