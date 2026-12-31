"""Vector store with FAISS support and automatic NumPy cosine-similarity fallback."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

import numpy as np

from src.ingest import DocumentChunk

try:
    import faiss  # type: ignore

    _HAS_FAISS = True
except ImportError:
    faiss = None
    _HAS_FAISS = False


class VectorStore:
    """In-memory and disk-persisted vector index over DocumentChunk objects."""

    def __init__(self) -> None:
        self.chunks: list[DocumentChunk] = []
        self.embeddings: np.ndarray | None = None
        self._faiss_index = None

    @property
    def backend_name(self) -> str:
        return "FAISS (IndexFlatIP)" if _HAS_FAISS else "NumPy Cosine Index"

    def build(self, chunks: list[DocumentChunk], embeddings: np.ndarray) -> None:
        """Index chunks and their L2-normalized embedding matrix."""
        self.chunks = list(chunks)
        if not self.chunks:
            self.embeddings = None
            self._faiss_index = None
            return

        vecs = np.asarray(embeddings, dtype="float32")
        self.embeddings = vecs
        if _HAS_FAISS:
            dim = vecs.shape[1]
            index = faiss.IndexFlatIP(dim)
            index.add(vecs)
            self._faiss_index = index

    def search(self, query_vec: np.ndarray, top_k: int = 4) -> list[tuple[DocumentChunk, float]]:
        """Return top_k (DocumentChunk, similarity_score) pairs."""
        if not self.chunks or self.embeddings is None:
            return []

        k = min(top_k, len(self.chunks))
        q = np.asarray(query_vec, dtype="float32").reshape(1, -1)

        if _HAS_FAISS and self._faiss_index is not None:
            scores, indices = self._faiss_index.search(q, k)
            return [
                (self.chunks[int(idx)], float(score))
                for score, idx in zip(scores[0], indices[0])
                if idx >= 0
            ]

        # NumPy cosine similarity (vectors are already L2-normalized)
        scores = (self.embeddings @ q.T).ravel()
        top_indices = np.argsort(scores)[::-1][:k]
        return [(self.chunks[int(i)], float(scores[i])) for i in top_indices]

    def save(self, directory: str | Path) -> None:
        """Persist chunks and embeddings to disk."""
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        with (path / "chunks.json").open("w", encoding="utf-8") as f:
            json.dump([asdict(c) for c in self.chunks], f, ensure_ascii=False, indent=2)
        if self.embeddings is not None:
            np.save(path / "embeddings.npy", self.embeddings)

    def load(self, directory: str | Path) -> bool:
        """Load persisted chunks and embeddings if present."""
        path = Path(directory)
        chunks_file = path / "chunks.json"
        emb_file = path / "embeddings.npy"
        if not chunks_file.exists() or not emb_file.exists():
            return False

        with chunks_file.open("r", encoding="utf-8") as f:
            raw_chunks = json.load(f)
        chunks = [DocumentChunk(**item) for item in raw_chunks]
        embeddings = np.load(emb_file)
        self.build(chunks, embeddings)
        return True
