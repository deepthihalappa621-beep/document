"""Tests for document ingestion and chunking."""

from pathlib import Path

import pytest

from src.ingest import chunk_text, ingest_file


def test_chunk_text_splits_with_overlap() -> None:
    text = " ".join(f"word{i}" for i in range(300))
    chunks = chunk_text(text, chunk_size=200, overlap=40)
    assert len(chunks) > 1
    assert all(len(c) <= 200 for c in chunks)


def test_ingest_sample_txt() -> None:
    sample = Path("sample_docs/sample_nda_policy.txt")
    chunks = ingest_file(sample)
    assert len(chunks) >= 1
    assert chunks[0].source == "sample_nda_policy.txt"
    assert chunks[0].page == 1


def test_ingest_unsupported_extension_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported file type"):
        ingest_file(b"data", filename="archive.zip")
