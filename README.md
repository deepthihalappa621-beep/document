DocuMind: Retrieval-Augmented Document Intelligence Assistant

DocuMind is an enterprise-grade Retrieval-Augmented Generation (RAG) assistant designed for Enterprise, Legal, and Education environments. Built with LangChain, FAISS, and Large Language Models (LLMs), DocuMind enables users to upload complex documents (contracts, policies, research papers, manuals) and obtain accurate, context-grounded answers complete with verifiable source citations.

Key Features

Retrieval-Augmented Generation (RAG): Grounds every LLM response strictly in your uploaded knowledge base, drastically reducing hallucinations and ensuring factual accuracy.

High-Speed Semantic Search (FAISS): Converts document chunks into dense vector embeddings and indexes them in FAISS for sub-second similarity retrieval across large document collections.

Domain-Tailored Workflows:

Enterprise: Instant Q&A over SOPs, HR policies, compliance guidelines, and technical documentation.

Legal: Clause extraction, contract comparison, obligation tracking, and risk summarization with exact page/section citations.

Education: Interactive study companion for textbooks, lecture notes, and academic research papers with concept explanations and Q&A.

LangChain Orchestration: Modular ingestion, recursive text chunking, prompt templating, and conversational memory chains.

Citation-Backed Responses: Displays source document names, page numbers, and retrieved text snippets alongside every generated answer for complete auditability.

Architecture Overview
Document Ingestion: Loads .pdf, .docx, and .txt files and splits them into overlapping semantic chunks.Embedding & Indexing: Generates vector embeddings and stores them locally in a FAISS vector index.Context Retrieval: Queries the FAISS index using semantic similarity (and optional MMR/reranking) to fetch top-$k$ relevant passages.Grounded Generation: Feeds the retrieved context and user query into an LLM via LangChain to produce a cited, domain-appropriate response.Project StructureDocuMind/
├── data/
│   └── documents/            # Uploaded PDF, DOCX, and TXT files
├── vectorstore/
│   └── faiss_index/          # Persisted FAISS vector index and metadata
├── src/
│   ├── ingest.py             # Document loading, chunking, and FAISS indexing
│   ├── retriever.py          # Semantic search and context retrieval logic
│   ├── rag_chain.py          # LangChain prompt templates and LLM QA chain
│   └── utils.py              # Citation formatting and helper utilities
├── app/
│   └── app.py                # Interactive Streamlit chat & document viewer UI
├── .env.example              # Environment variable template (API keys)
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt


Configure environment variables:
Copy .env.example to .env and add your LLM and embedding provider credentials:

OPENAI_API_KEY=your_api_key_here
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini


Usage

1. Ingest Documents into FAISS

Place your PDFs or text files inside data/documents/ and build the vector store:

python src/ingest.py


2. Launch the Interactive Assistant

streamlit run app/app.py


Example Use Cases

Legal Review: "Summarize all termination clauses and notice periods across the uploaded vendor agreements."

Enterprise Onboarding: "What is our company's data retention policy for customer records?"

Academic Research: "Compare the methodologies and key findings of the three uploaded papers on transformer efficiency."

Tech Stack

Orchestration: LangChain

Vector Database: FAISS (Facebook AI Similarity Search)

Models: Large Language Models (OpenAI / HuggingFace / Ollama compatible) & Dense Embeddings

Document Parsers: PyPDF, python-docx

Frontend UI: Streamlit

License

This project is intended for educational, research, and prototype demonstration purposes.
Installation & SetupClone the repository:git clone https://github.com/your-username/DocuMind.git
cd DocuMind
Create a virtual environment and install dependencies:
