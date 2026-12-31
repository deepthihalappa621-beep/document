"""Centralized configuration for DocuMind."""

from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment variables."""

    app_name: str = "DocuMind"
    llm_provider: str = os.getenv("LLM_PROVIDER", "extractive")  # ollama | gemini | extractive
    embedding_provider: str = os.getenv("EMBEDDING_PROVIDER", "local-tfidf")  # huggingface | gemini | local-tfidf

    # Model names
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2")
    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    hf_embedding_model: str = os.getenv("HF_EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

    # Chunking & retrieval
    chunk_size: int = int(os.getenv("CHUNK_SIZE", "900"))
    chunk_overlap: int = int(os.getenv("CHUNK_OVERLAP", "150"))
    top_k: int = int(os.getenv("TOP_K", "4"))
    min_relevance_score: float = float(os.getenv("MIN_RELEVANCE_SCORE", "0.05"))
    max_history_turns: int = int(os.getenv("MAX_HISTORY_TURNS", "5"))

    # Storage
    index_dir: str = os.getenv("INDEX_DIR", "data/index")


settings = Settings()
