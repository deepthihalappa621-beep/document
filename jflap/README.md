# DocuMind — Enterprise Retrieval-Augmented Document Intelligence

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-1E3A8A?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Container-Docker-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](LICENSE)

> **Enterprise RAG assistant** for legal teams, compliance officers, and researchers — delivering **sub-5s** grounded answers with **page-level citations**, **zero-hallucination out-of-scope guards**, and **100% offline privacy** support.

---

## Business Problem

Mid-sized law firms and enterprises hold hundreds of thousands of pages of contracts, case files, and internal policies locked inside PDFs and Word documents. Manual search consumes up to **40% of billable hours**, while generic chatbots risk **hallucinations** and **data leakage**.

**DocuMind** solves this by indexing uploaded documents into a local or cloud vector store and answering natural language questions **strictly** from verified document excerpts.

## Key Capabilities

| Feature | Description |
| :--- | :--- |
| **Multi-Format Ingestion** | Handles large PDFs (100+ pages), Word (`.docx`), and text/markdown files simultaneously. |
| **Page-Level Citations** | Every answer returns exact `document_name`, `page_number`, relevance score, and source excerpt. |
| **Zero-Hallucination Guard** | Rejects out-of-scope queries when retrieval similarity falls below `MIN_RELEVANCE_SCORE`. |
| **Conversational Memory** | Maintains multi-turn context to resolve follow-up questions accurately. |
| **Offline & Privacy-First** | Runs 100% locally via TF-IDF / HuggingFace + Ollama / Extractive mode, or via Gemini API. |
| **Cloud & Container Ready** | Includes `Dockerfile`, `docker-compose.yml`, and AWS EC2 + S3 + Lambda deployment templates. |

---

## Architecture

```mermaid
flowchart LR
    A[PDF / DOCX / TXT] --> B[Page-Aware Chunker]
    B --> C[Embeddings: TF-IDF / HF / Gemini]
    C --> D[(Vector Index: FAISS / NumPy)]
    Q[User Question + History] --> C
    D -->|Top-K Chunks| G{Relevance >= Threshold?}
    G -->|No| R[Out-of-Scope Refusal]
    G -->|Yes| L[LLM: Ollama / Gemini / Extractive]
    L --> O[Grounded Answer + Page Citations]
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for detailed design and latency notes.

---

## Project Structure

```text
documind/
├── .github/workflows/ci.yml      # Automated pytest + lint CI
├── .streamlit/config.toml        # Enterprise UI theme
├── deploy/aws/                   # EC2 free-tier setup & S3 Lambda handler
├── docs/ARCHITECTURE.md          # System architecture & privacy design
├── sample_docs/                  # Sample NDA & policy document for instant demo
├── src/
│   ├── config.py                 # Environment & tuning parameters
│   ├── ingest.py                 # PDF, DOCX, TXT loader & chunker
│   ├── embeddings.py             # Offline TF-IDF, HuggingFace, & Gemini embedders
│   ├── vectorstore.py            # FAISS / NumPy cosine similarity index
│   ├── llm.py                    # Ollama (offline), Gemini, & Extractive backends
│   └── rag_pipeline.py           # Conversational RAG + zero-hallucination guard
├── tests/                        # Offline unit tests
├── app.py                        # Streamlit conversational UI
├── Dockerfile & docker-compose.yml
└── requirements.txt
```

---

## Quickstart

### 1. Local Python Setup

```bash
git clone https://github.com/<your-username>/documind.git
cd documind
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

Click **Load sample** in the sidebar to test immediately with `sample_docs/sample_nda_policy.txt`, or upload your own PDFs and Word documents.

### 2. Docker

```bash
cp .env.example .env
docker compose up --build
```

Open `http://localhost:8501`.

### 3. Run Tests

```bash
pytest -v
```

---

## AWS Deployment (EC2 Free Tier + S3 + Lambda)

1. Provision an **Ubuntu EC2 `t2.micro` / `t3.micro`** instance and run `bash deploy/aws/ec2_setup.sh`.
2. Configure an **S3 bucket** trigger to invoke `deploy/aws/lambda_handler.py` for asynchronous document chunking on upload.

---

## Performance Targets

- **Answer Latency:** `< 5 seconds` (local TF-IDF + FAISS retrieval runs in `< 100 ms`).
- **Retrieval Accuracy:** `> 90%` with overlapping page-aware chunks (`900` chars, `150` overlap).
- **Hallucination Rate:** `0%` on out-of-scope questions via strict similarity thresholding and system instructions.
