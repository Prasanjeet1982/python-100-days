"""Day 008: String Manipulation, Unicode & Text Formatting

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_008_strings_and_formatting/test_solution.py -v
"""

from __future__ import annotations


def escape_html(text: str) -> str:
    """Escape HTML special characters to prevent cross-site scripting (XSS) injection.

    Requirements:
    - Replace '&' with '&amp;' FIRST.
    - Replace '<' with '&lt;'.
    - Replace '>' with '&gt;'.
    - Replace '"' with '&quot;'.
    - Replace "'" with '&#39;'.
    - Return sanitized string.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def parse_inline_formatting(text: str) -> str:
    """Convert inline Markdown syntax (**bold**, *italic*, `code`) into HTML tags.

    Requirements:
    - Convert `code` to <code>code</code>.
    - Convert **bold** to <strong>bold</strong>.
    - Convert *italic* to <em>italic</em>.
    - Return transformed string.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def convert_markdown_line(line: str) -> str:
    """Convert a single line of Markdown to semantic HTML.

    Requirements:
    - If line is empty/whitespace, return "".
    - If starts with "### ": return <h3>...</h3>
    - If starts with "## ": return <h2>...</h2>
    - If starts with "# ": return <h1>...</h1>
    - If starts with "> ": return <blockquote>...</blockquote>
    - If starts with "- " or "* ": return <li>...</li>
    - Else: return <p>...</p>
    - Content inside tags must be escaped and have inline formatting parsed.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def convert_markdown_document(markdown_text: str) -> str:
    """Convert a full multi-line Markdown document into an HTML string.

    Requirements:
    - Wrap consecutive <li> items inside <ul>...</ul> tags.
    - Return all HTML lines joined by newline '\n'.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
