"""Day 008: String Manipulation, Unicode & Text Formatting

Reference Implementation: Markdown-to-HTML Text Formatter & Sanitizer
Demonstrates string methods, HTML escaping, pattern replacement,
multi-line parsing, and Unicode handling in Python 3.11+.
"""

from __future__ import annotations

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

HTML_ESCAPES: dict[str, str] = {
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
}


def escape_html(text: str) -> str:
    """Escape HTML special characters to prevent cross-site scripting (XSS) injection.

    Note: Ampersands '&' must be replaced first to avoid double-escaping entities.

    Args:
        text: Raw input string.

    Returns:
        HTML-sanitized string.
    """
    # Replace '&' first
    sanitized = text.replace("&", "&amp;")
    for char, entity in HTML_ESCAPES.items():
        if char != "&":
            sanitized = sanitized.replace(char, entity)
    return sanitized


def parse_inline_formatting(text: str) -> str:
    """Convert inline Markdown syntax (**bold**, *italic*, `code`) into HTML.

    Args:
        text: HTML-escaped string with Markdown inline markers.

    Returns:
        String with HTML tags replacing Markdown syntax.
    """
    result = text

    # Inline Code: `code` -> <code>code</code>
    while "`" in result:
        first = result.find("`")
        second = result.find("`", first + 1)
        if second == -1:
            break
        code_content = result[first + 1 : second]
        result = result[:first] + f"<code>{code_content}</code>" + result[second + 1 :]

    # Bold: **bold** -> <strong>bold</strong>
    while "**" in result:
        first = result.find("**")
        second = result.find("**", first + 2)
        if second == -1:
            break
        bold_content = result[first + 2 : second]
        result = result[:first] + f"<strong>{bold_content}</strong>" + result[second + 2 :]

    # Italic: *italic* -> <em>italic</em>
    while "*" in result:
        first = result.find("*")
        second = result.find("*", first + 1)
        if second == -1:
            break
        italic_content = result[first + 1 : second]
        result = result[:first] + f"<em>{italic_content}</em>" + result[second + 1 :]

    return result


def convert_markdown_line(line: str) -> str:
    """Convert a single line of Markdown to semantic HTML.

    Args:
        line: Raw line of Markdown text.

    Returns:
        Formatted HTML line string.
    """
    stripped = line.strip()
    if not stripped:
        return ""

    # Headings
    if stripped.startswith("### "):
        content = parse_inline_formatting(escape_html(stripped[4:].strip()))
        return f"<h3>{content}</h3>"
    elif stripped.startswith("## "):
        content = parse_inline_formatting(escape_html(stripped[3:].strip()))
        return f"<h2>{content}</h2>"
    elif stripped.startswith("# "):
        content = parse_inline_formatting(escape_html(stripped[2:].strip()))
        return f"<h1>{content}</h1>"

    # Blockquotes
    elif stripped.startswith("> "):
        content = parse_inline_formatting(escape_html(stripped[2:].strip()))
        return f"<blockquote>{content}</blockquote>"

    # Unordered Lists
    elif stripped.startswith("- ") or stripped.startswith("* "):
        content = parse_inline_formatting(escape_html(stripped[2:].strip()))
        return f"<li>{content}</li>"

    # Standard Paragraph
    else:
        content = parse_inline_formatting(escape_html(stripped))
        return f"<p>{content}</p>"


def convert_markdown_document(markdown_text: str) -> str:
    """Convert a full multi-line Markdown document into an HTML document fragment.

    Groups consecutive <li> elements into <ul> lists.

    Args:
        markdown_text: Multi-line Markdown string.

    Returns:
        Structured HTML string.
    """
    raw_lines = markdown_text.splitlines()
    html_lines: list[str] = []
    in_list = False

    for raw_line in raw_lines:
        line_stripped = raw_line.strip()
        is_list_item = line_stripped.startswith("- ") or line_stripped.startswith("* ")

        if is_list_item and not in_list:
            html_lines.append("<ul>")
            in_list = True
        elif not is_list_item and in_list:
            html_lines.append("</ul>")
            in_list = False

        html_line = convert_markdown_line(raw_line)
        if html_line:
            html_lines.append(html_line)

    if in_list:
        html_lines.append("</ul>")

    return "\n".join(html_lines)


def interactive_cli() -> None:
    """Run an interactive Markdown to HTML conversion demo."""
    sample_md = """# Python 100 Days Course
## Day 008: String Manipulation

Welcome to the **production-ready** curriculum.
Here are the key takeaways:
- Master `str` methods and escaping
- Understand *Unicode* and UTF-8 encoding
- Build zero-dependency parsers

> "Simplicity is better than complex." - Zen of Python
"""
    print("\n📝 --- 100 Days of Python: Day 008 Markdown-to-HTML Formatter --- 📝\n")
    print("Source Markdown:\n" + sample_md)
    html_output = convert_markdown_document(sample_md)
    print("\nGenerated HTML Output:\n" + html_output + "\n")


if __name__ == "__main__":
    interactive_cli()
