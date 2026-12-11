"""Tests for tokenization, indexing, and ranked search."""

from main import SearchIndex, tokenize


def test_tokenize_is_case_insensitive():
    """Tokens contain lowercase alphanumeric terms."""
    assert tokenize("Python, Search!") == ["python", "search"]


def test_search_ranks_matching_documents_and_replaces():
    """Repeated terms improve ranking and replacing updates postings."""
    index = SearchIndex()
    index.add("a.txt", "python python search")
    index.add("b.txt", "search engine")
    assert index.search("python")[0][0] == "a.txt"
    index.add("a.txt", "engine only")
    assert index.search("python") == []
