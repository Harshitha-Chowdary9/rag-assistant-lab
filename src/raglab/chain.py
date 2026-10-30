"""Milestone 5 - the RAG chain: retrieve, then answer from the documents.

You learn: how a RAG prompt is built (context + question + rules), why the
"answer only from the context" rule matters, and how retrieval and generation connect.

You write: wire retriever + prompt + chat model into one function that
answers questions about your documents and shows its sources.
"""

from __future__ import annotations

PROMPT_TEMPLATE = """You answer questions ONLY from the context below.
If the answer is not in the context, say "I don't know - that's not in my documents."
End your answer with a line "Source: <which document section you used>".

Context:
{context}

Question: {question}

Answer:"""


def answer(store, question: str) -> dict:
    """Answer a question from the documents in the vector store.

    TODO(milestone-5):
      1. from .store import search; chunks = search(store, question, k=3)
      2. context = "\\n\\n---\\n\\n".join(chunks)
      3. Fill PROMPT_TEMPLATE with context and question (use .format or an f-string).
      4. from .llm import ask; reply = ask(prompt)
      5. return {"answer": reply, "sources": chunks}
    Check: ask something whose answer only exists in docs/ (e.g. "What is
    the PR-AUC of message-risk-lab?") and something unrelated (e.g. "What is
    the capital of France?") - the second one must say it doesn't know.
    """
    raise NotImplementedError("Milestone 5: implement answer()")
