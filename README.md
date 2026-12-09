# rag-assistant-lab

A guided, build-it-yourself learning project: a small **RAG (Retrieval-Augmented
Generation) assistant** that answers questions about my own project documents.

This repo is a **scaffold and a plan, not a finished solution**. The structure,
tests, CI and an environment-check script are already here; the actual RAG code
is a set of skeleton modules with TODOs that I fill in milestone by milestone.
Built step by step to learn the junior AI developer stack hands-on: Python,
the Gemini API, LangChain, embeddings, vector stores, Git, tests and docs.
(Scaffold and guidance created with an AI assistant; every milestone is
written, run and explained by me - see STUDY_GUIDE.md.)

## What it will do when finished

Load documents from `docs/`, split them into chunks, embed them with a local
sentence-transformers model, store them in a local Chroma vector database, and
answer questions by retrieving the relevant chunks and asking a Gemini model to
answer **only from those chunks** (with sources). A tiny fixed-question
evaluation checks that it actually works.

## The stack (and why)

| Piece | Choice | Why |
| --- | --- | --- |
| LLM | Google Gemini (`gemini-3.8-flash`) via the official `google-genai` SDK | free tier, one API key, no billing setup |
| Framework | LangChain (loading, splitting, vector store) + `google-genai` for chat | standard junior-role toolchain for RAG |
| Embeddings | `all-MiniLM-L6-v2` (sentence-transformers) | local, free, no key; I already used it in message-risk-lab |
| Vector store | ChromaDB | runs locally, persists to disk, zero infra |
| Tests/CI | pytest + GitHub Actions | green from day one, before any RAG code exists |

## Milestones (the build plan)

Each milestone is small, has a concrete "how to check it works", and maps to
one skeleton module in `src/raglab/`. Work in order; each one builds on the last.

1. **Setup & config** *(one sitting, ~1 hour)* - create a Python venv,
   `pip install -r requirements.txt`, get a free key at
   https://aistudio.google.com/apikey, copy `.env.example` to `.env`, then
   implement `config.load_settings()`.
   **Check:** `PYTHONPATH=src python -m raglab.doctor` prints all green,
   including a live Gemini reply.
2. **First LLM call** - implement `llm.get_chat_model()` and `llm.ask()`.
   **Check:** ask "What is LangChain in one sentence?" from the command line
   and get a sensible answer.
3. **Load & chunk documents** - implement `loader.load_documents()` and
   `loader.split_into_chunks()`.
   **Check:** print the chunk count and first chunk for the sample doc;
   every chunk is at most ~500 characters.
4. **Embeddings & vector store** - implement `store.get_embeddings()`,
   `store.build_vector_store()` and `store.search()`.
   **Check:** a semantic search for "which project used bootstrap confidence
   intervals?" returns the right chunk even though the wording differs.
5. **The RAG chain** - implement `chain.answer()`: retrieve 3 chunks, build
   the "answer only from this context" prompt, call the model, return answer
   plus sources.
   **Check:** it answers a question from the docs *with a source line*, and
   refuses a question the docs can't answer ("What is the capital of France?").
6. **Tiny evaluation** - implement `evaluate.evaluate()` over five fixed
   questions and print a scoreboard.
   **Check:** run it, get a score like 4/5 or 5/5; then change `chunk_size`
   and watch the score change. That is an LLM eval in miniature.

**Stretch (later, optional):** chat history, a FastAPI endpoint, better
retrieval (MMR/reranking), swapping Chroma for pgvector. Not started - listed
here as ideas, not as built features.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env   # then paste your Gemini key into .env
PYTHONPATH=src python -m raglab.doctor
```

Tests (structure smoke tests - they pass before any RAG code exists):

```bash
pytest
```

## Honest notes

- The RAG functionality is **in progress**: skeletons and TODOs, filled in
  milestone by milestone. The smoke tests, doctor script, CI and structure are
  complete and green.
- Uses the Gemini **free tier**: rate limits apply, and Google may use free-tier
  prompts to improve its products - so the sample knowledge base holds only my
  own notes about my portfolio projects: no personal, customer or confidential data.
- The chat step uses the `google-genai` SDK directly instead of LangChain's
  `ChatGoogleGenerativeAI`: version 4.2 of that wrapper aborted connections
  on Windows in testing, while the SDK underneath works fine.
- Everything runs locally on CPU; no Docker, no cloud, no paid APIs.
