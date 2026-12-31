"""LLM backends for grounded answer generation (Ollama offline, Gemini, or Extractive)."""

from __future__ import annotations

from typing import Protocol

import requests

SYSTEM_PROMPT = """You are DocuMind, a strict enterprise legal & document intelligence assistant.
Rules:
1. Answer ONLY using the provided Context Excerpts below.
2. If the answer is not explicitly supported by the Context Excerpts, respond exactly with:
   "I could not find sufficient information in the uploaded documents to answer this question."
3. Cite your sources inline using [Source: <filename>, Page <page>] for every factual claim.
4. Be concise, accurate, and never speculate or invent information."""


class LLMBackend(Protocol):
    """Protocol for answer generation backends."""

    def generate(self, prompt: str) -> str: ...


class OllamaLLM:
    """Offline local LLM via Ollama REST API."""

    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2") -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate(self, prompt: str) -> str:
        resp = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "system": SYSTEM_PROMPT,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.1},
            },
            timeout=60,
        )
        resp.raise_for_status()
        return resp.json().get("response", "").strip()


class GeminiLLM:
    """Google Gemini LLM via google-genai SDK."""

    def __init__(self, api_key: str, model: str = "gemini-2.5-flash") -> None:
        from google import genai
        from google.genai import types

        self._client = genai.Client(api_key=api_key)
        self._model = model
        self._types = types

    def generate(self, prompt: str) -> str:
        res = self._client.models.generate_content(
            model=self._model,
            contents=prompt,
            config=self._types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.1,
            ),
        )
        return (res.text or "").strip()


class ExtractiveLLM:
    """Zero-hallucination offline extractive responder (no external LLM required)."""

    def generate(self, prompt: str) -> str:
        # Extract the context blocks directly from the formatted prompt
        marker = "Context Excerpts:\n"
        if marker not in prompt:
            return "I could not find sufficient information in the uploaded documents to answer this question."
        context_part = prompt.split(marker, 1)[1].split("\n\nQuestion:", 1)[0].strip()
        lines = [line.strip() for line in context_part.splitlines() if line.strip()]
        top_snippets = lines[:3]
        return (
            "Based strictly on the uploaded documents, here are the most relevant findings:\n\n"
            + "\n\n".join(f"- {snippet}" for snippet in top_snippets)
        )


def create_llm(provider: str, **kwargs: str) -> LLMBackend:
    """Factory to create the requested LLM backend."""
    if provider == "ollama":
        return OllamaLLM(
            base_url=kwargs.get("ollama_base_url", "http://localhost:11434"),
            model=kwargs.get("ollama_model", "llama3.2"),
        )
    if provider == "gemini":
        api_key = kwargs.get("gemini_api_key", "")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is required when LLM_PROVIDER='gemini'.")
        return GeminiLLM(api_key=api_key, model=kwargs.get("gemini_model", "gemini-2.5-flash"))
    return ExtractiveLLM()
