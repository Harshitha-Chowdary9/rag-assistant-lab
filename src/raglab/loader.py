"""Milestone 3 - load documents and split them into chunks.

You learn: why RAG splits documents (embedding models have input limits and
small chunks retrieve more precisely), and what chunk overlap is for.

You write: read the markdown/PDF files in docs/, split them into chunks of
about 500 characters with a little overlap, and return the chunks.
"""

from __future__ import annotations

from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parents[2] / "docs"


def load_documents() -> list[str]:
    """Read every .md and .pdf file in docs/ and return their texts.

    TODO(milestone-3):
      1. Loop over DOCS_DIR.glob('*.md') and read each file's text.
      2. For PDFs: use pypdf.PdfReader and join page.extract_text() results.
      3. Return a list of strings (one per document).
    """
    raise NotImplementedError("Milestone 3: implement load_documents()")


def split_into_chunks(texts: list[str], chunk_size: int = 500, overlap: int = 80) -> list[str]:
    """Split documents into overlapping character chunks.

    TODO(milestone-3):
      1. Import RecursiveCharacterTextSplitter from langchain_text_splitters.
      2. Create it with chunk_size=chunk_size, chunk_overlap=overlap.
      3. Use splitter.split_text(text) for each text and collect all chunks.
    Check: for the sample doc you should get a handful of chunks, each at
    most ~500 characters. Print len(chunks) and chunks[0] to see them.
    """
    raise NotImplementedError("Milestone 3: implement split_into_chunks()")
