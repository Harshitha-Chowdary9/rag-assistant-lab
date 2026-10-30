"""Milestone 1 - configuration.

You learn: how projects keep secrets out of code (environment variables,
.env files) and why .env is in .gitignore.

You write: load the settings from the environment and fail loudly with a
helpful message when the API key is missing.
"""

from __future__ import annotations

import os


def load_settings() -> dict:
    """Return the project settings as a dict.

    Expected keys: google_api_key, chat_model, chroma_dir.

    TODO(milestone-1):
      1. Call load_dotenv() from the dotenv package so the .env file is read.
      2. Read GOOGLE_API_KEY, CHAT_MODEL and CHROMA_DIR with os.getenv.
         Give CHAT_MODEL and CHROMA_DIR the same defaults as .env.example.
      3. If the API key is missing or still the placeholder, raise
         RuntimeError with a message telling the reader to create a key at
         https://aistudio.google.com/apikey and put it in .env
    Hint: the doctor script (python -m raglab.doctor) tells you when this works.
    """
    # TODO: your code here
    raise NotImplementedError("Milestone 1: implement load_settings()")
