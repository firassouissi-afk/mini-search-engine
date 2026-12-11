"""Rank text documents with a simple TF-IDF inverted index."""

from __future__ import annotations

import argparse
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    """Return lowercase alphanumeric tokens."""
    return TOKEN_PATTERN.findall(text.lower())


class SearchIndex:
    """In-memory inverted index with TF-IDF query scoring."""

    def __init__(self) -> None:
        self.documents: dict[str, Counter[str]] = {}
        self.postings: dict[str, set[str]] = defaultdict(set)

    def add(self, name: str, text: str) -> None:
        """Add or replace a named document."""
        terms = Counter(tokenize(text))
        if name in self.documents:
            for term in self.documents[name]:
                self.postings[term].discard(name)
        self.documents[name] = terms
        for term in terms:
            self.postings[term].add(name)

    def search(self, query: str) -> list[tuple[str, float]]:
        """Return matching document names and descending TF-IDF scores."""
        scores: Counter[str] = Counter()
        token_list = tokenize(query)
        total_documents = max(1, len(self.documents))
        for term in token_list:
            matching = self.postings.get(term, set())
            inverse_frequency = math.log((total_documents + 1) / (len(matching) + 1)) + 1
            for name in matching:
                scores[name] += self.documents[name][term] * inverse_frequency
        return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def index_folder(folder: Path) -> SearchIndex:
    """Index all UTF-8 `.txt` files directly inside a folder."""
    if not folder.is_dir():
        raise ValueError(f"Not a directory: {folder}")
    index = SearchIndex()
    for path in sorted(folder.glob("*.txt")):
        index.add(path.name, path.read_text(encoding="utf-8", errors="replace"))
    return index


def main() -> None:
    """Run an interactive one-query search."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("query", nargs="+")
    args = parser.parse_args()
    try:
        for name, score in index_folder(args.folder).search(" ".join(args.query)):
            print(f"{score:.3f}\t{name}")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
