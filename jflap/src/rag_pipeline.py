"""Core Retrieval-Augmented Generation (RAG) pipeline with citations and zero-hallucination guard."""

from __future__ import annotations

import time
from dataclasses import dataclass

from src.embeddings import Embedder, create_embedder
from src.ingest import DocumentChunk
from src.llm import LLMBackend, create_llm
from src.vectorstore import VectorStore

OUT_OF_SCOPE_MESSAGE = (
    "I could not find sufficient information in the uploaded documents to answer this question. "
    "Please verify that the relevant document has been uploaded or rephrase your query."
)


@dataclass(frozen=True)
class Citation:
    """Source citation for a retrieved document chunk."""

    source: str
    page: int
    score: float
    excerpt: str


@dataclass(frozen=True)
class RAGResponse:
    """Structured RAG response with answer, citations, and latency metrics."""

    answer: str
    citations: list[Citation]
    latency_ms: float
    grounded: bool


_OVERVIEW_PHRASES = (
    "what is this",
    "about this",
    "summarize",
    "summary",
    "overview",
    "table of contents",
    "topics",
    "what does this",
    "explain this",
)
_STOP_WORDS = {
    "the", "and", "for", "with", "that", "this", "from", "what", "when", "where",
    "which", "who", "whom", "whose", "why", "how", "are", "was", "were", "have",
    "has", "had", "does", "did", "can", "could", "would", "should", "about", "into",
    "your", "file", "files", "document", "documents", "page", "pages", "tell", "give",
}


class DocuMindPipeline:
    """Orchestrates document indexing, semantic/lexical retrieval, and grounded Q&A."""

    def __init__(
        self,
        embedding_provider: str = "local-tfidf",
        llm_provider: str = "extractive",
        top_k: int = 4,
        min_relevance_score: float = 0.05,
        **provider_kwargs: str,
    ) -> None:
        self.embedder: Embedder = create_embedder(embedding_provider, **provider_kwargs)
        self.llm: LLMBackend = create_llm(llm_provider, **provider_kwargs)
        self.vectorstore = VectorStore()
        self.top_k = top_k
        self.min_relevance_score = min_relevance_score
        self.chunks: list[DocumentChunk] = []

    def index_chunks(self, chunks: list[DocumentChunk]) -> int:
        """Build the vector index from ingested DocumentChunks."""
        self.chunks = list(chunks)
        if not self.chunks:
            self.vectorstore.build([], [])
            return 0
        texts = [c.text for c in self.chunks]
        embeddings = self.embedder.fit_documents(texts)
        self.vectorstore.build(self.chunks, embeddings)
        return len(self.chunks)

    def ask(
        self,
        question: str,
        chat_history: list[dict[str, str]] | None = None,
        max_history_turns: int = 5,
    ) -> RAGResponse:
        """Answer a natural language question strictly from indexed documents."""
        start = time.perf_counter()
        if not self.chunks:
            return RAGResponse(
                answer="No documents are indexed yet. Please upload at least one PDF, Word, or text document.",
                citations=[],
                latency_ms=(time.perf_counter() - start) * 1000,
                grounded=False,
            )

        # Include recent user turns to resolve follow-up pronouns in retrieval
        retrieval_query = self._contextualize_query(question, chat_history or [], max_history_turns)
        query_vec = self.embedder.embed_query(retrieval_query)
        results = self.vectorstore.search(query_vec, top_k=self.top_k)

        # Zero-hallucination guard: reject low-relevance / out-of-scope queries
        relevant = [(chunk, score) for chunk, score in results if score >= self.min_relevance_score]

        # Handle broad document-overview questions (e.g., "what is this file about?")
        q_lower = question.lower()
        if not relevant and any(phrase in q_lower for phrase in _OVERVIEW_PHRASES):
            relevant = [(chunk, 0.5) for chunk in self.chunks[: self.top_k]]

        # Fallback: direct keyword match in case TF-IDF stop-words/ngrams missed a short query
        if not relevant:
            relevant = self._keyword_fallback(question)

        if not relevant:
            return RAGResponse(
                answer=OUT_OF_SCOPE_MESSAGE,
                citations=[],
                latency_ms=(time.perf_counter() - start) * 1000,
                grounded=False,
            )

        prompt = self._build_prompt(question, relevant, chat_history or [], max_history_turns)
        answer = self.llm.generate(prompt)
        citations = [
            Citation(
                source=chunk.source,
                page=chunk.page,
                score=round(score, 3),
                excerpt=chunk.text[:280] + ("..." if len(chunk.text) > 280 else ""),
            )
            for chunk, score in relevant
        ]

        return RAGResponse(
            answer=answer,
            citations=citations,
            latency_ms=round((time.perf_counter() - start) * 1000, 1),
            grounded=True,
        )

    def _keyword_fallback(self, question: str) -> list[tuple[DocumentChunk, float]]:
        """Match meaningful query terms directly against chunks when vector score is low."""
        tokens = [
            t.strip("?.,!\"'()[]{}:;")
            for t in question.lower().split()
        ]
        terms = [t for t in tokens if len(t) >= 3 and t not in _STOP_WORDS]
        if not terms:
            return []

        scored: list[tuple[DocumentChunk, float]] = []
        for chunk in self.chunks:
            text_lower = chunk.text.lower()
            hits = sum(1 for term in terms if term in text_lower)
            if hits > 0:
                scored.append((chunk, round(hits / len(terms), 3)))
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[: self.top_k]

    @staticmethod
    def _contextualize_query(
        question: str,
        chat_history: list[dict[str, str]],
        max_turns: int,
    ) -> str:
        recent_users = [
            m["content"] for m in chat_history[-(max_turns * 2):] if m.get("role") == "user"
        ]
        if not recent_users or len(question.split()) > 8:
            return question
        return f"{recent_users[-1]} {question}"

    @staticmethod
    def _build_prompt(
        question: str,
        relevant: list[tuple[DocumentChunk, float]],
        chat_history: list[dict[str, str]],
        max_turns: int,
    ) -> str:
        history_lines = []
        for msg in chat_history[-(max_turns * 2):]:
            role = "User" if msg.get("role") == "user" else "Assistant"
            history_lines.append(f"{role}: {msg.get('content', '')}")
        history_block = "\n".join(history_lines) if history_lines else "None"

        context_blocks = [
            f"[Source: {chunk.source}, Page {chunk.page}] {chunk.text}"
            for chunk, _ in relevant
        ]
        context_str = "\n".join(context_blocks)

        return (
            f"Conversation History:\n{history_block}\n\n"
            f"Context Excerpts:\n{context_str}\n\n"
            f"Question: {question}\n\n"
            "Answer:"
        )
