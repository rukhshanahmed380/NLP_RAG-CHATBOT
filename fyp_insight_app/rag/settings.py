from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    workspace_root: Path
    documents_dir: Path
    index_dir: Path
    openai_api_key: str
    openai_chat_model: str
    openai_embed_model: str
    chunk_size_chars: int
    chunk_overlap_chars: int
    top_k: int


def load_settings() -> Settings:
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "OPENAI_API_KEY is not set. Put your key in fyp_insight_app/.env (do not commit it)."
        )
    
    workspace_root = Path(__file__).resolve().parents[1]
    documents_dir = (workspace_root / ".." / "fyp_insight_kb" / "documents").resolve()
    index_dir = (workspace_root / "index").resolve()

    return Settings(
        workspace_root=workspace_root,
        documents_dir=documents_dir,
        index_dir=index_dir,
        openai_api_key=api_key,
        openai_chat_model=os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini"),
        openai_embed_model=os.getenv("OPENAI_EMBED_MODEL", "text-embedding-3-small"),
        chunk_size_chars=int(os.getenv("FYP_CHUNK_SIZE_CHARS", "2000")),  # Increased for large PDFs
        chunk_overlap_chars=int(os.getenv("FYP_CHUNK_OVERLAP_CHARS", "400")),  # More overlap for context
        top_k=int(os.getenv("FYP_TOP_K", "8")),  # Retrieve more chunks for large documents
    )
