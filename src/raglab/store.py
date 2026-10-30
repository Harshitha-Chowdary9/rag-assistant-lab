"""Milestone 4 - embeddings and the vector store.

You learn: what an embedding is (you used them in message-risk-lab!), what a
vector store does, and what "similarity search" returns.

You write: embed the chunks with a local sentence-transformers model and
store them in Chroma, then run your first semantic search.
"""

from __future__ import annotations

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def get_embeddings():
    """Create the local embedding model (no API key needed, runs on CPU).

    TODO(milestone-4):
      1. Import HuggingFaceEmbeddings from langchain_huggingface.
      2. Return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL).
    Note: the first run downloads ~90 MB of model weights. That is normal.
    """
    raise NotImplementedError("Milestone 4: implement get_embeddings()")


def build_vector_store(chunks: list[str]):
    """Embed chunks and store them in a persistent Chroma database.

    TODO(milestone-4):
      1. Import Chroma from langchain_chroma.
      2. settings = config.load_settings() to find chroma_dir.
      3. Return Chroma.from_texts(chunks, embedding=get_embeddings(),
         persist_directory=settings["chroma_dir"]).
    """
    raise NotImplementedError("Milestone 4: implement build_vector_store()")


def search(store, question: str, k: int = 3) -> list[str]:
    """Return the k chunks most similar to the question.

    TODO(milestone-4):
      1. docs = store.similarity_search(question, k=k)
      2. return [d.page_content for d in docs]
    Check: search(store, 'which project used bootstrap confidence intervals?')
    should return the chunk about message-risk-lab or ab-engagement-lab -
    even though the document never says the word 'confidence intervals'
    next to 'bootstrap'. That is semantic search working.
    """
    raise NotImplementedError("Milestone 4: implement search()")
