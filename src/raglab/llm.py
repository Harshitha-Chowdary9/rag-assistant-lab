"""Milestone 2 - talk to the LLM.

You learn: what a chat model wrapper is, how LangChain standardizes calls
across providers, and what a message looks like.

You write: build the chat model from your settings and send one prompt.
"""

from __future__ import annotations


def get_chat_model():
    """Create and return the LangChain chat model.

    TODO(milestone-2):
      1. Import ChatGoogleGenerativeAI from langchain_google_genai.
      2. Call config.load_settings() to get your key and model name.
      3. Return ChatGoogleGenerativeAI(model=..., google_api_key=...).
         Optional: pass temperature=0 so answers are deterministic - handy
         when you later check answers against your documents.
    """
    raise NotImplementedError("Milestone 2: implement get_chat_model()")


def ask(question: str) -> str:
    """Send one question to the model and return its answer as text.

    TODO(milestone-2):
      1. model = get_chat_model()
      2. response = model.invoke(question)
      3. return response.content
    Try it: PYTHONPATH=src python -c "from raglab.llm import ask; print(ask('What is LangChain in one sentence?'))"
    """
    raise NotImplementedError("Milestone 2: implement ask()")
