"""Tests for the RAG pipeline, citations, and zero-hallucination guard."""

from pathlib import Path

from src.ingest import ingest_file
from src.rag_pipeline import OUT_OF_SCOPE_MESSAGE, DocuMindPipeline


def test_rag_grounded_answer_with_citations() -> None:
    pipeline = DocuMindPipeline(embedding_provider="local-tfidf", llm_provider="extractive")
    chunks = ingest_file(Path("sample_docs/sample_nda_policy.txt"))
    count = pipeline.index_chunks(chunks)
    assert count >= 1

    res = pipeline.ask("How many days to return or destroy Confidential Information?")
    assert res.grounded is True
    assert len(res.citations) >= 1
    assert res.citations[0].source == "sample_nda_policy.txt"
    assert res.citations[0].page == 1
    assert "thirty (30)" in res.answer or "30" in res.answer


def test_rag_out_of_scope_zero_hallucination() -> None:
    pipeline = DocuMindPipeline(embedding_provider="local-tfidf", llm_provider="extractive")
    chunks = ingest_file(Path("sample_docs/sample_nda_policy.txt"))
    pipeline.index_chunks(chunks)

    res = pipeline.ask("What is the recipe for chocolate chip cookies?")
    assert res.grounded is False
    assert res.citations == []
    assert res.answer == OUT_OF_SCOPE_MESSAGE


def test_rag_empty_index_prompt() -> None:
    pipeline = DocuMindPipeline()
    res = pipeline.ask("What is the governing law?")
    assert res.grounded is False
    assert "No documents are indexed" in res.answer


def test_rag_project_expo_jira_report_qa() -> None:
    pipeline = DocuMindPipeline(embedding_provider="local-tfidf", llm_provider="extractive")
    chunks = ingest_file(Path("sample_docs/project_expo_jira_report.md"))
    count = pipeline.index_chunks(chunks)
    assert count >= 3

    for query, expected_term in [
        ("what is this file about?", "Visvesvaraya"),
        ("Who submitted the Project Expo report and what is the USN?", "4RA24CSO28"),
        ("What are the system requirements for Jira Cloud?", "Jira Cloud"),
        ("How do you create a Scrum project and sprint board in Jira?", "Scrum"),
        ("What are the advantages and limitations of Jira?", "Advantages"),
    ]:
        res = pipeline.ask(query)
        assert res.grounded is True
        assert res.citations[0].source == "project_expo_jira_report.md"
        assert expected_term.lower() in res.answer.lower()


def test_rag_tour_ai_presentation_qa() -> None:
    pipeline = DocuMindPipeline(embedding_provider="local-tfidf", llm_provider="extractive")
    chunks = ingest_file(Path("sample_docs/tour_ai_trip_planner_presentation.md"))
    count = pipeline.index_chunks(chunks)
    assert count >= 20

    for query, expected_term in [
        ("Who is the guide for Tour AI Trip Planner?", "Kusuma"),
        ("What are the hardware requirements for Tour AI?", "4 GB RAM"),
        ("What are the advantages of Tour AI?", "Google OAuth"),
        ("What is the conclusion of TOURAI 2050?", "TOURAI 2050"),
    ]:
        res = pipeline.ask(query)
        assert res.grounded is True
        assert res.citations[0].source == "tour_ai_trip_planner_presentation.md"
        assert expected_term.lower() in res.answer.lower()
