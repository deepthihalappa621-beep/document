# DocuMind Architecture

## 1. Ingestion & Chunking (`src/ingest.py`)
- **PDFs** are parsed page-by-page using `pypdf` so every `DocumentChunk` preserves its exact `source` filename and `page` number.
- **Word (`.docx`)** files are parsed via `python-docx` and grouped into logical page sections.
- **Chunking** uses word-boundary-aware sliding windows (`CHUNK_SIZE=900`, `CHUNK_OVERLAP=150`) to prevent splitting legal clauses mid-sentence.

## 2. Embeddings & Vector Search (`src/embeddings.py`, `src/vectorstore.py`)
- **Offline Zero-Download Mode (`local-tfidf`)**: Uses L2-normalized bigram TF-IDF vectors for instant startup and air-gapped privacy.
- **Semantic Local Mode (`huggingface`)**: Uses `sentence-transformers/all-MiniLM-L6-v2`.
- **Cloud Mode (`gemini`)**: Uses `gemini-embedding-001` via `google-genai`.
- **Vector Index**: Uses `FAISS (IndexFlatIP)` when `faiss-cpu` is installed, with an automatic NumPy inner-product fallback.

## 3. Grounded Generation & Zero-Hallucination Guard (`src/rag_pipeline.py`, `src/llm.py`)
- Before calling any LLM, retrieved chunks are filtered by `MIN_RELEVANCE_SCORE`.
- If no chunk meets the threshold, DocuMind immediately returns a deterministic out-of-scope refusal without invoking the LLM.
- Conversational history is used to contextualize short follow-up questions across turns.
