"""Day 008 Test Suite: String Manipulation, Unicode & Text Formatting

Tests reference implementation (main.py) and verifies HTML escaping,
inline markdown parsing, line conversion, and document rendering.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_008_strings_and_formatting import main as ref_solution

try:
    from day_001_to_015_basics.day_008_strings_and_formatting import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# HTML Escaping Tests
# ---------------------------------------------------------------------------


def test_escape_html_special_chars() -> None:
    """Verify HTML special characters are properly escaped."""
    raw = '<script>alert("XSS & theft!");</script>'
    expected = '&lt;script&gt;alert(&quot;XSS &amp; theft!&quot;);&lt;/script&gt;'
    assert ref_solution.escape_html(raw) == expected


def test_escape_html_order_of_operations() -> None:
    """Verify ampersand '&' is not double-escaped if already sanitized."""
    raw = "Tom & Jerry <friends>"
    expected = "Tom &amp; Jerry &lt;friends&gt;"
    assert ref_solution.escape_html(raw) == expected


# ---------------------------------------------------------------------------
# Inline Markdown Parsing Tests
# ---------------------------------------------------------------------------


def test_parse_inline_formatting() -> None:
    """Verify bold, italic, and inline code formatting."""
    text = "This is **bold** and *italic* with `code` syntax."
    expected = "This is <strong>bold</strong> and <em>italic</em> with <code>code</code> syntax."
    assert ref_solution.parse_inline_formatting(text) == expected


# ---------------------------------------------------------------------------
# Line & Document Conversion Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("markdown_line", "expected_html"),
    [
        ("# Title One", "<h1>Title One</h1>"),
        ("## Subtitle Two", "<h2>Subtitle Two</h2>"),
        ("### Section Three", "<h3>Section Three</h3>"),
        ("> A profound quote", "<blockquote>A profound quote</blockquote>"),
        ("- An item in list", "<li>An item in list</li>"),
        ("A standard paragraph with **bold** text.", "<p>A standard paragraph with <strong>bold</strong> text.</p>"),
    ],
)
def test_convert_markdown_line(markdown_line: str, expected_html: str) -> None:
    """Test line-by-line conversion of various Markdown block elements."""
    assert ref_solution.convert_markdown_line(markdown_line) == expected_html


def test_convert_markdown_document_wraps_lists() -> None:
    """Verify full document conversion groups <li> elements inside <ul>...</ul>."""
    doc = """# Header
- Item 1
- Item 2
End of list."""
    html = ref_solution.convert_markdown_document(doc)

    assert "<h1>Header</h1>" in html
    assert "<ul>" in html
    assert "<li>Item 1</li>" in html
    assert "<li>Item 2</li>" in html
    assert "</ul>" in html
    assert "<p>End of list.</p>" in html
