# Day 008: String Manipulation, Unicode & Text Formatting

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Master core string manipulation methods: `.strip()`, `.split()`, `.join()`, `.replace()`, `.startswith()`, and `.endswith()`.
2. Sanitize and escape user-supplied text to prevent HTML injection (XSS) vulnerabilities.
3. Transform Markdown syntax elements (headings, bold, italic, inline code, lists, blockquotes) into semantic HTML tags.
4. Understand Unicode, code points (`ord()`, `chr()`), and UTF-8 text encoding.
5. Format and wrap multi-line text blocks with consistent indentation and margins.

---

## Theory Summary

### 1. String Immutability & Method Chaining
Strings in Python are immutable sequences of Unicode characters. Transformations return new string objects:
```python
raw_heading = "  ### Deep Learning with PyTorch  \n"
clean = raw_heading.strip()
if clean.startswith("### "):
    title = clean[4:].strip()
    html_h3 = f"<h3>{title}</h3>"
```

### 2. HTML Sanitization
Always escape special characters before embedding raw text into HTML documents:
```python
HTML_ESCAPES = {
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
}
```

---

## Daily Project: Markdown-to-HTML Text Formatter & Sanitizer

Build a lightweight, zero-dependency Markdown parser and HTML sanitizer that converts common Markdown constructs into clean semantic HTML5 markup.

### Project Requirements:
1. `escape_html(text: str) -> str`: Safely escape `&`, `<`, `>`, `"`, and `'`.
2. `parse_inline_formatting(text: str) -> str`: Convert `**bold**` to `<strong>bold</strong>`, `*italic*` to `<em>italic</em>`, and `` `code` `` to `<code>code</code>`.
3. `convert_markdown_line(line: str) -> str`: Handle `#` -> `<h1>`, `##` -> `<h2>`, `###` -> `<h3>`, `> ` -> `<blockquote>`, `- ` -> `<li>`, and paragraphs.
4. `convert_markdown_document(markdown: str) -> str`: Convert a full multi-line Markdown string into valid HTML markup.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_008_strings_and_formatting/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_008_strings_and_formatting/main.py
   ```
