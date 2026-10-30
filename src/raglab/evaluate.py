"""Milestone 6 - a tiny evaluation: does the assistant actually use the docs?

You learn: that "it answered" is not "it works", and how even five fixed
questions catch regressions when you change prompts or chunk sizes.

You write: run the fixed questions through chain.answer() and print a small
scoreboard (expected keyword present? refused when it should refuse?).
"""

from __future__ import annotations

# (question, keyword that must appear in a correct answer, or None for
# questions the assistant should REFUSE to answer from the docs)
QUESTIONS = [
    ("What is the PR-AUC of message-risk-lab?", "0.976"),
    ("Which project simulates an A/B test?", "ab-engagement-lab"),
    ("How many tests does message-risk-lab have?", "9"),
    ("What database does simulation-job-runner use?", "PostgreSQL"),
    ("What is the capital of France?", None),  # not in the docs -> must refuse
]


def evaluate(store) -> None:
    """Run the fixed questions and print PASS/FAIL per question.

    TODO(milestone-6):
      1. from .chain import answer
      2. For each (question, keyword): result = answer(store, question)
         - keyword is None -> PASS if the answer says it doesn't know
         - otherwise -> PASS if keyword is in the answer
      3. Print one line per question and a final score like "4/5 passed".
    This is a toy eval, but it is the same idea as real LLM evaluation:
    fixed questions, automatic checks, run after every change.
    """
    raise NotImplementedError("Milestone 6: implement evaluate()")
