# Mini Search Engine

Indexes plain-text files in a folder and ranks query matches with a hand-written TF-IDF score.

## Features

- Inverted term index
- Case-insensitive tokenization
- Ranked CLI queries across `.txt` files

## Tech stack

Python 3.10+ standard library.

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py ./documents python search
```

Each result prints its numeric score followed by the matching filename. Only direct `.txt` files are indexed.
Queries with no indexed terms produce no result rows.

## How it works

The index maps tokens to per-document term frequencies. Query terms receive an inverse-document-frequency weight and matching documents are sorted by descending score.

## Project structure

```text
15-mini-search-engine/
├── main.py
└── tests/
    └── test_search.py
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add phrase queries and incremental indexing
- Support HTML/PDF text extraction

## License (MIT)

See [LICENSE](LICENSE).
