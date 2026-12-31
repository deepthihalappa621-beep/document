"""Document ingestion and page-aware chunking for PDF, DOCX, and TXT files."""

from __future__ import annotations

import io
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO

from docx import Document as DocxDocument
from pypdf import PdfReader


@dataclass(frozen=True)
class DocumentChunk:
    """A text chunk with source document and page metadata."""

    chunk_id: str
    text: str
    source: str
    page: int


def chunk_text(text: str, chunk_size: int = 900, overlap: int = 150) -> list[str]:
    """Split text into overlapping character chunks at word boundaries."""
    cleaned = " ".join(text.split())
    if not cleaned:
        return []
    if len(cleaned) <= chunk_size:
        return [cleaned]

    chunks: list[str] = []
    start = 0
    step = max(1, chunk_size - overlap)
    while start < len(cleaned):
        end = min(len(cleaned), start + chunk_size)
        if end < len(cleaned):
            space_idx = cleaned.rfind(" ", start, end)
            if space_idx > start + chunk_size // 2:
                end = space_idx
        piece = cleaned[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(cleaned):
            break
        start += step
    return chunks


def load_pdf_pages(file_obj: BinaryIO, filename: str) -> list[tuple[int, str]]:
    """Extract (page_number, text) pairs from a PDF stream."""
    raw_bytes = file_obj.read()
    reader = PdfReader(io.BytesIO(raw_bytes))
    pages: list[tuple[int, str]] = []
    for idx, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text:
            pages.append((idx, text))

    if not pages:
        try:
            import fitz  # type: ignore

            doc = fitz.open(stream=raw_bytes, filetype="pdf")
            for idx, page in enumerate(doc, start=1):
                text = page.get_text("text").strip()
                if text:
                    pages.append((idx, text))
        except Exception:
            pass
    return pages


def load_docx_pages(file_obj: BinaryIO, filename: str) -> list[tuple[int, str]]:
    """Extract text from a Word (.docx) document as logical sections."""
    doc = DocxDocument(file_obj)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    if not paragraphs:
        return []

    # Group roughly every ~2500 chars into logical page numbers for citation
    pages: list[tuple[int, str]] = []
    buffer: list[str] = []
    char_count = 0
    page_num = 1
    for para in paragraphs:
        buffer.append(para)
        char_count += len(para)
        if char_count >= 2500:
            pages.append((page_num, "\n".join(buffer)))
            buffer, char_count = [], 0
            page_num += 1
    if buffer:
        pages.append((page_num, "\n".join(buffer)))
    return pages


def load_txt_pages(file_obj: BinaryIO, filename: str) -> list[tuple[int, str]]:
    """Extract text from a plain text or markdown file, respecting page markers if present."""
    raw = file_obj.read()
    text = raw.decode("utf-8", errors="replace") if isinstance(raw, bytes) else str(raw)
    text = text.strip()
    if not text:
        return []
    if "\n<!-- PAGE:" in text:
        pages: list[tuple[int, str]] = []
        for idx, section in enumerate(text.split("\n<!-- PAGE:"), start=1):
            cleaned = section.strip()
            if cleaned:
                pages.append((idx, cleaned))
        return pages
    return [(1, text)]


def ingest_file(
    file_obj: BinaryIO | bytes | Path | str,
    filename: str | None = None,
    chunk_size: int = 900,
    overlap: int = 150,
) -> list[DocumentChunk]:
    """Load a PDF, DOCX, or TXT file and return page-tagged DocumentChunks."""
    if isinstance(file_obj, (str, Path)):
        path = Path(file_obj)
        filename = filename or path.name
        with path.open("rb") as f:
            return ingest_file(f, filename=filename, chunk_size=chunk_size, overlap=overlap)

    if isinstance(file_obj, bytes):
        file_obj = io.BytesIO(file_obj)

    name = filename or "uploaded_document"
    ext = Path(name).suffix.lower()

    if ext == ".pdf":
        pages = load_pdf_pages(file_obj, name)
    elif ext in {".docx", ".doc"}:
        pages = load_docx_pages(file_obj, name)
    elif ext in {".txt", ".md"}:
        pages = load_txt_pages(file_obj, name)
    else:
        raise ValueError(f"Unsupported file type '{ext}'. Supported: .pdf, .docx, .txt, .md")

    chunks: list[DocumentChunk] = []
    for page_num, page_text in pages:
        for idx, piece in enumerate(chunk_text(page_text, chunk_size=chunk_size, overlap=overlap)):
            chunks.append(
                DocumentChunk(
                    chunk_id=f"{name}:p{page_num}:c{idx}",
                    text=piece,
                    source=name,
                    page=page_num,
                )
            )
    return chunks
