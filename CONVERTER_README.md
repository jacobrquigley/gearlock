# Confluence to GitHub Markdown Converter

A Python service for converting Confluence Storage Format documents to GitHub-flavored Markdown (.md).

## Features

- Converts Confluence Storage Format (XML) to GitHub-flavored Markdown
- Supports common Confluence elements:
  - Headings (h1-h6)
  - Paragraphs and text formatting (bold, italic, strikethrough)
  - Lists (ordered and unordered, with nesting)
  - Tables with headers
  - Code blocks and inline code
  - Links and images
  - Blockquotes
  - Horizontal rules
- Handles Confluence macros:
  - Code macro (with language syntax highlighting)
  - Info, Warning, Note, and Tip panels
  - Panel macro
  - Quote macro
  - Noformat macro
  - Table of contents
  - Anchors
- Command-line interface for easy conversion
- Python API for programmatic usage
- No external dependencies (uses Python standard library only)

## Installation

### From Source

```bash
# Clone the repository
git clone <repository-url>
cd gearlock

# Install in development mode (optional)
pip install -e .

# Or just ensure Python 3.7+ is installed
python3 --version
```

## Usage

### Command-Line Interface

Convert a Confluence file to Markdown:

```bash
# Convert and print to stdout
python3 -m confluence_converter.cli input.xml

# Convert and save to file
python3 -m confluence_converter.cli input.xml -o output.md

# Convert with verbose output
python3 -m confluence_converter.cli input.xml -o output.md -v

# Use stdin/stdout (pipe mode)
cat input.xml | python3 -m confluence_converter.cli - > output.md
```

### Python API

Use the converter programmatically in your Python code:

```python
from confluence_converter import convert, ConfluenceToMarkdownConverter

# Simple conversion
confluence_xml = """
<h1>My Document</h1>
<p>This is a <strong>test</strong> document.</p>
"""

markdown = convert(confluence_xml)
print(markdown)

# Using the converter class for more control
converter = ConfluenceToMarkdownConverter()
markdown = converter.convert(confluence_xml)
```

### Example Conversion

**Input (Confluence Storage Format):**

```xml
<h1>Getting Started</h1>
<p>Welcome to our <strong>documentation</strong>!</p>

<h2>Features</h2>
<ul>
  <li>Easy to use</li>
  <li>Fast conversion</li>
  <li>GitHub compatible</li>
</ul>

<ac:structured-macro ac:name="code">
  <ac:parameter ac:name="language">python</ac:parameter>
  <ac:plain-text-body><![CDATA[
def hello():
    print("Hello, World!")
  ]]></ac:plain-text-body>
</ac:structured-macro>
```

**Output (GitHub Markdown):**

```markdown
# Getting Started

Welcome to our **documentation**!

## Features

- Easy to use
- Fast conversion
- GitHub compatible

```python
def hello():
    print("Hello, World!")
```
```

## Architecture

The service consists of several modules:

### `parser.py`
Handles parsing of Confluence Storage Format (XML) documents. Provides utilities for:
- XML parsing with namespace support
- Text extraction
- Element traversal

### `markdown_builder.py`
Provides a fluent API for building GitHub-flavored Markdown documents. Supports:
- Headings, paragraphs, and text formatting
- Lists (ordered, unordered, nested)
- Tables with alignment
- Code blocks and inline code
- Links and images
- Blockquotes and horizontal rules

### `macros.py`
Handles conversion of Confluence-specific macros to Markdown equivalents:
- Code blocks with syntax highlighting
- Info/Warning/Note/Tip panels (converted to blockquotes)
- Panel and quote macros
- Noformat blocks
- Anchors and table of contents

### `converter.py`
Main conversion logic that orchestrates the parsing and Markdown generation. Handles:
- Element-by-element conversion
- Nested structures (lists, tables)
- Confluence-specific links and images
- Text formatting preservation

### `cli.py`
Command-line interface for easy conversion from the terminal.

## Supported Confluence Elements

### Text Formatting
- `<strong>`, `<b>` → `**bold**`
- `<em>`, `<i>` → `*italic*`
- `<u>` → `**bold**` (underline not supported in Markdown)
- `<s>`, `<del>`, `<strike>` → `~~strikethrough~~`
- `<code>` → `` `inline code` ``

### Structure
- `<h1>` through `<h6>` → `#` through `######`
- `<p>` → Paragraphs with line breaks
- `<br>` → Line breaks
- `<hr>` → `---`

### Lists
- `<ul>` → Unordered lists with `-`
- `<ol>` → Ordered lists with `1.`
- Nested lists supported

### Tables
- `<table>`, `<thead>`, `<tbody>`, `<tr>`, `<th>`, `<td>`
- Converted to GitHub-flavored Markdown tables

### Links and Images
- `<a href="...">` → `[text](url)`
- `<img src="...">` → `![alt](url)`
- Confluence page links and attachments

### Code
- `<pre>` → Fenced code blocks
- Code macro → Fenced code blocks with language syntax

### Confluence Macros
- `{code}` → Code blocks with syntax highlighting
- `{info}`, `{warning}`, `{note}`, `{tip}` → Blockquotes with indicators
- `{panel}` → Blockquotes
- `{quote}` → Blockquotes
- `{noformat}` → Plain code blocks
- `{toc}` → HTML comment
- `{anchor}` → HTML anchor tags

## Development

### Running Tests

```bash
# Install dev dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# Run with coverage
pytest --cov=confluence_converter tests/
```

### Project Structure

```
gearlock/
├── confluence_converter/      # Main package
│   ├── __init__.py           # Package initialization and simple API
│   ├── parser.py             # Confluence XML parser
│   ├── markdown_builder.py   # Markdown builder
│   ├── macros.py             # Macro handlers
│   ├── converter.py          # Main converter logic
│   └── cli.py                # Command-line interface
├── examples/                  # Example files
│   ├── sample_confluence.xml # Sample Confluence document
│   └── sample_output.md      # Expected output
├── tests/                     # Test files
│   └── test_converter.py     # Converter tests
├── requirements.txt           # Python dependencies
├── CONVERTER_README.md        # This file
└── README.md                  # Project README
```

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

See LICENSE file for details.

## Known Limitations

- Underline formatting is converted to bold (Markdown doesn't support underline)
- Some complex Confluence macros may not have perfect equivalents in Markdown
- Confluence attachment URLs are converted to relative paths (./attachments/filename)
- Table cell alignment is basic (left-aligned by default)
- Page-specific features (like page properties) are not converted

## Future Enhancements

- Support for more Confluence macros
- Better handling of Confluence attachments
- Support for Confluence page metadata
- Batch conversion of multiple files
- Integration with Confluence REST API
- Custom macro handlers via plugins
