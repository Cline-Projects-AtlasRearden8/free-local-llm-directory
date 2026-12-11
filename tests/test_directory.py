"""Verification tests for the Freebies: Free Local/Offline LLM Directory."""

import pathlib

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_readme_exists():
    """README.md must exist at the project root."""
    assert (PROJECT_ROOT / "README.md").exists()


def test_license_exists():
    """LICENSE must exist at the project root."""
    assert (PROJECT_ROOT / "LICENSE").exists()


def test_license_has_copyright():
    """LICENSE must contain the exact Asdale Dynamics copyright line."""
    license_text = (PROJECT_ROOT / "LICENSE").read_text()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in license_text


def test_idea_md_exists():
    """idea.md must exist (the quality-gate seed file)."""
    assert (PROJECT_ROOT / "idea.md").exists()


def test_docs_dir_exists():
    """docs/ directory must exist."""
    assert (PROJECT_ROOT / "docs").is_dir()


def test_overview_doc_exists():
    """docs/overview.md must exist."""
    assert (PROJECT_ROOT / "docs" / "overview.md").exists()


def test_coding_tools_doc_exists():
    """docs/coding-tools.md must exist."""
    assert (PROJECT_ROOT / "docs" / "coding-tools.md").exists()


def test_chat_apps_doc_exists():
    """docs/chat-apps.md must exist."""
    assert (PROJECT_ROOT / "docs" / "chat-apps.md").exists()


def test_creativity_tools_doc_exists():
    """docs/creativity-tools.md must exist."""
    assert (PROJECT_ROOT / "docs" / "creativity-tools.md").exists()


def test_three_docs_total_3000_plus_words():
    """The 4 doc files must collectively have at least 3000 words."""
    docs_files = [
        "docs/overview.md",
        "docs/coding-tools.md",
        "docs/chat-apps.md",
        "docs/creativity-tools.md",
    ]
    total_words = 0
    for doc in docs_files:
        text = (PROJECT_ROOT / doc).read_text()
        words = len(text.split())
        total_words += words
    assert total_words >= 3000, f"Only {total_words} words across docs; need 3000+"


def test_status_md_exists():
    """STATUS.md must exist (generated after build)."""
    assert (PROJECT_ROOT / "STATUS.md").exists()


def test_status_has_built_info():
    """STATUS.md must contain 'what was built' and 'verification results'."""
    status_text = (PROJECT_ROOT / "STATUS.md").read_text()
    assert "what was built" in status_text.lower()
    assert "verification" in status_text.lower()