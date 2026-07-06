"""Tests for the pure (non-network) parts of the notebook generator."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from new_problem import batch_dir, html_to_markdown, build_notebook

SAMPLE = (
    "<p>The sum of the squares of the first ten natural numbers is,</p>\n"
    "$$1^2 + 2^2 + ... + 10^2 = 385.$$\n"
    "<p>Hence the difference is $3025 - 385 = 2640$.</p>\n"
    "<p>Find the difference for one hundred.</p>"
)


def test_markdown_preserves_display_math():
    md = html_to_markdown(SAMPLE)
    assert "$$1^2 + 2^2 + ... + 10^2 = 385.$$" in md


def test_markdown_preserves_inline_math():
    md = html_to_markdown(SAMPLE)
    assert "$3025 - 385 = 2640$" in md


def test_markdown_strips_p_tags():
    md = html_to_markdown(SAMPLE)
    assert "<p>" not in md and "</p>" not in md


def test_markdown_separates_paragraphs():
    md = html_to_markdown(SAMPLE)
    assert "Find the difference for one hundred." in md
    # paragraphs separated by a blank line
    assert "\n\n" in md


def test_batch_dir_mapping():
    assert batch_dir(1).name == "001-010"
    assert batch_dir(10).name == "001-010"
    assert batch_dir(11).name == "011-020"
    assert batch_dir(50).name == "041-050"
    assert batch_dir(100).name == "091-100"


def test_build_notebook_structure():
    nb = build_notebook(6, "STATEMENT")
    assert len(nb.cells) == 5
    assert nb.cells[0].cell_type == "markdown"
    assert nb.cells[0].source == "STATEMENT"
    assert nb.cells[1].cell_type == "code"      # imports
    assert nb.cells[2].cell_type == "code"      # TEST stub
    assert nb.cells[3].cell_type == "code"      # solution stub
    assert nb.cells[4].cell_type == "markdown"  # port targets
    assert "📦 Port targets" in nb.cells[4].source
