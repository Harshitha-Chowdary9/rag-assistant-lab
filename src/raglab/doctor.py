"""Environment check - already implemented for you.

Run it after each setup step:
    PYTHONPATH=src python -m raglab.doctor

It checks Python packages, your .env configuration, and (once milestone 1 is
done) that your API key really works. Green checks mean your setup is right;
a red check tells you exactly what to fix.
"""

from __future__ import annotations

import importlib
import os

CHECKS = []


def check(ok: bool, label: str, fix: str = "") -> bool:
    print(f"  {'OK ' if ok else 'FAIL'} {label}" + (f"  -> fix: {fix}" if not ok and fix else ""))
    return ok


def main() -> None:
    all_ok = True
    print("Package checks:")
    for pkg, pip_name in [
        ("langchain", "langchain"),
        ("langchain_google_genai", "langchain-google-genai"),
        ("langchain_huggingface", "langchain-huggingface"),
        ("langchain_chroma", "langchain-chroma"),
        ("sentence_transformers", "sentence-transformers"),
        ("chromadb", "chromadb"),
        ("dotenv", "python-dotenv"),
    ]:
        try:
            importlib.import_module(pkg)
            all_ok &= check(True, f"import {pkg}")
        except ImportError:
            all_ok &= check(False, f"import {pkg}", f"pip install {pip_name}")

    print("Configuration checks:")
    from dotenv import load_dotenv

    load_dotenv()
    key = os.getenv("GOOGLE_API_KEY", "")
    all_ok &= check(
        bool(key) and "paste" not in key,
        "GOOGLE_API_KEY is set in .env",
        "copy .env.example to .env and paste your key from https://aistudio.google.com/apikey",
    )
    all_ok &= check(
        bool(os.getenv("CHAT_MODEL")),
        "CHAT_MODEL is set",
        "add CHAT_MODEL=gemini-3.8-flash to .env",
    )

    if all_ok:
        print("Live API check (needs milestone 1 done):")
        try:
            from .config import load_settings
            from langchain_google_genai import ChatGoogleGenerativeAI

            settings = load_settings()
            llm = ChatGoogleGenerativeAI(
                model=settings["chat_model"],
                google_api_key=settings["google_api_key"],
            )
            reply = llm.invoke("Reply with exactly: setup works").content
            # langchain-google-genai >= 3 returns content as a list of blocks
            # like [{"type": "text", "text": "..."}] instead of a plain string.
            if isinstance(reply, list):
                reply = "".join(
                    part.get("text", "") if isinstance(part, dict) else str(part)
                    for part in reply
                )
            check("setup works" in reply.lower(), f"Gemini answered: {reply[:60]!r}")
        except NotImplementedError:
            print("  SKIP config.load_settings() is still a TODO (milestone 1)")
        except Exception as exc:  # noqa: BLE001 - a doctor reports, never crashes
            check(False, f"Gemini API call failed: {exc}")

    print("\nDone.")


if __name__ == "__main__":
    main()
