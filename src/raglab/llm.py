"""Milestone 2 - talk to the LLM.

You learn: how to call a hosted LLM API from Python with the official SDK,
what a client object is, and why projects wrap API calls in small helpers.

You write: create the client from your settings and send one prompt.

Note: we call Google's official google-genai SDK directly. The first version
of this project used LangChain's ChatGoogleGenerativeAI wrapper, but version
4.2 of that wrapper gets its connection aborted on some Windows setups while
the SDK underneath works fine - same idea, one less layer.
"""

from __future__ import annotations


def get_chat_model():
    """Create and return the google-genai client.

    TODO(milestone-2):
      1. from google import genai
      2. from . import config  (if not already imported above)
      3. settings = config.load_settings()
      4. return genai.Client(api_key=settings["google_api_key"])
    (The function keeps its original name; it now returns the client object
    that ask() chats through.)
    """
    raise NotImplementedError("Milestone 2: implement get_chat_model()")


def ask(question: str) -> str:
    """Send one question to the model and return its answer as text.

    TODO(milestone-2):
      1. client = get_chat_model()
      2. settings = config.load_settings() to get the model name
      3. response = client.models.generate_content(
             model=settings["chat_model"], contents=question)
      4. return response.text
    Try it: PYTHONPATH=src python -c "from raglab.llm import ask; print(ask('What is an API in one sentence?'))"
    """
    raise NotImplementedError("Milestone 2: implement ask()")
