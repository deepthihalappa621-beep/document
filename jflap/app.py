"""DocuMind — Enterprise Retrieval-Augmented Document Intelligence Assistant."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.config import settings
from src.ingest import DocumentChunk, ingest_file
from src.rag_pipeline import DocuMindPipeline

st.set_page_config(
    page_title="DocuMind | Enterprise Document Intelligence",
    page_icon=":material/balance:",
    layout="wide",
    initial_sidebar_state="expanded",
)


def init_session_state() -> None:
    """Initialize Streamlit session state keys and pre-load knowledge base once."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "chunks" not in st.session_state:
        st.session_state.chunks = []
    if "doc_stats" not in st.session_state:
        st.session_state.doc_stats = {}
    if "pipeline" not in st.session_state:
        st.session_state.pipeline = None
    if "pipeline_config" not in st.session_state:
        st.session_state.pipeline_config = None
    if not st.session_state.chunks:
        load_sample_corpus()


def load_sample_corpus() -> None:
    """Load and index all documents from sample_docs/ for instant Q&A."""
    sample_dir = Path("sample_docs")
    if not sample_dir.exists():
        return
    all_chunks: list[DocumentChunk] = []
    stats: dict[str, int] = {}
    for path in sorted(sample_dir.iterdir()):
        if path.suffix.lower() in {".pdf", ".docx", ".txt", ".md"}:
            file_chunks = ingest_file(
                path,
                chunk_size=settings.chunk_size,
                overlap=settings.chunk_overlap,
            )
            all_chunks.extend(file_chunks)
            stats[path.name] = len(file_chunks)
    if all_chunks:
        st.session_state.chunks = all_chunks
        st.session_state.doc_stats = stats
        st.session_state.pipeline = build_pipeline(
            settings.llm_provider,
            settings.embedding_provider,
            settings.gemini_api_key,
            settings.ollama_model,
        )


def build_pipeline(llm_provider: str, emb_provider: str, api_key: str, ollama_model: str) -> DocuMindPipeline:
    """Create and index the RAG pipeline with the selected providers."""
    if (llm_provider == "gemini" or emb_provider == "gemini") and not api_key.strip():
        st.warning(
            "No Gemini API key provided — falling back to offline **extractive** + **local-tfidf** mode.",
            icon=":material/key:",
        )
        if llm_provider == "gemini":
            llm_provider = "extractive"
        if emb_provider == "gemini":
            emb_provider = "local-tfidf"

    pipeline = DocuMindPipeline(
        embedding_provider=emb_provider,
        llm_provider=llm_provider,
        top_k=settings.top_k,
        min_relevance_score=settings.min_relevance_score,
        gemini_api_key=api_key,
        ollama_base_url=settings.ollama_base_url,
        ollama_model=ollama_model,
        hf_model=settings.hf_embedding_model,
    )
    if st.session_state.chunks:
        pipeline.index_chunks(st.session_state.chunks)
    return pipeline


def render_sidebar() -> tuple[str, str, str, str]:
    """Render sidebar controls for document ingestion and privacy/model settings."""
    with st.sidebar:
        st.markdown("### :material/shield_lock: Privacy & model settings")
        mode = st.segmented_control(
            "Deployment mode",
            options=["Offline (Private)", "Gemini Cloud"],
            default="Offline (Private)",
        )

        if mode == "Gemini Cloud":
            llm_provider = "gemini"
            emb_provider = st.selectbox(
                "Embedding backend",
                ["local-tfidf", "gemini", "huggingface"],
                index=0,
            )
            api_key = st.text_input(
                "Gemini API key",
                value=settings.gemini_api_key,
                type="password",
                placeholder="Paste GEMINI_API_KEY...",
            )
            if not api_key.strip():
                st.caption("Paste a Gemini API key above, or switch to **Offline (Private)** mode.")
            ollama_model = settings.ollama_model
        else:
            llm_provider = st.selectbox(
                "Offline LLM backend",
                ["extractive", "ollama"],
                index=0,
                help="'extractive' requires zero external models; 'ollama' uses your local Ollama server.",
            )
            emb_provider = st.selectbox(
                "Offline embedding backend",
                ["local-tfidf", "huggingface"],
                index=0,
            )
            api_key = ""
            ollama_model = (
                st.text_input("Ollama model", value=settings.ollama_model)
                if llm_provider == "ollama"
                else settings.ollama_model
            )

        st.divider()
        st.markdown("### :material/upload_file: Document ingestion")
        uploaded_files = st.file_uploader(
            "Upload PDF, Word (.docx), or TXT files",
            type=["pdf", "docx", "txt", "md"],
            accept_multiple_files=True,
        )

        col1, col2 = st.columns(2)
        with col1:
            index_clicked = st.button(
                "Index files",
                icon=":material/bolt:",
                type="primary",
                width="stretch",
                disabled=not uploaded_files,
            )
        with col2:
            sample_clicked = st.button(
                "Load sample",
                icon=":material/description:",
                width="stretch",
            )

        if index_clicked and uploaded_files:
            all_chunks: list[DocumentChunk] = []
            stats: dict[str, int] = {}
            with st.spinner("Extracting pages and building vector index..."):
                for file in uploaded_files:
                    file_chunks = ingest_file(
                        file.getvalue(),
                        filename=file.name,
                        chunk_size=settings.chunk_size,
                        overlap=settings.chunk_overlap,
                    )
                    all_chunks.extend(file_chunks)
                    stats[file.name] = len(file_chunks)
            st.session_state.chunks = all_chunks
            st.session_state.doc_stats = stats
            if not all_chunks:
                st.warning(
                    "No selectable text could be extracted from the uploaded file(s). "
                    "If this is a scanned/image-only PDF, please run OCR first or upload a text-based PDF/DOCX.",
                    icon=":material/warning:",
                )
            else:
                st.session_state.pipeline = build_pipeline(llm_provider, emb_provider, api_key, ollama_model)
                st.success(f"Indexed {len(all_chunks)} chunks across {len(stats)} document(s).")

        if sample_clicked:
            load_sample_corpus()
            if st.session_state.chunks:
                st.success(f"Loaded {len(st.session_state.chunks)} chunks from sample_docs/.")
            else:
                st.warning("No supported documents found in sample_docs/.")

        if st.session_state.doc_stats:
            st.divider()
            st.markdown("### :material/folder_open: Indexed corpus")
            for name, count in st.session_state.doc_stats.items():
                st.caption(f"• **{name}** — {count} chunks")

            if st.button("Clear conversation", icon=":material/delete_sweep:", width="stretch"):
                st.session_state.messages = []
                st.rerun()

    return llm_provider, emb_provider, api_key, ollama_model


def render_header() -> None:
    """Render top banner and live corpus KPIs."""
    st.markdown("# :material/balance: DocuMind")
    st.caption(
        "Enterprise Retrieval-Augmented Document Intelligence — strict document grounding, "
        "page-level citations, and offline privacy."
    )

    with st.container(horizontal=True):
        st.metric("Indexed documents", len(st.session_state.doc_stats))
        st.metric("Searchable chunks", len(st.session_state.chunks))
        st.metric("Conversation turns", len(st.session_state.messages) // 2)


def main() -> None:
    init_session_state()
    llm_provider, emb_provider, api_key, ollama_model = render_sidebar()
    render_header()
    st.divider()

    if not st.session_state.chunks:
        st.info(
            "Upload one or more PDF, Word (.docx), or text documents in the sidebar — "
            "or click **Load sample** to test DocuMind immediately.",
            title="Ready for document ingestion",
            icon=":material/info:",
        )

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("citations"):
                with st.expander(f"View {len(msg['citations'])} source citation(s)", icon=":material/menu_book:"):
                    for idx, cit in enumerate(msg["citations"], start=1):
                        with st.container(border=True):
                            st.markdown(
                                f"**{idx}. {cit['source']}** — Page {cit['page']} "
                                f"*(relevance: {cit['score']:.2f})*"
                            )
                            st.caption(cit["excerpt"])

    if prompt := st.chat_input("Ask a question strictly grounded in your uploaded documents..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        current_config = (llm_provider, emb_provider, api_key, ollama_model)
        if st.session_state.pipeline is None or st.session_state.pipeline_config != current_config:
            st.session_state.pipeline = build_pipeline(llm_provider, emb_provider, api_key, ollama_model)
            st.session_state.pipeline_config = current_config

        with st.chat_message("assistant"):
            with st.spinner("Searching documents and verifying citations..."):
                try:
                    response = st.session_state.pipeline.ask(
                        prompt,
                        chat_history=st.session_state.messages[:-1],
                        max_history_turns=settings.max_history_turns,
                    )
                except Exception as exc:
                    st.warning(
                        f"Cloud LLM request failed ({exc}). Falling back to offline extractive answer.",
                        icon=":material/warning:",
                    )
                    fallback = build_pipeline("extractive", "local-tfidf", "", ollama_model)
                    response = fallback.ask(
                        prompt,
                        chat_history=st.session_state.messages[:-1],
                        max_history_turns=settings.max_history_turns,
                    )
            st.markdown(response.answer)
            st.caption(
                f"Latency: {response.latency_ms:.0f} ms | "
                f"Grounded: {'Yes' if response.grounded else 'Out-of-scope guard triggered'}"
            )

            citation_dicts = [
                {
                    "source": c.source,
                    "page": c.page,
                    "score": c.score,
                    "excerpt": c.excerpt,
                }
                for c in response.citations
            ]
            if citation_dicts:
                with st.expander(f"View {len(citation_dicts)} source citation(s)", icon=":material/menu_book:"):
                    for idx, cit in enumerate(citation_dicts, start=1):
                        with st.container(border=True):
                            st.markdown(
                                f"**{idx}. {cit['source']}** — Page {cit['page']} "
                                f"*(relevance: {cit['score']:.2f})*"
                            )
                            st.caption(cit["excerpt"])

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response.answer,
                "citations": citation_dicts,
            }
        )


if __name__ == "__main__":
    main()
