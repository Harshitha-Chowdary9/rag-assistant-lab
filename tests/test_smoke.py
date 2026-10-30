"""Smoke tests - already implemented for you.

They pass BEFORE you write any code (that is the point: your CI is green from
day one), and they keep checking the project structure as you build.

Add your own tests as you finish milestones - ideas:
- milestone 3: split_into_chunks returns chunks of at most chunk_size chars
- milestone 4: build_vector_store on 3 tiny chunks, then search returns them
"""

from __future__ import annotations

import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_project_structure_exists():
    for path in ["src/raglab", "docs", "tests", "README.md", "requirements.txt", ".env.example", "STUDY_GUIDE.md"]:
        assert (ROOT / path).exists(), f"missing {path}"


def test_package_imports():
    for module in ["raglab.config", "raglab.llm", "raglab.loader", "raglab.store", "raglab.chain", "raglab.evaluate", "raglab.doctor"]:
        importlib.import_module(module)


def test_env_example_has_no_real_key():
    text = (ROOT / ".env.example").read_text()
    assert "paste-your-key-here" in text
    # a real Google API key would start with AIza and must never be committed
    assert "AIza" not in text


def test_sample_doc_present():
    content = (ROOT / "docs" / "about_my_projects.md").read_text().lower()
    assert "message-risk-lab" in content
