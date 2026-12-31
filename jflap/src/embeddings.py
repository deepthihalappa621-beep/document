"""Embedding backends: local TF-IDF (offline, zero-download), HuggingFace, or Gemini."""

from __future__ import annotations

from typing import Protocol

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


class Embedder(Protocol):
    """Protocol for text embedding providers."""

    def fit_documents(self, texts: list[str]) -> np.ndarray: ...
    def embed_query(self, query: str) -> np.ndarray: ...


class TfidfEmbedder:
    """Fast, 100% offline TF-IDF embedder with L2 normalization."""

    def __init__(self) -> None:
        self._vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=8192,
            sublinear_tf=True,
        )
        self._fitted = False

    def fit_documents(self, texts: list[str]) -> np.ndarray:
        if not texts:
            return np.zeros((0, 1), dtype="float32")
        matrix = self._vectorizer.fit_transform(texts).toarray().astype("float32")
        self._fitted = True
        return _l2_normalize(matrix)

    def embed_query(self, query: str) -> np.ndarray:
        if not self._fitted:
            raise RuntimeError("TfidfEmbedder must be fitted on documents before querying.")
        vec = self._vectorizer.transform([query]).toarray().astype("float32")
        return _l2_normalize(vec)[0]


class HuggingFaceEmbedder:
    """Local sentence-transformers embedder for semantic search."""

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> None:
        from sentence_transformers import SentenceTransformer

        self._model = SentenceTransformer(model_name)

    def fit_documents(self, texts: list[str]) -> np.ndarray:
        vecs = self._model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
        return np.asarray(vecs, dtype="float32")

    def embed_query(self, query: str) -> np.ndarray:
        vec = self._model.encode([query], normalize_embeddings=True, show_progress_bar=False)[0]
        return np.asarray(vec, dtype="float32")


class GeminiEmbedder:
    """Google Gemini text embedding provider using google-genai SDK."""

    def __init__(self, api_key: str, model: str = "gemini-embedding-001") -> None:
        from google import genai

        self._client = genai.Client(api_key=api_key)
        self._model = model

    def fit_documents(self, texts: list[str]) -> np.ndarray:
        res = self._client.models.embed_content(model=self._model, contents=texts)
        vecs = np.array([e.values for e in res.embeddings], dtype="float32")
        return _l2_normalize(vecs)

    def embed_query(self, query: str) -> np.ndarray:
        res = self._client.models.embed_content(model=self._model, contents=query)
        vec = np.array(res.embeddings[0].values, dtype="float32")
        norm = np.linalg.norm(vec)
        return vec / norm if norm > 0 else vec


def _l2_normalize(matrix: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return matrix / norms


def create_embedder(provider: str, **kwargs: str) -> Embedder:
    """Factory to create the requested embedding backend."""
    if provider == "huggingface":
        return HuggingFaceEmbedder(model_name=kwargs.get("hf_model", "sentence-transformers/all-MiniLM-L6-v2"))
    if provider == "gemini":
        api_key = kwargs.get("gemini_api_key", "")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is required when EMBEDDING_PROVIDER='gemini'.")
        return GeminiEmbedder(api_key=api_key)
    return TfidfEmbedder()
